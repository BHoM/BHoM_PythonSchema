"""Static reader: turns bhom_schema Python files into the type manifest. Files are parsed with ast, never imported.

Either layout of the package is read (see layout.py). In today's layout generated files carry a __bhom__ marker, and a hand-written class may leave it
out: it is then worked out from the folder the file is in and from the generated classes next to it (see infer_marker). In the namespace layout no file
has a marker: the C# name comes from the module path and the rest from the type index, or for a class not in it yet, is worked out (see index_marker).

A field's C# type is the best match (`best_match` in the runtime's clr_types) between the default for its Python type and the C# type recorded for it:
in a `ClrType` marker, or in the type index.
"""

from __future__ import annotations

import ast
import keyword
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from py2cs.compare import same_collections
from py2cs.layout import NOT_CLASS_FILES, Layout, TypeIndex, layout_of, read_index
from py2cs.model import GenericParam, Manifest, MemberInfo, PropertyInfo, TypeInfo
from py2cs.shared import clr_types

MODEL_BASES = {"SchemaModel", "BaseModel"}
ENUM_BASES = {"Enum", "IntEnum", "IntFlag", "Flag", "BHoMEnum", "BHoMFlags"}
FLAG_BASES = {"IntFlag", "Flag", "BHoMFlags"}
IGNORED_BASES = MODEL_BASES | ENUM_BASES | {"ABC"}

# The default C# type of each Python type, from the runtime's tables, and object for Any
PRIMITIVES: dict[str, str] = {**clr_types.DEFAULT_CLR, "Any": clr_types.OBJECT}
VALUE_TYPES: frozenset[str] = clr_types.VALUE_TYPES
LIST = clr_types.LIST
SET = clr_types.SET
DICT = clr_types.DICT
# Old typing names, written by people more often than by the generator
TYPING_ALIASES = {"List": "list", "Dict": "dict", "Set": "set", "Tuple": "tuple"}
SUPPORTED = "str, int, float, bool, Decimal, datetime, timedelta, UUID, Any, list[...], dict[...], set[...], tuple[...], X | None, or a bhom_schema class"

@dataclass
class ReadError:
    """One problem found in one file."""
    path: str
    line: int
    message: str

    def __str__(self) -> str:
        """Formats the problem as `path:line: message`, leaving out the line when it is 0.

        The py2cs `check` command and the pull request report print each problem with it.
        """
        return f"{self.path}:{self.line}: {self.message}" if self.line else f"{self.path}: {self.message}"

class ReadErrors(ValueError):
    """Every problem found while reading a package, raised together."""

    def __init__(self, errors: list[ReadError]):
        """Builds the exception from a list of ReadError, joining their text as the message and keeping the list on `errors`.

        `read_package` and `read_file` raise it when no errors list is passed in, so the caller sees every problem at once.
        """
        super().__init__("\n".join(str(e) for e in errors))
        self.errors = errors

@dataclass
class RefInfo:
    """What a referenced class declares about itself in its __bhom__ marker (written or worked out)."""
    module: str
    marker: dict[str, Any]

    @property
    def clr_name(self) -> str:
        """Returns the full C# name (with generic arity) of the referenced class from its marker.

        The reader uses it to turn a Python import back into a C# type name.
        """
        return str(self.marker["clr_name"])

    @property
    def base_name(self) -> str:
        """Returns the C# name without the generic arity suffix, with nested-type `+` written as `.`.

        The reader builds the C# type text of a field or base class from it.
        """
        return self.clr_name.split("`")[0].replace("+", ".")

    @property
    def kind(self) -> str:
        """Returns the kind of the referenced type (class, abstract, interface, enum or struct) from its marker, defaulting to class.

        The reader uses it to decide whether a referenced type is a value type and whether it counts as a model base.
        """
        return str(self.marker.get("kind", "class"))

@dataclass
class Inferred:
    marker: dict[str, Any]
    notes: list[str]

