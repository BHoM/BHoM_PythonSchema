"""`type_info`, `clr_name` and the C# field types: what the runtime knows about a class without reading its `__bhom__` block, and the integer range check.

The stand-in classes here need no generated output; the last test reads the committed classes in `src`.
"""

from __future__ import annotations

import types
from collections.abc import Callable, Iterator
from datetime import datetime
from enum import Enum
from typing import Annotated, Any, ClassVar
from uuid import UUID

import pytest
from pydantic import BaseModel, ValidationError

import bhom_schema._support.type_info as type_info_module
from bhom_schema._support import BHoMEnum, ClrType, Polymorphic, SchemaModel
from bhom_schema._support.clr_types import best_match, clr_elements, fits, integer_range, split_generic
from bhom_schema._support.type_info import Index, clr_name, default_clr, field_markers, integer_check, kind_of, type_info
from py2cs.reader import read_package
from support import REPO, index_problems, type_info_problems

class IShape:
    """A stand-in interface with a marker."""
    __bhom__: ClassVar[dict[str, Any]] = {"clr_name": "BH.oM.Test.IShape", "assembly": "Test_oM", "namespace": "BH.oM.Test", "repo": "BHoM/BHoM", "kind": "interface"}

class Hand(BHoMEnum):
    """A stand-in enum whose member None is renamed."""
    __bhom__: ClassVar[dict[str, Any]] = {"clr_name": "BH.oM.Test.Hand", "kind": "enum", "renamed_members": {"None_": "None"}}
    None_ = 0
    Left = 1

class Counter(SchemaModel):
    """A stand-in class with integer fields of several C# types."""
    __bhom__: ClassVar[dict[str, Any]] = {"clr_name": "BH.oM.Test.Counter", "assembly": "Test_oM", "namespace": "BH.oM.Test", "repo": "BHoM/BHoM", "kind": "class"}
    Count: int = 0
    Total: Annotated[int, ClrType("long")] = 0
    Level: Annotated[int | None, ClrType("byte?")] = None
    Sizes: Annotated[list[int], ClrType("System.Collections.Generic.List<short>")] = []
    Plain: list[int] = []
    Named: dict[str, int] = {}
    Side: Hand = Hand.Left
    Flag: bool = False

class Tally(Counter):
    """A stand-in subclass that declares one more field and inherits the others."""
    __bhom__: ClassVar[dict[str, Any]] = {"clr_name": "BH.oM.Test.Tally", "assembly": "Test_oM", "kind": "class"}
    Extra: int = 0

@pytest.fixture
def fresh_caches() -> Iterator[None]:
    """Clears the cached type facts before and after a test that changes the index."""
    def clear() -> None:
        """Clears every cache that depends on the index."""
        type_info.cache_clear()
        integer_check.cache_clear()

    clear()
    yield
    clear()

def bh_class(module: str, source: str, name: str) -> type:
    """Builds a class in a module under `BH.`, the way the namespace layout will place it, from its source."""
    namespace: dict[str, Any] = {"__name__": module, "SchemaModel": SchemaModel, "Enum": Enum}
    exec(source, namespace)
    built: type = namespace[name]
    return built

def test_the_csharp_name_comes_from_the_marker_in_the_old_layout():
    """Checks that a class in today's layout keeps the name its marker gives, and that a class with no marker keeps its Python name."""
    assert clr_name(Counter) == "BH.oM.Test.Counter"
    assert clr_name(datetime) == "datetime"

def test_the_csharp_name_comes_from_the_module_path_under_bh():
    """Checks the namespace layout: `BH.oM.X.Bar.Bar` is `BH.oM.X.Bar`, and a generic `ILink_1[TNode]` is ``ILink`1``, with no marker."""
    bar = bh_class("BH.oM.Structure.Elements.Bar", "class Bar(SchemaModel):\n    Length: float = 0.0\n", "Bar")
    link = bh_class("BH.oM.Analytical.Elements.ILink_1", "class ILink_1[TNode]:\n    pass\n", "ILink_1")
    assert clr_name(bar) == "BH.oM.Structure.Elements.Bar"
    assert clr_name(link) == "BH.oM.Analytical.Elements.ILink`1"
    assert type_info(bar).namespace == "BH.oM.Structure.Elements"

