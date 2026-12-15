"""Python written by people, not by the generator: common idioms, classes that are not in the type index yet, and clear errors."""

from __future__ import annotations

from pathlib import Path

import pytest

from helpers import demo_package, module, package, package_root, write, write_class
from py2cs.__main__ import main
from py2cs.check import check_package
from py2cs.csharp import emit_new
from py2cs.diff import diff_manifests
from py2cs.reader import ReadError, ReadErrors, read_package

def demo_with_folders(tmp_path: Path) -> Path:
    """Builds the demo package plus a generated Wall class in a BH/oM/Demo/Elements sub folder.

    test_namespace_of_a_new_folder_follows_the_generator_rule uses it so the reader can work out the namespace of a class in a new sub folder.
    """
    pkg = demo_package(tmp_path)
    write_class(pkg, module("Wall", "BH.oM.Demo.Elements.Wall", "BH.oM.Demo.Elements", "Demo_oM"))
    return pkg

# ---------------------------------------------------------------- idioms

def test_common_typing_idioms_are_understood(tmp_path: Path):
    """Checks that the reader understands the usual ways a person writes a field (Optional, Union, List, Dict, typing., Field with positional or keyword default, required Field, quoted forward reference, ClassVar skipped) and gives the right C# type, default and description.

    Protects the reader stage of py2cs, which must accept hand-written Python and not only generator output.
    """
    pkg = demo_package(tmp_path)
    write(package_root(pkg), "BH/oM/Demo/Idioms.py", """
        import typing
        from typing import Dict, List, Optional, Union
        import pydantic
        from pydantic import Field
        from bhom_schema._support import SchemaModel
        from BH.oM.Demo.Mode import Mode

        class Idioms(SchemaModel):
            \"\"\"Every common way of writing a field.\"\"\"
            Stage: Optional[int] = None
            Other: Union[None, str] = None
            Names: List[str] = Field(default_factory=list)
            Lookup: Dict[str, float] = Field(default_factory=dict)
            Qualified: typing.List[int] = Field(default_factory=list)
            Positional: int = Field(0, description="RIBA stage")
            Keyword: int = pydantic.Field(default=2)
            Required: str = Field(..., description="Must be given")
            Forward: "Mode | None" = None
            Constant: typing.ClassVar[int] = 3
    """)
    info = read_package(pkg)["BH.oM.Demo.Idioms"]
    props = {p.name: p for p in info.properties}
    assert {n: p.clr_type for n, p in props.items()} == {
        "Stage": "int?", "Other": "string", "Names": "System.Collections.Generic.List<string>",
        "Lookup": "System.Collections.Generic.Dictionary<string, double>", "Qualified": "System.Collections.Generic.List<int>",
        "Positional": "int", "Keyword": "int", "Required": "string", "Forward": "BH.oM.Demo.Mode?"}
    assert (props["Positional"].has_default, props["Positional"].default, props["Positional"].description) == (True, "0", "RIBA stage")
    assert (props["Keyword"].has_default, props["Keyword"].default) == (True, "2")
    assert (props["Required"].has_default, props["Required"].description) == (False, "Must be given")
    assert "Constant" not in props

def test_positional_field_default_drafts_a_settable_property(tmp_path: Path):
    """Checks that Field(0, description=...) is read as a field with a default, so the drafted C# property is settable with an initial value and the class gets no read-only constructor.

    Protects the reader and csharp.emit_new from a past bug that read such a field as required.
    """
    pkg = demo_package(tmp_path, ["Stage: int = Field(0, description='RIBA stage')"])
    manifest = read_package(pkg)
    text = emit_new(manifest["BH.oM.Demo.ProjectInfo"], manifest)
    assert "public virtual int Stage { get; set; } = 0;" in text
    assert "public ProjectInfo(" not in text

# ---------------------------------------------------------------- classes not in the type index yet