class Resolver:
    """Finds the marker of other modules, so a reference can be turned back into its C# name."""

    def __init__(self, package_root: Path, default_assembly: str | None = None):
        """Creates a resolver for a package root in either layout, with empty caches for references, written markers and assembly markers.

        `default_assembly` is the assembly of a class in a namespace no assembly owns (the PR label `assembly:<Assembly>`). `read_package` makes one per run
        so each module is parsed once.
        """
        self.layout: Layout = layout_of(package_root)
        self.root = self.layout.root
        self.default_assembly = default_assembly
        self._index: TypeIndex | None = None
        self._refs: dict[str, RefInfo | None] = {}
        self._written: dict[Path, dict[str, Any] | None] = {}
        self._assemblies: dict[str, list[tuple[tuple[str, ...], dict[str, Any]]]] = {}

    @property
    def index(self) -> TypeIndex:
        """Returns the type index of the package, read once."""
        if self._index is None:
            self._index = read_index(self.layout.index_folder)
        return self._index

    def path_of(self, module: str) -> Path | None:
        """Returns the file of a class module of the package, or None when the module is outside the package or the file does not exist.

        First step of turning an import into the referenced class's C# name.
        """
        return self.layout.path_of(module)

    def marker_of(self, path: Path, cls: ast.ClassDef, tree: ast.Module) -> Inferred:
        """Returns what a class says about itself, as a marker: written in its file, else worked out (today's layout), or from its path and the type index
        (the namespace layout). Raises ValueError when it cannot be worked out."""
        imports = collect_imports(tree)
        if self.layout.namespaced:
            return index_marker(path, cls, imports, self)

        written = find_marker(tree)
        if written is not None:
            return Inferred(written, [])
        return infer_marker(path, self.root, cls, imports, self)

    def ref(self, module: str) -> RefInfo | None:
        """Returns what the module of an imported bhom_schema class says about itself (its written marker, else a worked-out one) or None when it cannot be found.

        The Converter calls it to translate a field type or base class into a C# type name. A placeholder guards against classes that refer to each other.
        """
        if module in self._refs:
            return self._refs[module]
        # A placeholder, so two hand-written classes naming each other cannot recurse forever
        self._refs[module] = None
        info: RefInfo | None = None
        path = self.path_of(module)
        if path is not None:
            marker = None if self.layout.namespaced else self.written_marker(path)
            if marker is None:
                marker = self._inferred_marker(path)
            if marker is not None:
                info = RefInfo(module, marker)
        self._refs[module] = info
        return info

    def written_marker(self, path: Path) -> dict[str, Any] | None:
        """Returns the `__bhom__` marker written in a file, or None when it has none or the file cannot be parsed. Results are cached.

        Generated files always carry one; hand-written classes usually do not.
        """
        if path not in self._written:
            try:
                self._written[path] = find_marker(ast.parse(path.read_text(encoding="utf-8")))
            except (SyntaxError, ValueError):
                self._written[path] = None
        return self._written[path]

    def assembly_markers(self, assembly: str) -> list[tuple[tuple[str, ...], dict[str, Any]]]:
        """Lists the written markers of every class in an assembly folder, each with its folders below the assembly folder. Results are cached.

        `infer_marker` uses them to work out the namespace and repository of a hand-written class from the generated classes around it.
        """
        if assembly not in self._assemblies:
            found: list[tuple[tuple[str, ...], dict[str, Any]]] = []
            folder = self.root / assembly
            if folder.is_dir():
                for path in sorted(folder.rglob("*.py")):
                    if path.name in NOT_CLASS_FILES:
                        continue
                    marker = self.written_marker(path)
                    if marker is not None:
                        found.append((path.relative_to(folder).parts[:-1], marker))
            self._assemblies[assembly] = found
        return self._assemblies[assembly]

    def _inferred_marker(self, path: Path) -> dict[str, Any] | None:
        """Parses a file and works out the marker of its first class, returning None if the file has no class or the marker cannot be worked out.

        Used by `ref` when a referenced module has no written marker: a hand-written one, or any in the namespace layout.
        """
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"))
        except SyntaxError:
            return None
        classes = [n for n in tree.body if isinstance(n, ast.ClassDef)]
        if not classes:
            return None
        try:
            return self.marker_of(path, classes[0], tree).marker
        except ValueError:
            return None