def test_a_class_under_bh_that_nothing_describes_gets_its_kind_from_its_bases():
    """Checks the kind worked out for a hand-written class: a model is a class, an Enum an enum, anything else an interface; a class outside `BH.` has none."""
    model = bh_class("BH.oM.Test.Truss", "class Truss(SchemaModel):\n    pass\n", "Truss")
    enum = bh_class("BH.oM.Test.Grade", "class Grade(Enum):\n    A = 1\n", "Grade")
    interface = bh_class("BH.oM.Test.IFrame", "class IFrame:\n    pass\n", "IFrame")
    assert (kind_of(model), kind_of(enum), kind_of(interface)) == ("class", "enum", "interface")
    assert kind_of(datetime) is None and kind_of("not a class") is None
    assert type_info(model).assembly is None

def test_the_marker_gives_the_facts_when_there_is_no_index():
    """Checks that the marker's assembly, repository, kind and namespace come through, and that its other keys are details."""
    info = type_info(Counter)
    assert (info.assembly, info.repo, info.kind, info.namespace) == ("Test_oM", "BHoM/BHoM", "class", "BH.oM.Test")
    assert type_info(Hand).details == {"renamed_members": {"None_": "None"}}
    assert Hand.bhom_members() == {"None": Hand.None_, "Left": Hand.Left}

def test_the_index_wins_over_the_marker(monkeypatch: pytest.MonkeyPatch, fresh_caches: None):
    """Checks that the type index gives the assembly, repository, kind, details and recorded field types, ahead of the marker."""
    found = Index()
    found.add("Other_oM", types.SimpleNamespace(
        REPO="BHoM/Other", TYPES={"BH.oM.Test.Counter": ("abstract", ("BH.oM.Base.IObject",))},
        DETAILS={"BH.oM.Test.Counter": {"fields": {"Count": "long"}, "notes": ["moved"]}}))
    monkeypatch.setattr(type_info_module, "index", lambda: found)
    info = type_info(Counter)
    assert (info.assembly, info.repo, info.kind, info.ancestors) == ("Other_oM", "BHoM/Other", "abstract", ("BH.oM.Base.IObject",))
    assert info.details["notes"] == ["moved"]
    assert info.field_type("Count") == "long"
    assert ClrType("long") in field_markers(Counter, "Count")
    assert Counter(Count=2 ** 40).Count == 2 ** 40

def test_an_inherited_field_takes_its_type_from_the_class_that_declares_it(monkeypatch: pytest.MonkeyPatch, fresh_caches: None):
    """Checks that the index records a field once, on the class that declares it, and that a subclass finds it there."""
    found = Index()
    found.add("Test_oM", types.SimpleNamespace(TYPES={"BH.oM.Test.Counter": ("class", ()), "BH.oM.Test.Tally": ("class", ())},
                                               DETAILS={"BH.oM.Test.Counter": {"fields": {"Count": "long"}}}))
    monkeypatch.setattr(type_info_module, "index", lambda: found)
    assert type_info(Tally).field_type("Count") == "long"
    assert type_info(Tally).field_type("Extra") == "int"
    assert ClrType("long") in field_markers(Tally, "Count")

def test_a_csharp_name_finds_its_class_through_the_registries(monkeypatch: pytest.MonkeyPatch, fresh_caches: None):
    """Checks `type_info` given a C# name: the class comes from the registries; a name no class has raises KeyError."""
    import bhom_schema._support.polymorphic as polymorphic

    monkeypatch.setattr(polymorphic, "registered_classes", lambda: {"BH.oM.Test.Counter": ("Counter", ())})
    monkeypatch.setattr(polymorphic, "load_class", lambda location: Counter)
    assert type_info("BH.oM.Test.Counter").cls is Counter
    with pytest.raises(KeyError, match="BH.oM.Test.Nothing"):
        type_info("BH.oM.Test.Nothing")