def test_a_new_class_that_is_not_in_the_index_is_read_not_skipped(tmp_path: Path):
    """Checks that a hand-written class that is not in the type index is read with namespace, assembly, repository, kind and bases worked out from its folder and the owner of its namespace, and that diff reports it as added.

    Protects the diff stage from a past bug where such a class was skipped and the PR looked unchanged.
    """
    base = read_package(demo_package(tmp_path / "base"))
    head_root = demo_package(tmp_path / "head")
    write(package_root(head_root), "BH/oM/Demo/ProjectStage.py", """
        from bhom_schema._support import SchemaModel
        from BH.oM.Demo.IdentityBase import IdentityBase

        class ProjectStage(SchemaModel, IdentityBase):
            \"\"\"A RIBA stage.\"\"\"
            Stage: int = 0
    """)
    head = read_package(head_root)
    info = head["BH.oM.Demo.ProjectStage"]
    assert (info.namespace, info.assembly, info.repo, info.kind) == ("BH.oM.Demo", "Demo_oM", "BHoM/Demo_Toolkit", "class")
    assert info.bases == ["BH.oM.Demo.IdentityBase"]
    assert info.notes and "worked out" in info.notes[0]
    assert [(c.clr_name, c.kind) for c in diff_manifests(base, head).changes] == [("BH.oM.Demo.ProjectStage", "added")]

def test_namespace_of_a_new_folder_follows_the_generator_rule(tmp_path: Path):
    """Checks that a class in a new sub folder gets the namespace the generator would use (the parent namespace plus the folder name).

    Protects the namespace of the new C# files that py2cs drafts from hand-written Python.
    """
    pkg = demo_with_folders(tmp_path)
    write(package_root(pkg), "BH/oM/Demo/Elements/Openings/Door.py", """
        from bhom_schema._support import SchemaModel

        class Door(SchemaModel):
            Width: float = 0.9
    """)
    info = read_package(pkg)["BH.oM.Demo.Elements.Openings.Door"]
    assert info.namespace == "BH.oM.Demo.Elements.Openings"

def test_kind_generic_and_enum_details_are_worked_out(tmp_path: Path):
    """Checks that the reader works out an interface (I prefix), a generic class with constraints (PEP 695 type parameters) and a flags enum (IntFlag, None_ read as None) for classes that are not in the type index.

    Protects the drafting of new C# types from hand-written Python.
    """
    pkg = demo_package(tmp_path)
    write(package_root(pkg), "BH/oM/Demo/ILabelled.py", """
        from BH.oM.Demo.IdentityBase import IdentityBase

        class ILabelled(IdentityBase):
            Label: str
    """)
    write(package_root(pkg), "BH/oM/Demo/Group_1.py", """
        from pydantic import Field
        from bhom_schema._support import SchemaModel
        from BH.oM.Demo.ILabelled import ILabelled

        class Group_1[T: ILabelled](SchemaModel):
            Items: list[T] = Field(default_factory=list)
    """)
    write(package_root(pkg), "BH/oM/Demo/Access.py", """
        from enum import IntFlag

        class Access(IntFlag):
            None_ = 0
            Read = 1
            Write = 2
    """)
    manifest = read_package(pkg)
    assert manifest["BH.oM.Demo.ILabelled"].kind == "interface"
    assert [(p.name, p.clr_type) for p in manifest["BH.oM.Demo.ILabelled"].properties] == [("Label", "string")]
    group = manifest["BH.oM.Demo.Group`1"]
    assert (group.name, group.generic_params[0].constraints) == ("BH.oM.Demo.Group<T>", ["BH.oM.Demo.ILabelled"])
    access = manifest["BH.oM.Demo.Access"]
    assert access.kind == "enum" and access.flags and [m.name for m in access.members] == ["None", "Read", "Write"]

