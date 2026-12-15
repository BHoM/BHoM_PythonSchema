"""What BHoM says about a generated class: its C# name, namespace, assembly, repository and kind, and the C# type of each of its fields.

Read from the type index (`bhom_schema/_index`, one module per assembly) when the generator has written one, else from the `__bhom__` marker and the
`ClrType` markers of the class. A class whose module is under `BH.` is named by its module path, the way C# names it. Every reader of these facts goes
through here, so a fact can move from the class file to the index without changing them.
"""

from __future__ import annotations

import collections.abc
import importlib
import types
import typing
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from decimal import Decimal
from enum import Enum
from functools import cache
from pathlib import Path
from typing import Annotated, Any, TypeAliasType, TypeVar, cast
from uuid import UUID

from pydantic import BaseModel

from bhom_schema._support.color import Color
from bhom_schema._support.clr_types import DEFAULT_CLR, DELEGATE, DICT, INTEGER_RANGES, LIST, OBJECT, SET, TUPLE, VALUE_TYPES, integer_range, split_generic
from bhom_schema._support.markers import ClrType

ROOT_PACKAGE = "bhom_schema"
INDEX_PACKAGE = "_index"
NAMESPACE_ROOT = "BH."
# The keys of a `__bhom__` marker that TypeInfo has a field for; every other key is a detail
MARKER_FIELDS = frozenset({"clr_name", "assembly", "namespace", "repo", "kind"})
CALLABLE: Any = collections.abc.Callable
# The Python types that stand for a C# type of their own, named in DEFAULT_CLR
PYTHON_TYPES: frozenset[Any] = frozenset({str, bool, int, float, Decimal, datetime, timedelta, UUID, Color})

@dataclass(frozen=True)
class Index:
    """The type index: for each C# class name, its assembly, kind, the interfaces and abstract classes it implements, and its details; and each assembly's repository."""

    assembly_by_type: dict[str, str] = field(default_factory=lambda: {})
    kind_by_type: dict[str, str] = field(default_factory=lambda: {})
    ancestors_by_type: dict[str, tuple[str, ...]] = field(default_factory=lambda: {})
    details_by_type: dict[str, dict[str, Any]] = field(default_factory=lambda: {})
    repo_by_assembly: dict[str, str] = field(default_factory=lambda: {})

    def add(self, assembly: str, module: Any) -> None:
        """Adds one index module, the one of an assembly, with its `REPO`, `TYPES` ({C# name: (kind, ancestors)}) and optional `DETAILS`."""
        repo = getattr(module, "REPO", None)
        if repo:
            self.repo_by_assembly[assembly] = str(repo)

        entries = cast(dict[str, tuple[str, tuple[str, ...]]], getattr(module, "TYPES", {}))
        for clr, (kind, ancestors) in entries.items():
            self.assembly_by_type[clr] = assembly
            self.kind_by_type[clr] = kind
            self.ancestors_by_type[clr] = tuple(ancestors)

        self.details_by_type.update(cast(dict[str, dict[str, Any]], getattr(module, "DETAILS", {})))

@cache
def index() -> Index:
    """Returns the type index of the package, read once from every module of `bhom_schema/_index`, or an empty one when the generator has written none.

    Only the first folder of the package path is read: the installed package, or the generated one a test puts first, whose classes import each other.
    """
    found = Index()
    root = importlib.import_module(ROOT_PACKAGE)
    folder = Path(list(root.__path__)[0]) / INDEX_PACKAGE
    if not folder.is_dir():
        return found

    for file in sorted(folder.glob("*.py")):
        if file.stem.startswith("_"):
            continue

        found.add(file.stem, importlib.import_module(f"{ROOT_PACKAGE}.{INDEX_PACKAGE}.{file.stem}"))

    return found

def marker_of(cls: type) -> dict[str, Any]:
    """Returns the `__bhom__` marker of a class, inherited ones included (a parametrized generic class has its origin's), or an empty dictionary."""
    return cast(dict[str, Any], getattr(cls, "__bhom__", {}))