def find_marker(tree: ast.Module) -> dict[str, Any] | None:
    """Finds the `__bhom__` annotated assignment in a parsed module and returns its literal value, or None when there is none.

    The reader's first look at a file: generated classes state their C# name, namespace and repository this way.
    """
    for node in ast.walk(tree):
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name) and node.target.id == "__bhom__" and node.value is not None:
            return ast.literal_eval(node.value)
    return None

def collect_imports(tree: ast.Module) -> dict[str, tuple[str, str]]:
    """Maps each name imported with `from ... import` in a parsed module to its (module, original name), using the alias as the key.

    The reader uses it to resolve aliased and cross-module references in annotations.
    """
    imports: dict[str, tuple[str, str]] = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module:
            for alias in node.names:
                imports[alias.asname or alias.name] = (node.module, alias.name)
    return imports

def name_of(node: ast.expr, imports: dict[str, tuple[str, str]]) -> str | None:
    """Returns the original name behind a `Name` or `module.Name` expression, undoing import aliases, or None for other expressions.

    The reader uses it to recognise `Field`, `Annotated`, `ClassVar` and base classes however they were imported.
    """
    if isinstance(node, ast.Name):
        return imports.get(node.id, (None, node.id))[1]
    if isinstance(node, ast.Attribute):
        return node.attr
    return None

# ------------------------------------------------------------------------------------------------ inferring the marker

def namespace_prefix(markers: list[tuple[tuple[str, ...], dict[str, Any]]]) -> str | None:
    """Works out the C# namespace of an assembly folder itself from its generated classes, as the most common prefix once the class's folders are removed.

    Lets `infer_marker` give a hand-written class in a new subfolder the right namespace.
    """
    prefixes: Counter[str] = Counter()
    for folders, marker in markers:
        segments = str(marker["namespace"]).split(".")
        if not folders:
            prefixes[".".join(segments)] += 1
        elif tuple(segments[-len(folders):]) == folders:
            prefixes[".".join(segments[:-len(folders)])] += 1
    return prefixes.most_common(1)[0][0] if prefixes else None

def infer_kind(cls: ast.ClassDef, imports: dict[str, tuple[str, str]], resolver: Resolver) -> tuple[str, bool]:
    """Decides the kind (class, abstract, interface or enum) and whether it is a flags enum from the base classes of a class that has no marker.

    Part of working out a hand-written class's marker; raises ValueError when the class has no usable base.
    """
    originals: set[str] = set()
    referenced: list[str] = []
    for base in cls.bases:
        head = base.value if isinstance(base, ast.Subscript) else base
        original = name_of(head, imports)
        if original is None:
            continue
        if original in ENUM_BASES:
            return "enum", original in FLAG_BASES
        originals.add(original)
        module = imports.get(head.id, ("", ""))[0] if isinstance(head, ast.Name) else ""
        if resolver.layout.is_class_module(module):
            ref = resolver.ref(module)
            if ref is not None:
                referenced.append(ref.kind)
    if originals & MODEL_BASES or any(k in ("class", "abstract", "struct") for k in referenced):
        return ("abstract" if "ABC" in originals else "class"), False
    if originals:
        return "interface", False
    raise ValueError(f"{cls.name} has no base class; derive it from SchemaModel, a bhom_schema class, Enum or an interface")