def test_a_class_in_a_namespace_no_assembly_owns_is_an_error(tmp_path: Path):
    """Checks that a class in a namespace that no assembly owns (BH.oM.Brand), with no assembly label, is a read error.

    Protects the reader from inventing a C# assembly, which only a person can create.
    """
    pkg = demo_package(tmp_path)
    write(package_root(pkg), "BH/oM/Brand/Thing.py", """
        from bhom_schema._support import SchemaModel

        class Thing(SchemaModel):
            X: int = 0
    """)
    with pytest.raises(ReadErrors, match="no assembly owns the namespace BH.oM.Brand"):
        read_package(pkg)

# ---------------------------------------------------------------- errors

def test_problems_are_collected_per_file_and_the_rest_is_read(tmp_path: Path):
    """Checks that read errors (a second class in a file, an unsupported type, an underscore field name) are collected with file and line while the rest of the package is still read.

    Lets one py2cs run report every Python problem of a PR at once.
    """
    pkg = demo_package(tmp_path)
    write(package_root(pkg), "BH/oM/Demo/Broken.py", """
        from collections.abc import Sequence
        from bhom_schema._support import SchemaModel

        class Broken(SchemaModel):
            Good: int = 0
            Bad: Sequence[int] = ()
            _hidden: int = 0

        class Helper(SchemaModel):
            X: int = 0
    """)
    errors: list[ReadError] = []
    manifest = read_package(pkg, errors)
    assert "BH.oM.Demo.ProjectInfo" in manifest
    assert [p.name for p in manifest["BH.oM.Demo.Broken"].properties] == ["Good"]
    messages = [str(e) for e in errors]
    assert messages == [
        "BH/oM/Demo/Broken.py:9: only one class per file is read; move Helper to its own file",
        "BH/oM/Demo/Broken.py:6: Bad: unsupported type 'Sequence'; use str, int, float, bool, Decimal, datetime, timedelta, UUID, Any, list[...], dict[...], "
        "set[...], tuple[...], X | None, or a bhom_schema class",
        "BH/oM/Demo/Broken.py:7: _hidden: a field name cannot start with an underscore (Pydantic treats it as private)",
    ]

def test_a_file_named_after_another_class_is_an_error(tmp_path: Path):
    """Checks that a copy of a class in a file with another name is a read error, since the C# name of a class is its module path.

    Protects the manifest, which needs a single source for each class.
    """
    pkg = demo_package(tmp_path)
    folder = package_root(pkg) / "BH" / "oM" / "Demo"
    (folder / "Copy.py").write_text((folder / "ProjectInfo.py").read_text(encoding="utf-8"), encoding="utf-8")
    errors: list[ReadError] = []
    read_package(pkg, errors)
    assert [str(e) for e in errors] == ["BH/oM/Demo/Copy.py:9: ProjectInfo is not in the type index and it could not be worked out: the file of ProjectInfo must be named ProjectInfo.py, because its module path is its C# name"]