@cache
def clr_name(cls: type) -> str:
    """Returns the C# full name of a class: from its module path when it is under `BH.`, else from its `__bhom__` marker, else its Python name.

    `BH.oM.Structure.Elements.Bar.Bar` is `BH.oM.Structure.Elements.Bar`, and a generic `BH.oM.Analytical.Elements.ILink_1.ILink_1[TNode]` is
    ``BH.oM.Analytical.Elements.ILink`1``, as is a class made from it with a type (`ILink_1[Node]`). Cached, since every object written to JSON asks for it.
    """
    # A generic class given its type arguments is a subclass that Pydantic names `Name[Argument]`: it has the C# name of its generic class
    metadata = getattr(cls, "__pydantic_generic_metadata__", None)
    if metadata and metadata["origin"]:
        return clr_name(cast(type, metadata["origin"]))

    if cls.__module__.startswith(NAMESPACE_ROOT):
        namespace = cls.__module__.rpartition(".")[0]
        count = len(type_parameters(cls))
        name = cls.__name__.removesuffix(f"_{count}") + f"`{count}" if count else cls.__name__
        return f"{namespace}.{name}"

    return str(marker_of(cls).get("clr_name", cls.__name__))

def type_parameters(cls: type) -> tuple[Any, ...]:
    """Returns the type parameters of a generic class, declared with `class Name[T]` or by a generic Pydantic model; empty for any other class."""
    declared: tuple[Any, ...] = getattr(cls, "__type_params__", ())
    if declared:
        return declared

    metadata = getattr(cls, "__pydantic_generic_metadata__", None)
    return tuple(metadata["parameters"]) if metadata and not metadata["origin"] else ()

def base_name(cls: type) -> str:
    """Returns the C# name of a class without its generic arity, as C# writes it in a type: ``BH.oM.Base.Output`2`` gives `BH.oM.Base.Output`."""
    return clr_name(cls).split("`")[0].replace("+", ".")

def inferred_kind(cls: type) -> str | None:
    """Works out the kind of a class under `BH.` that neither the index nor a marker describes, from what it derives from; None for any other class.

    An abstract class cannot be told from a class this way, so it is given as `class`.
    """
    if not cls.__module__.startswith(NAMESPACE_ROOT):
        return None

    if issubclass(cls, Enum):
        return "enum"

    if issubclass(cls, BaseModel):
        return "class"

    return "interface"

@dataclass(frozen=True)
class TypeInfo:
    """The facts about one class. `kind` is `class`, `abstract`, `interface`, `enum` or `struct`, or None for a class that is not part of the schema.

    `assembly` and `repo` are None when nothing records them. `details` holds what only some classes have: `generic_params`, `renamed_members`,
    interface `properties`, `clr_bases`, `notes`, `flags`, and `fields`, the C# type of each field that is not the default for its Python type.
    """

    clr_name: str
    namespace: str
    assembly: str | None
    repo: str | None
    kind: str | None
    ancestors: tuple[str, ...]
    details: dict[str, Any]
    cls: type | None = None

    def declared_field_type(self, name: str) -> str | None:
        """Returns the C# type recorded for a field because it is not the default for its Python type: from the index, else from its `ClrType` marker. None otherwise.

        The index records a field on the class that declares it, so an inherited field is found on the base class.
        """
        recorded = indexed_field_type(self.cls, name) if self.cls is not None else cast(dict[str, str], self.details.get("fields", {})).get(name)
        if recorded is not None:
            return recorded

        info = model_fields_of(self.cls).get(name)
        if info is None:
            return None

        return next((marker.name for marker in outer_markers(info.annotation, info.metadata) if isinstance(marker, ClrType)), None)

    def field_type(self, name: str) -> str:
        """Returns the C# type of a field: the one recorded for it, or the default C# type of its Python type. Raises KeyError for a field the class does not have."""
        declared = self.declared_field_type(name)
        if declared is not None:
            return declared

        info = model_fields_of(self.cls).get(name)
        if info is None:
            raise KeyError(f"{self.clr_name} has no field {name!r}")

        return default_clr(info.annotation)

def indexed_field_type(cls: type, name: str) -> str | None:
    """Returns the C# type the type index records for a field, from the class that declares it: the class itself or the first of its bases that records it."""
    found = index()
    for owner in cls.__mro__:
        recorded = cast(dict[str, str], found.details_by_type.get(clr_name(owner), {}).get("fields", {}))
        if name in recorded:
            return recorded[name]

    return None

def model_fields_of(cls: type | None) -> dict[str, Any]:
    """Returns the Pydantic fields of a class, or an empty dictionary for anything that is not a Pydantic model."""
    if cls is None or not issubclass(cls, BaseModel):
        return {}

    return dict(cls.model_fields)