@pytest.mark.parametrize(("annotation", "expected"), [
    (int, "int"), (int | None, "int?"), (float | None, "double?"), (str | None, "string"), (UUID | None, "System.Guid?"),
    (list[float] | None, "System.Collections.Generic.List<double>"), (set[str], "System.Collections.Generic.HashSet<string>"),
    (dict[str, list[int]], "System.Collections.Generic.Dictionary<string, System.Collections.Generic.List<int>>"),
    (tuple[int, str], "System.Tuple<int, string>"), (Any, "object"), (Callable[..., Any], "System.Delegate"),
    (Polymorphic[IShape], "BH.oM.Test.IShape"), (Hand | None, "BH.oM.Test.Hand?"), (Counter | None, "BH.oM.Test.Counter"),
    (Annotated[int, ClrType("long")], "long"), (int | str, "object"),
])
def test_the_default_csharp_type_of_an_annotation(annotation: Any, expected: str):
    """Checks the default C# type of Python annotations, as the generator's TypeMapper writes it: `?` only on value types."""
    assert default_clr(annotation) == expected

def test_a_field_type_is_the_recorded_one_or_the_default():
    """Checks `field_type`: a `ClrType` marker gives the type, else the default of the annotation; an unknown field raises KeyError."""
    info = type_info(Counter)
    assert [info.field_type(name) for name in ("Count", "Total", "Level", "Plain")] == ["int", "long", "byte?", "System.Collections.Generic.List<int>"]
    assert info.declared_field_type("Count") is None
    with pytest.raises(KeyError):
        info.field_type("Missing")

@pytest.mark.parametrize(("clr", "expected"), [
    ("long[]", "long"), ("System.Collections.Generic.List<long>", "long"), ("System.Collections.Generic.Dictionary<string, System.Collections.Generic.List<int>>", "System.Collections.Generic.List<int>"),
    ("double[,]", None), ("int", None), ("double?", None), (None, None),
])
def test_the_element_type_of_a_collection(clr: str | None, expected: str | None):
    """Checks `clr_elements`, which the tables read the element column types from, unchanged by its move to `clr_types`."""
    assert clr_elements(clr) == expected

def test_split_generic_reads_nested_arguments_and_arrays():
    """Checks that type arguments are split at the top level only, and that an array is a `[]` of its element."""
    assert split_generic("System.Collections.Generic.Dictionary<string, System.Tuple<int, double>>") == ("System.Collections.Generic.Dictionary", ["string", "System.Tuple<int, double>"])
    assert split_generic("double[,]") == ("[]", ["double[]"])
    assert split_generic("System.Collections.Generic.Dictionary<string, double[,]>") == ("System.Collections.Generic.Dictionary", ["string", "double[,]"])
    assert split_generic("BH.oM.Geometry.Point") == ("BH.oM.Geometry.Point", [])