def test_command_line_reports_problems_instead_of_a_traceback(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    """Checks that py2cs diff prints the Python read errors on stderr and exits with 1 instead of a traceback.

    Protects the diff command that the linked-PR workflow runs on the PR's Python.
    """
    demo_package(tmp_path / "base")
    head = demo_package(tmp_path / "head", ["Stage: Sequence[int] = ()"])
    status = main(["diff", "--base-root", str(tmp_path / "base" / "bhom_schema"), "--head-root", str(head), "--out", str(tmp_path / "d.json")])
    assert status == 1
    err = capsys.readouterr().err
    assert "error: BH/oM/Demo/ProjectInfo.py:" in err and "unsupported type 'Sequence'" in err and "1 problems in the Python files" in err

# ---------------------------------------------------------------- check

def test_check_lists_errors_and_missing_descriptions(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    """Checks that check_package returns warnings for classes not in the type index and missing class or property descriptions, that py2cs check exits 0 for warnings only, and exits 1 and prints the error for an unsupported union.

    Protects the check step of the PR checks, which lists problems of hand-written Python before any C# is drafted.
    """
    base = demo_package(tmp_path / "base")
    head = demo_package(tmp_path / "head", ["Stage: int = 0", "Note: str = Field(default='', description='A note.')"])
    write(package_root(head), "BH/oM/Demo/Fresh.py", """
        from bhom_schema._support import SchemaModel

        class Fresh(SchemaModel):
            X: int = 0
    """)
    result = check_package(head, base)
    assert result.errors == []
    assert result.warnings == [
        "BH/oM/Demo/Fresh.py: not in the type index yet, so it was worked out: C# name BH.oM.Demo.Fresh, assembly Demo_oM (the owner of BH.oM.Demo), kind class",
        "BH/oM/Demo/Fresh.py: Fresh has no description; add a docstring (BHoM requires one on every oM class)",
        "BH/oM/Demo/Fresh.py: Fresh.X has no description; add Field(description=...) (BHoM requires one on every oM property)",
        "BH/oM/Demo/ProjectInfo.py: ProjectInfo.Stage has no description; add Field(description=...) (BHoM requires one on every oM property)",
    ]

    assert main(["check", "--root", str(head)]) == 0
    write(package_root(head), "BH/oM/Demo/Bad.py", """
        from bhom_schema._support import SchemaModel

        class Bad(SchemaModel):
            X: int | str = 0
    """)
    capsys.readouterr()
    assert main(["check", "--root", str(head)]) == 1
    assert "error: BH/oM/Demo/Bad.py:4: X: unsupported union" in capsys.readouterr().out

def test_polymorphic_fields_and_enum_bases_of_the_generated_package_are_read(tmp_path: Path):
    """Checks that py2cs reads what the generator now writes: `Polymorphic[X]` is the plain interface X (also in a list, an optional and a generic bound), the enum bases
    BHoMEnum and BHoMFlags give an enum and a flags enum. Protects the Python to C# path from the JSON support.
    """
    pkg = demo_package(tmp_path)
    write(package_root(pkg), "BH/oM/Demo/ILabelled.py", """
        from BH.oM.Demo.IdentityBase import IdentityBase

        class ILabelled(IdentityBase):
            Label: str
    """)
    write(package_root(pkg), "BH/oM/Demo/Holder_1.py", """
        from pydantic import Field
        from bhom_schema._support import Polymorphic, SchemaModel
        from BH.oM.Demo.ILabelled import ILabelled

        class Holder_1[T: Polymorphic[ILabelled]](SchemaModel):
            \"\"\"Holds interface values.\"\"\"
            One: Polymorphic[ILabelled]
            Maybe: Polymorphic[ILabelled] | None = None
            Many: list[Polymorphic[ILabelled]] = Field(default_factory=list)
            Items: list[T] = Field(default_factory=list)
    """)
    write(package_root(pkg), "BH/oM/Demo/Level.py", """
        from bhom_schema._support import BHoMEnum

        class Level(BHoMEnum):
            Low = 1
            High = 2
    """)
    write(package_root(pkg), "BH/oM/Demo/Access.py", """
        from bhom_schema._support import BHoMFlags

        class Access(BHoMFlags):
            Read = 1
            Write = 2
    """)
    manifest = read_package(pkg)

    holder = manifest["BH.oM.Demo.Holder`1"]
    assert {p.name: p.clr_type for p in holder.properties} == {
        "One": "BH.oM.Demo.ILabelled", "Maybe": "BH.oM.Demo.ILabelled", "Many": "System.Collections.Generic.List<BH.oM.Demo.ILabelled>",
        "Items": "System.Collections.Generic.List<T>"}
    assert holder.generic_params[0].constraints == ["BH.oM.Demo.ILabelled"]

    assert manifest["BH.oM.Demo.ILabelled"].kind == "interface"
    assert manifest["BH.oM.Demo.Level"].kind == "enum" and not manifest["BH.oM.Demo.Level"].flags
    assert manifest["BH.oM.Demo.Access"].kind == "enum" and manifest["BH.oM.Demo.Access"].flags
    assert [m.name for m in manifest["BH.oM.Demo.Access"].members] == ["Read", "Write"]