def outer_markers(annotation: Any, metadata: typing.Sequence[object] = ()) -> list[object]:
    """Returns the markers of a field that apply to the whole field: Pydantic's metadata, and those of an `Annotated` inside `X | None`, not those of its elements."""
    found = list(metadata)
    while True:
        origin = typing.get_origin(annotation)
        arguments = typing.get_args(annotation)
        if origin is Annotated:
            annotation = arguments[0]
            found.extend(arguments[1:])
            continue

        if origin in (typing.Union, types.UnionType):
            options = [argument for argument in arguments if argument is not type(None)]
            if len(options) == 1:
                annotation = options[0]
                continue

        return found

@cache
def type_info(target: type | str) -> TypeInfo:
    """Returns the facts about a class, given the class or its C# full name. Cached.

    The index comes first; a class it does not list uses its own `__bhom__` marker; a class under `BH.` with neither is worked out from its path and bases.
    A class that is not part of the schema (`datetime`, say) gets its Python name and no kind. A C# name that no known class has raises KeyError.
    """
    cls = target if isinstance(target, type) else class_named(target)
    name = clr_name(cls) if cls is not None else str(target)
    found = index()
    marker = marker_of(cls) if cls is not None else {}
    details = {key: value for key, value in marker.items() if key not in MARKER_FIELDS}
    details.update(found.details_by_type.get(name, {}))
    assembly = found.assembly_by_type.get(name, marker.get("assembly"))
    kind = found.kind_by_type.get(name, marker.get("kind"))
    if cls is None and kind is None:
        raise KeyError(f"no class of the schema is named {name}")

    if kind is None and cls is not None:
        kind = inferred_kind(cls)

    return TypeInfo(
        clr_name=name,
        namespace=str(marker.get("namespace", name.split("`")[0].rpartition(".")[0])),
        assembly=assembly,
        repo=found.repo_by_assembly.get(assembly or "", marker.get("repo")),
        kind=kind,
        ancestors=found.ancestors_by_type.get(name, ()),
        details=details,
        cls=cls,
    )

def class_named(name: str) -> type | None:
    """Finds the class of a C# full name: by its module under `BH.`, else through the classes JSON can name. None when neither has it."""
    if name.startswith(NAMESPACE_ROOT):
        module, _, simple = name.replace("`", "_").rpartition(".")
        try:
            return cast(type, getattr(importlib.import_module(f"{module}.{simple}"), simple))
        except (ImportError, AttributeError):
            pass

    from bhom_schema._support.polymorphic import load_class, registered_classes

    entry = registered_classes().get(name)
    return load_class(entry[0]) if entry else None

def kind_of(cls: Any) -> str | None:
    """Returns the kind of a class of the schema (`class`, `abstract`, `interface`, `enum`, `struct`), or None for anything else, a non-class included."""
    return type_info(cls).kind if isinstance(cls, type) else None

def field_type(model: type, name: str) -> str:
    """Returns the C# type of a field of a class; a shortcut for `type_info(model).field_type(name)`."""
    return type_info(model).field_type(name)

def field_markers(model: type, name: str) -> list[object]:
    """Returns the Pydantic metadata of a field, with a `ClrType` marker added when the index records a C# type the field's own markers do not.

    The table helpers read markers, so this lets them find a C# type that moved from the class file to the index.
    """
    info = model_fields_of(model)[name]
    markers = list(info.metadata)
    recorded = indexed_field_type(model, name)
    if recorded is not None and not any(isinstance(marker, ClrType) for marker in outer_markers(info.annotation, markers)):
        markers.append(ClrType(recorded))

    return markers

def default_clr(annotation: Any) -> str:
    """Returns the default C# type of a Python annotation, as the generator would write it: `list[float] | None` gives `System.Collections.Generic.List<double>`.

    A `ClrType` marker inside the annotation gives its own text. An annotation that has no C# type (a union of two types, say) gives `object`.
    """
    try:
        return convert(annotation)[0]
    except ValueError:
        return OBJECT