@pytest.mark.parametrize(("default", "existing", "expected"), [
    ("System.Collections.Generic.List<int>", "System.Collections.Generic.IReadOnlyList<long>", True),
    ("System.Collections.Generic.List<int>", "long[]", True),
    ("System.Collections.Generic.List<System.Collections.Generic.List<double>>", "double[,]", True),
    ("System.Collections.Generic.List<BH.oM.Geometry.Point>", "System.Collections.Generic.HashSet<BH.oM.Geometry.Point>", True),
    ("System.Collections.Generic.HashSet<int>", "System.Collections.Generic.List<int>", False),
    ("System.Collections.Generic.List<BH.oM.Base.IFragment>", "BH.oM.Base.FragmentSet", True),
    ("System.Collections.Generic.Dictionary<string, int>", "System.Collections.Generic.List<int>", False),
    ("System.Collections.Generic.Dictionary<BH.oM.Test.Hand, System.Collections.Generic.List<System.Collections.Generic.List<double>>>",
     "System.Collections.Generic.Dictionary<BH.oM.Test.Hand, double[,]>", True),
    ("string", "char?", True),
    ("System.Collections.Generic.List<double>", "System.Collections.Generic.List<string>", False),
    ("System.Collections.Generic.Dictionary<string, double>", "System.Collections.ObjectModel.ReadOnlyDictionary<string, float>", True),
    ("System.Collections.Generic.List<System.Tuple<BH.oM.Test.Hand, double>>", "System.Collections.Generic.Dictionary<BH.oM.Test.Hand, double>", True),
    ("System.Collections.Generic.HashSet<string>", "System.Collections.Generic.SortedSet<char>", True),
    ("int", "long", True), ("int?", "long?", True), ("int?", "long", False), ("int", "double", False),
    ("double", "float", True), ("string", "char", True), ("System.DateTime", "System.DateTimeOffset", True),
    ("object", "System.IComparable", True), ("object", "System.Collections.Generic.List<object>", False),
    ("System.Delegate", "System.Func<int, double>", True), ("BH.oM.Geometry.Point", "BH.oM.Geometry.Point", True), ("BH.oM.Geometry.Point", "BH.oM.Geometry.Vector", False),
])
def test_which_existing_csharp_types_a_python_type_still_fits(default: str, existing: str, expected: bool):
    """Checks the best-match table: an existing C# type is kept when the Python type it came from could still stand for it."""
    assert fits(default, existing) is expected

@pytest.mark.parametrize(("default", "existing", "expected"), [
    ("int", None, "int"),
    ("System.Collections.Generic.List<int>", "System.Collections.Generic.IReadOnlyList<long>", "System.Collections.Generic.IReadOnlyList<long>"),
    ("System.Collections.Generic.List<double>", "System.Collections.Generic.IReadOnlyList<int>", "System.Collections.Generic.IReadOnlyList<double>"),
    ("System.Collections.Generic.HashSet<int>", "System.Collections.Generic.IReadOnlyList<int>", "System.Collections.Generic.HashSet<int>"),
    ("int?", "long", "long?"), ("int", "long?", "long"), ("double", "long", "double"), ("string", "long", "string"),
    ("System.Collections.Generic.List<string>", "long[]", "string[]"),
    ("System.Collections.Generic.List<System.Collections.Generic.List<int>>", "double[,]", "int[,]"),
    ("System.Collections.Generic.Dictionary<string, double>", "System.Collections.ObjectModel.ReadOnlyDictionary<string, long>",
     "System.Collections.ObjectModel.ReadOnlyDictionary<string, double>"),
    ("System.Collections.Generic.List<System.Tuple<BH.oM.Test.Hand, double>>", "System.Collections.Generic.Dictionary<BH.oM.Test.Hand, int>",
     "System.Collections.Generic.Dictionary<BH.oM.Test.Hand, double>"),
    ("BH.oM.Geometry.Point", "BH.oM.Geometry.Vector", "BH.oM.Geometry.Point"),
])
def test_the_csharp_type_of_a_field_is_the_best_match(default: str, existing: str | None, expected: str):
    """Checks that a recorded C# type stays while it fits, a collection keeps its kind and an integer its size when what they hold changes, and anything
    else takes the default of the Python type."""
    assert best_match(default, existing) == expected

def test_integer_ranges_by_keyword_and_system_name():
    """Checks the ranges of the C# integer types, by keyword, System name and nullable, and that other types have none."""
    assert integer_range("int") == (-2 ** 31, 2 ** 31 - 1)
    assert integer_range("System.UInt64") == (0, 2 ** 64 - 1)
    assert integer_range("byte?") == (0, 255)
    assert integer_range("double") is None