def infer_marker(path: Path, root: Path, cls: ast.ClassDef, imports: dict[str, tuple[str, str]], resolver: Resolver) -> Inferred:
    """Works out the `__bhom__` marker of a hand-written class from its folder and the generated classes around it: namespace, repository, kind and C# name.

    Lets a developer add a class in a pull request without writing a marker; the reader records a note saying it was worked out.
    """
    parts = path.relative_to(root).parts
    if len(parts) < 2:
        raise ValueError("the file must be inside an assembly folder, for example Structure_oM/Elements/<Name>.py")
    assembly = parts[0]
    folders = tuple(parts[1:-1])
    markers = resolver.assembly_markers(assembly)
    if not markers:
        raise ValueError(f"{assembly} is not an existing assembly folder (it has no generated class); put new classes in an existing assembly folder")

    siblings: Counter[str] = Counter(str(m["namespace"]) for f, m in markers if f == folders)
    if siblings:
        namespace = siblings.most_common(1)[0][0]
    else:
        prefix = namespace_prefix(markers)
        if prefix is None:
            raise ValueError(f"the namespace of the folders in {assembly} could not be worked out; add a __bhom__ marker")
        namespace = ".".join([prefix, *folders])

    repos: Counter[str] = Counter(str(m["repo"]) for _, m in markers if m.get("repo"))
    repo = repos.most_common(1)[0][0] if repos else None
    kind, flags = infer_kind(cls, imports, resolver)

    marker: dict[str, Any] = {
        "clr_name": f"{namespace}.{clr_simple_name(cls)}",
        "assembly": assembly,
        "namespace": namespace,
        "kind": kind,
    }
    if repo:
        marker["repo"] = repo
    if flags:
        marker["flags"] = True
    if kind == "enum":
        renamed = renamed_members(cls)
        if renamed:
            marker["renamed_members"] = renamed
    note = f"no __bhom__ marker was written, so it was worked out: C# name {marker['clr_name']}, repository {repo or 'unknown'}, kind {kind}"
    return Inferred(marker, [note])

def clr_simple_name(cls: ast.ClassDef) -> str:
    """Returns the C# name of a class without its namespace: its Python name, with the `_N` of a generic class written as `` `N ``."""
    count = len(cls.type_params)
    suffix = f"_{count}"
    if count and cls.name.endswith(suffix):
        return cls.name[:-len(suffix)] + f"`{count}"

    return cls.name + (f"`{count}" if count else "")

def renamed_members(cls: ast.ClassDef) -> dict[str, str]:
    """Returns the members of an enum whose Python name is a keyword with `_` added (`None_`), by their Python name, with their C# name."""
    members = [s.targets[0].id for s in cls.body if isinstance(s, ast.Assign) and isinstance(s.targets[0], ast.Name)]
    return {m: m[:-1] for m in members if m.endswith("_") and keyword.iskeyword(m[:-1])}

def is_flags(cls: ast.ClassDef, imports: dict[str, tuple[str, str]]) -> bool:
    """Tells whether a class is a flags enum, from its base classes."""
    return any(name_of(base, imports) in FLAG_BASES for base in cls.bases)

def index_marker(path: Path, cls: ast.ClassDef, imports: dict[str, tuple[str, str]], resolver: Resolver) -> Inferred:
    """Builds the marker of a class in the namespace layout: its C# name and namespace from its module path, the rest from the type index.

    A class that is not in the index yet (added by hand) is worked out: its assembly is the one that owns its namespace or the longest namespace above
    it, else `resolver.default_assembly` (the PR label `assembly:<Assembly>`); its kind comes from its bases. Raises ValueError when no assembly is found.
    """
    parts = path.relative_to(resolver.root).with_suffix("").parts
    if parts[-1] != cls.name:
        raise ValueError(f"the file of {cls.name} must be named {cls.name}.py, because its module path is its C# name")

    namespace = ".".join(parts[:-1])
    clr = f"{namespace}.{clr_simple_name(cls)}"
    index = resolver.index
    notes: list[str] = []
    if clr in index.kind_by_type:
        assembly = index.assembly_by_type[clr]
        kind = index.kind_by_type[clr]
        details = dict(index.details_by_type.get(clr, {}))
    else:
        owner = index.owner_of(namespace)
        assembly = owner or resolver.default_assembly
        if assembly is None:
            raise ValueError(f"no assembly owns the namespace {namespace} or a namespace above it; add the label assembly:<Assembly> to the pull request, "
                             "for example assembly:Structure_oM")
        if assembly not in index.assemblies:
            raise ValueError(f"the assembly {assembly} is not in the type index")

        kind = infer_kind(cls, imports, resolver)[0]
        details: dict[str, Any] = {}
        if kind == "enum" and renamed_members(cls):
            details["renamed_members"] = renamed_members(cls)
        source = f"the owner of {namespace}" if owner == assembly and owner else "the assembly label of the pull request"
        notes.append(f"not in the type index yet, so it was worked out: C# name {clr}, assembly {assembly} ({source}), kind {kind}")

    marker: dict[str, Any] = {"clr_name": clr, "assembly": assembly, "namespace": namespace, "kind": kind}
    repo = index.repo_by_assembly.get(assembly)
    if repo:
        marker["repo"] = repo
    if is_flags(cls, imports):
        marker["flags"] = True
    marker.update(details)
    return Inferred(marker, notes)