def convert(annotation: Any) -> tuple[str, bool]:
    """Converts a Python annotation to C# type text and says whether it is a value type, the inverse of the generator's TypeMapper. Raises ValueError when it has none."""
    from bhom_schema._support.polymorphic import Polymorphic

    origin = typing.get_origin(annotation)
    arguments = typing.get_args(annotation)
    if origin is Annotated:
        marker = next((item for item in arguments[1:] if isinstance(item, ClrType)), None)
        return (marker.name, False) if marker is not None else convert(arguments[0])

    if origin in (typing.Union, types.UnionType):
        options = [argument for argument in arguments if argument is not type(None)]
        if len(options) != 1 or len(options) == len(arguments):
            raise ValueError(f"{annotation} has no C# type: only X | None is")

        inner, value = convert(options[0])
        return (inner + "?" if value and not inner.endswith("?") else inner), False

    if annotation is Any or annotation is object:
        return OBJECT, False

    if isinstance(annotation, TypeVar):
        return annotation.__name__, False

    if origin is CALLABLE or annotation is CALLABLE:
        return DELEGATE, False

    if origin is Polymorphic or (isinstance(origin, TypeAliasType) and origin.__name__ == "Polymorphic"):
        return convert(arguments[0])

    names = [convert(argument)[0] for argument in arguments if argument is not Ellipsis]
    if origin is list:
        return f"{LIST}<{names[0]}>", False

    if origin in (set, frozenset):
        return f"{SET}<{names[0]}>", False

    if origin is dict:
        return f"{DICT}<{names[0]}, {names[1]}>", False

    if origin is tuple:
        return f"{TUPLE}<{', '.join(names)}>", False

    if isinstance(origin, type):
        return f"{base_name(origin)}<{', '.join(names)}>", kind_of(origin) == "struct"

    if not isinstance(annotation, type):
        raise ValueError(f"{annotation} has no C# type")

    if annotation in PYTHON_TYPES:
        name = annotation.__name__
        return DEFAULT_CLR[name], name in VALUE_TYPES

    generic = getattr(annotation, "__pydantic_generic_metadata__", None)
    if generic and generic["origin"]:
        given = ", ".join(convert(argument)[0] for argument in generic["args"])
        return f"{base_name(cast(type, generic['origin']))}<{given}>", False

    parameters = type_parameters(annotation)
    if parameters:
        return f"{base_name(annotation)}<{', '.join(getattr(p, '__name__', str(p)) for p in parameters)}>", False

    # Read from the MRO rather than issubclass, which would leave the class untyped for the line after
    if Enum in annotation.__mro__:
        return clr_name(annotation), True

    return base_name(annotation), kind_of(annotation) == "struct"

# Checks one value of a field, given the path to name in an error
type IntegerCheck = Callable[[Any, str], None]

@cache
def integer_check(model: type, name: str) -> IntegerCheck | None:
    """Returns the check of a field's integers against the range of their C# type, or None when the field holds no integers. Built once per class and field.

    An `int` field is a C# `int` unless the index or its `ClrType` marker says `long`, `byte` and so on; the elements of a list, set or dictionary of
    integers are checked against the element type. `SchemaModel` runs it on construction and on assignment.
    """
    info = model_fields_of(model).get(name)
    if info is None:
        return None

    return check_for(info.annotation, type_info(model).field_type(name))

def check_for(annotation: Any, clr: str | None) -> IntegerCheck | None:
    """Builds the integer check of a value of an annotation whose C# type is `clr` (None for the default), or None when the value holds no integers."""
    while True:
        origin = typing.get_origin(annotation)
        arguments = typing.get_args(annotation)
        if origin is Annotated:
            annotation = arguments[0]
            continue

        options = [argument for argument in arguments if argument is not type(None)]
        if origin in (typing.Union, types.UnionType) and len(options) == 1:
            annotation = options[0]
            continue

        break

    if annotation is int:
        bounds = integer_range(clr) if clr is not None else INTEGER_RANGES["int"]
        if bounds is None:
            return None

        low, high = bounds
        label = (clr or "int").removesuffix("?")

        def check_integer(value: Any, path: str) -> None:
            """Raises ValueError, naming the field, the value and the C# range, when an integer does not fit its C# type."""
            if isinstance(value, int) and not isinstance(value, (bool, Enum)) and not low <= value <= high:
                raise ValueError(f"{path} is {value}, which does not fit its C# type {label} ({low} to {high})")

        return check_integer

    elements = split_generic(clr.removesuffix("?"))[1] if clr is not None else []
    element = elements[-1] if elements else None
    if origin in (list, set, frozenset) and len(arguments) == 1:
        inner = check_for(arguments[0], element)
        if inner is None:
            return None

        def check_items(value: Any, path: str) -> None:
            """Checks every item of a list or set."""
            if isinstance(value, Iterable) and not isinstance(value, (str, bytes)):
                for position, item in enumerate(cast(Iterable[Any], value)):
                    inner(item, f"{path}[{position}]")

        return check_items

    if origin is dict and len(arguments) == 2:
        inner = check_for(arguments[1], element)
        if inner is None:
            return None

        def check_values(value: Any, path: str) -> None:
            """Checks every value of a dictionary."""
            if isinstance(value, Mapping):
                for key, item in cast(Mapping[Any, Any], value).items():
                    inner(item, f"{path}[{key!r}]")

        return check_values

    return None