def test_an_int_field_is_a_csharp_int():
    """Checks that a plain `int` field refuses what a C# int cannot hold, naming the field and the range, and accepts the limits."""
    assert Counter(Count=2 ** 31 - 1).Count == 2 ** 31 - 1
    with pytest.raises(ValidationError, match=r"Count is 2147483648, which does not fit its C# type int \(-2147483648 to 2147483647\)"):
        Counter(Count=2 ** 31)

def test_a_recorded_integer_type_sets_the_range():
    """Checks `long`, an optional `byte` and a list of `short` from their ClrType markers."""
    assert Counter(Total=2 ** 40, Level=None).Total == 2 ** 40
    with pytest.raises(ValidationError, match="Level is -1, which does not fit its C# type byte"):
        Counter(Level=-1)

    with pytest.raises(ValidationError, match=r"Sizes\[1\] is 40000, which does not fit its C# type short"):
        Counter(Sizes=[1, 40000])

def test_collections_of_plain_ints_are_checked_item_by_item():
    """Checks the elements of a list and the values of a dictionary of `int`."""
    with pytest.raises(ValidationError, match=r"Plain\[0\] is -2147483649"):
        Counter(Plain=[-2 ** 31 - 1])

    with pytest.raises(ValidationError, match=r"Named\['a'\] is 2147483648"):
        Counter(Named={"a": 2 ** 31})

def test_an_assignment_out_of_range_is_refused_and_leaves_the_value():
    """Checks that the range check runs on assignment, and that the object keeps its old value when it fails."""
    counter = Counter(Count=5)
    with pytest.raises(ValidationError, match="Count is 2147483648"):
        counter.Count = 2 ** 31

    assert counter.Count == 5

def test_fields_without_integers_have_no_check():
    """Checks that enums, booleans and other fields get no integer check, so they cost nothing."""
    assert [integer_check(Counter, name) for name in ("Side", "Flag", "bhom_version")] == [None, None, None]

def test_a_generated_long_field_takes_a_long():
    """Checks a committed class: DeltaPayload.Timestamp is a C# long, so it takes a value a C# int could not."""
    from bhom_schema.Diffing_oM.DeltaPayload import DeltaPayload

    payload = DeltaPayload.model_validate({"StreamID": str(UUID(int=1)), "Diff": {}, "RevisionFrom": "", "RevisionTo": "", "Timestamp": 2 ** 40, "Signature": "", "Sender": "", "Comment": ""})
    assert payload.Timestamp == 2 ** 40

def test_every_committed_class_agrees_with_what_py2cs_reads():
    """Checks every committed class: the C# name, namespace, assembly, repository and kind from `type_info`, and the C# type of every field, equal what py2cs reads from the files.

    py2cs reads the files without running them and is checked against C# reflection elsewhere, so this ties the runtime to the C# for all the classes.
    """
    package = REPO / "src" / "bhom_schema"
    manifest = read_package(package)
    assert len(manifest) > 1000
    problems = type_info_problems(package, manifest)
    assert not problems, "\n".join(problems[:30])

def test_the_committed_type_index_agrees_with_the_markers():
    """Checks that the type index in `src`, written by the weekly generation, says what the markers of the committed classes say, for every class and field.

    Skipped until the generation has written `src/bhom_schema/_index`; from then on, a class whose marker and index disagree fails here.
    """
    package = REPO / "src" / "bhom_schema"
    if not (package / "_index").is_dir():
        pytest.skip("the weekly generation has not written src/bhom_schema/_index yet")

    problems = index_problems(package)
    assert not problems, "\n".join(problems[:30])

def test_a_model_is_still_a_pydantic_model():
    """Checks that the range validator leaves models as they were for Pydantic: JSON round trip and the JSON Schema."""
    counter = Counter(Count=3, Sizes=[1, 2])
    assert Counter.model_validate_json(counter.model_dump_json()) == counter
    assert issubclass(Counter, BaseModel) and "Count" in Counter.model_json_schema()["properties"]