# ------------------------------------------------------------------------------------------------ annotations

@dataclass
class Converter:
    """Python annotation to canonical C# type text, the inverse of the C# TypeMapper."""
    imports: dict[str, tuple[str, str]]
    type_params: set[str]
    resolver: Resolver
    self_marker: dict[str, Any]
    self_name: str
    metadata: list[ast.expr] = field(default_factory=lambda: [])

    def origin(self, local: str) -> tuple[str | None, str]:
        """Returns the (module, original name) of an imported name, or (None, name) for builtins and local names.

        The Converter uses it to decide whether a name is a bhom_schema class or a primitive.
        """
        if local in self.imports:
            return self.imports[local]
        return None, local

    def original(self, node: ast.expr) -> str:
        """Returns the original name behind a Name or module.Name node, raising ValueError for any other expression.

        The Converter uses it to read the head of an annotation however it was imported.
        """
        name = name_of(node, self.imports)
        if name is None:
            raise ValueError(f"unsupported expression: {ast.unparse(node)}")
        return name

    def convert(self, node: ast.expr) -> tuple[str, bool]:
        """Converts a Python annotation to canonical C# type text and says whether it is a value type on the Python side. Raises ValueError for unsupported annotations.

        The inverse of the C# TypeMapper: used by the reader for field types, base classes and type-parameter bounds.
        """
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            return self.convert(ast.parse(node.value, mode="eval").body)

        if isinstance(node, ast.Subscript) and self.original(node.value) == "Annotated":
            # A ClrType marker is not the type: read_field matches it with what this gives
            elements = list(node.slice.elts) if isinstance(node.slice, ast.Tuple) else [node.slice]
            self.metadata = elements[1:]
            return self.convert(elements[0])

        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.BitOr):
            for kept, other in ((node.left, node.right), (node.right, node.left)):
                if is_none(other):
                    return self._nullable(kept)
            raise ValueError(f"unsupported union: {ast.unparse(node)}; only 'X | None' is supported")

        if isinstance(node, ast.Name):
            return self._named(node.id, [])

        if isinstance(node, ast.Attribute):
            if node.attr in PRIMITIVES:
                return PRIMITIVES[node.attr], node.attr in VALUE_TYPES
            raise ValueError(f"unsupported type '{ast.unparse(node)}'; use {SUPPORTED}")

        if isinstance(node, ast.Subscript):
            head = self.original(node.value)
            elements = list(node.slice.elts) if isinstance(node.slice, ast.Tuple) else [node.slice]
            if head == "Optional":
                return self._nullable(elements[0])
            if head == "Union":
                kept = [e for e in elements if not is_none(e)]
                if len(kept) == 1 and len(kept) < len(elements):
                    return self._nullable(kept[0])
                raise ValueError(f"unsupported union: {ast.unparse(node)}; only 'X | None' is supported")
            if head == "Callable":
                return "System.Delegate", False
            if head in ("Polymorphic", "SkipJsonSchema"):
                # Wrappers that only change how the field reads and writes JSON; for C# it is the plain type
                return self.convert(elements[0])
            head = TYPING_ALIASES.get(head, head)
            args = [self.convert(a)[0] for a in elements]
            if head == "list":
                return f"{LIST}<{args[0]}>", False
            if head == "set":
                return f"{SET}<{args[0]}>", False
            if head == "dict":
                return f"{DICT}<{args[0]}, {args[1]}>", False
            if head == "tuple":
                return f"System.Tuple<{', '.join(args)}>", False
            if not isinstance(node.value, ast.Name):
                raise ValueError(f"unsupported type '{ast.unparse(node)}'; use {SUPPORTED}")
            return self._named(node.value.id, args)

        raise ValueError(f"unsupported annotation: {ast.unparse(node)}")

    def _nullable(self, node: ast.expr) -> tuple[str, bool]:
        """Converts the type inside an optional annotation, adding `?` when it is a value type that is not already nullable.

        Handles `X | None`, `Optional[X]` and `Union[X, None]`.
        """
        inner, value = self.convert(node)
        return (inner + "?" if value and not inner.endswith("?") else inner), False

    def _named(self, local: str, args: list[str]) -> tuple[str, bool]:
        """Converts a plain or subscripted class name to C# type text: a type parameter, the class itself, a bhom_schema class found through the resolver, or a primitive.

        Raises ValueError when the name cannot be resolved.
        """
        if local in self.type_params:
            return local, False
        if local == self.self_name and local not in self.imports:
            ref = RefInfo("", self.self_marker)
            return self._constructed(ref, args), ref.kind in ("enum", "struct")

        module, original = self.origin(local)
        if module is not None and self.resolver.layout.is_class_module(module):
            ref = self.resolver.ref(module)
            if ref is None:
                raise ValueError(f"cannot resolve {local} from {module}")
            return self._constructed(ref, args), ref.kind in ("enum", "struct")
        if original in PRIMITIVES:
            return PRIMITIVES[original], original in VALUE_TYPES
        raise ValueError(f"unsupported type '{local}'; use {SUPPORTED}")

    @staticmethod
    def _constructed(ref: RefInfo, args: list[str]) -> str:
        """Builds the C# text of a referenced class, adding generic arguments, or its own parameter names when it is generic and none are given.

        Called by `_named` once the referenced class is known.
        """
        if args:
            return f"{ref.base_name}<{', '.join(args)}>"
        if "`" in ref.clr_name:
            return f"{ref.base_name}<{', '.join(ref.marker.get('generic_params', {}).keys())}>"
        return ref.base_name

def is_none(node: ast.expr) -> bool:
    """Returns True when an expression is the constant `None`.

    Used by the reader to spot `X | None` and `Optional` annotations.
    """
    return isinstance(node, ast.Constant) and node.value is None

def is_class_var(node: ast.expr, converter: Converter) -> bool:
    """Returns True when an annotation is `ClassVar` (bare or subscripted), after resolving imports.

    The reader skips such attributes because they are not C# properties.
    """
    head = node.value if isinstance(node, ast.Subscript) else node
    return name_of(head, converter.imports) == "ClassVar"

# ------------------------------------------------------------------------------------------------ files

def read_file(path: Path, root: Path, resolver: Resolver | None = None, errors: list[ReadError] | None = None) -> TypeInfo | None:
    """Reads one Python module into a TypeInfo, or None when it has no class or cannot be parsed. Problems go into `errors`, or are raised as ReadErrors when no list is given.

    Called by `read_package` for each file, and by the py2cs check for one file at a time.
    """
    resolver = resolver or Resolver(root)
    relative = path.relative_to(resolver.root).as_posix()
    problems: list[ReadError] = []

    def error(line: int, message: str) -> None:
        """Records a problem with the file's relative path, a line and a message.

        Collects what `_read` reports so `read_file` can hand it on or raise it.
        """
        problems.append(ReadError(relative, line, message))

    info = _read(path, resolver, error)
    if errors is not None:
        errors.extend(problems)
    elif problems:
        raise ReadErrors(problems)
    return info

def _read(path: Path, resolver: Resolver, error: Callable[[int, str], None]) -> TypeInfo | None:
    """Parses a module with ast and builds its TypeInfo: marker (written or worked out), generic parameters, bases, fields or enum members, and interface properties. Problems are passed to `error`.

    The working part of `read_file`; this is how the Python side of the schema becomes a manifest.
    """
    source = path.read_text(encoding="utf-8")
    try:
        tree = ast.parse(source)
    except SyntaxError as e:
        error(e.lineno or 0, f"not valid Python: {e.msg}")
        return None

    classes = [n for n in tree.body if isinstance(n, ast.ClassDef)]
    if not classes:
        return None

    for extra in classes[1:]:
        error(extra.lineno, f"only one class per file is read; move {extra.name} to its own file")

    cls = classes[0]
    imports = collect_imports(tree)
    try:
        inferred = resolver.marker_of(path, cls, tree)
    except ValueError as e:
        what = "is not in the type index and it" if resolver.layout.namespaced else "has no __bhom__ marker and it"
        error(cls.lineno, f"{cls.name} {what} could not be worked out: {e}")
        return None
    marker, notes = inferred.marker, inferred.notes

    type_params = {tp.name for tp in cls.type_params}
    kind = str(marker.get("kind", "class"))
    converter = Converter(imports, type_params, resolver, marker, cls.name)

    generic_params: list[GenericParam] = []
    declared = marker.get("generic_params", {})
    for tp in cls.type_params:
        constraints = list(declared.get(tp.name, []))
        if tp.name not in declared and isinstance(tp, ast.TypeVar) and tp.bound is not None:
            try:
                constraints = [converter.convert(tp.bound)[0]]
            except ValueError as e:
                error(cls.lineno, f"type parameter {tp.name}: {e}")
        generic_params.append(GenericParam(tp.name, constraints))

    base_name = str(marker["clr_name"]).split("`")[0].replace("+", ".")
    canonical = base_name + (f"<{', '.join(p.name for p in generic_params)}>" if generic_params else "")

    bases: list[str] = []
    for base in cls.bases:
        head = base.value if isinstance(base, ast.Subscript) else base
        if name_of(head, imports) in IGNORED_BASES:
            continue
        try:
            bases.append(converter.convert(base)[0])
        except ValueError as e:
            error(cls.lineno, f"base {ast.unparse(base)}: {e}")

    # A Python base only says list, dict or set: the marker keeps the C# base when it uses another collection
    exact = {same_collections(str(b)): str(b) for b in marker.get("clr_bases", [])}
    bases = [exact.get(b, b) for b in bases]

    info = TypeInfo(
        clr_name=str(marker["clr_name"]), name=canonical, python_name=cls.name,
        relative_path=path.relative_to(resolver.root).as_posix(), namespace=str(marker["namespace"]), assembly=str(marker["assembly"]),
        kind=kind, repo=marker.get("repo"), description=ast.get_docstring(cls), flags=bool(marker.get("flags", False)),
        bases=bases, generic_params=generic_params, notes=notes)

    lines = source.splitlines()
    renamed: dict[str, str] = dict(marker.get("renamed_members", {}))
    for stmt in cls.body:
        if isinstance(stmt, ast.AnnAssign) and isinstance(stmt.target, ast.Name) and stmt.target.id != "__bhom__":
            name = stmt.target.id
            if is_class_var(stmt.annotation, converter):
                continue
            if name.startswith("_"):
                error(stmt.lineno, f"{name}: a field name cannot start with an underscore (Pydantic treats it as private)")
                continue
            try:
                info.properties.append(read_field(stmt, converter))
            except ValueError as e:
                error(stmt.lineno, f"{name}: {e}")
        elif kind == "enum" and isinstance(stmt, ast.Assign) and isinstance(stmt.targets[0], ast.Name):
            py_name = stmt.targets[0].id
            comment = lines[stmt.lineno - 2].strip() if stmt.lineno >= 2 and lines[stmt.lineno - 2].strip().startswith("# ") else None
            info.members.append(MemberInfo(renamed.get(py_name, py_name), ast.unparse(stmt.value), comment[2:] if comment else None))

    if kind == "interface":
        for name, entry in marker.get("properties", {}).items():
            info.properties.append(PropertyInfo(name=name, clr_type=entry["type"], py_name=name, description=entry.get("description")))
    return info

def is_field_call(node: ast.expr, converter: Converter) -> bool:
    """Returns True when an expression is a call of pydantic `Field`, however it was imported.

    `read_field` uses it to find defaults and descriptions.
    """
    return isinstance(node, ast.Call) and name_of(node.func, converter.imports) == "Field"

def is_ellipsis(node: ast.expr) -> bool:
    """Returns True when an expression is the `...` constant, which Pydantic's `Field(...)` uses for a required field.

    Used by `read_field` to tell required fields from fields with a default.
    """
    return isinstance(node, ast.Constant) and node.value is Ellipsis

def read_field(stmt: ast.AnnAssign, converter: Converter) -> PropertyInfo:
    """Reads one annotated class attribute into a PropertyInfo: C# type, quantity, display text and dynamic markers from `Annotated`, and default, factory, description and alias from `Field`.

    The C# type is the best match between the default for the Python type and the one recorded for the field, in a `ClrType` marker or the type index.
    Called by `_read` for each field of a class.
    """
    assert isinstance(stmt.target, ast.Name)
    py_name = stmt.target.id
    converter.metadata = []
    default, _ = converter.convert(stmt.annotation)
    recorded = declared_clr(stmt.annotation, converter) or converter.self_marker.get("fields", {}).get(py_name)
    clr = clr_types.best_match(default, recorded)

    prop = PropertyInfo(name=py_name, py_name=py_name, clr_type=clr)
    for meta in converter.metadata:
        if not isinstance(meta, ast.Call):
            continue
        kind = converter.original(meta.func)
        if kind == "Quantity":
            prop.quantity = (str(ast.literal_eval(meta.args[0])), str(ast.literal_eval(meta.args[1])))
        elif kind == "DisplayText":
            prop.display_text = str(ast.literal_eval(meta.args[0]))
        elif kind == "DynamicProperty":
            prop.dynamic = True

    value = stmt.value
    if isinstance(value, ast.Call) and is_field_call(value, converter):
        # Field(x, ...) and Field(default=x, ...) both give a default; Field(...) with an ellipsis means required
        if value.args and not is_ellipsis(value.args[0]):
            prop.has_default, prop.default = True, ast.unparse(value.args[0])
        for kw in value.keywords:
            if kw.arg == "default" and not is_ellipsis(kw.value):
                prop.has_default, prop.default = True, ast.unparse(kw.value)
            elif kw.arg == "default_factory":
                prop.has_default, prop.default = True, "<factory> " + ast.unparse(kw.value)
            elif kw.arg == "description":
                prop.description = str(ast.literal_eval(kw.value))
            elif kw.arg == "alias":
                prop.name = str(ast.literal_eval(kw.value))
    elif value is not None and not is_ellipsis(value):
        prop.has_default, prop.default = True, ast.unparse(value)
    return prop

def declared_clr(node: ast.expr, converter: Converter) -> str | None:
    """Returns the C# type of a `ClrType` marker in the outer `Annotated` of a field annotation, or None when it has none."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        node = ast.parse(node.value, mode="eval").body
    if not isinstance(node, ast.Subscript) or name_of(node.value, converter.imports) != "Annotated" or not isinstance(node.slice, ast.Tuple):
        return None
    for meta in node.slice.elts[1:]:
        if isinstance(meta, ast.Call) and name_of(meta.func, converter.imports) == "ClrType" and meta.args:
            return str(ast.literal_eval(meta.args[0]))
    return None

def read_package(package_root: Path, errors: list[ReadError] | None = None, default_assembly: str | None = None) -> Manifest:
    """Reads every class module of a package in either layout (see layout.py) into a manifest keyed by C# name. Both layouts of the same classes give the
    same manifest but for the file paths.

    `default_assembly` is the assembly of a class in a namespace no assembly owns (the PR label `assembly:<Assembly>`). Problems go into `errors`, or are
    raised together as ReadErrors when no list is given. It is the Python side of every py2cs command: manifest, diff, check, align, plan and verify.
    """
    problems: list[ReadError] = []
    resolver = Resolver(package_root, default_assembly)
    manifest: Manifest = {}
    for path in resolver.layout.class_files():
        info = read_file(path, resolver.root, resolver, problems)
        if info is None:
            continue
        if info.clr_name in manifest:
            problems.append(ReadError(info.relative_path, 0, f"{info.clr_name} is already declared in {manifest[info.clr_name].relative_path}"))
            continue
        manifest[info.clr_name] = info
    if errors is not None:
        errors.extend(problems)
    elif problems:
        raise ReadErrors(problems)
    return manifest
