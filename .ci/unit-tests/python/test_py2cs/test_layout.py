"""Checks how py2cs reads the namespace layout (`BH/oM/...` with the type index) and picks the C# type of a field by best match, in both layouts."""

from __future__ import annotations

import json
import textwrap
from pathlib import Path

import py2cs.labels as labels_module
import pytest
from helpers import module, package
from py2cs.__main__ import main
from py2cs.labels import index_assemblies, label_assembly, missing_labels, parse_labels
from py2cs.layout import layout_of
from py2cs.reader import ReadError, read_package

INDEX = """
from typing import Any

REPO = 'BHoM/Demo_Toolkit'

TYPES: dict[str, tuple[str, tuple[str, ...]]] = {
    'BH.oM.Demo.Elements.Thing': ('class', ('BH.oM.Demo.IThing',)),
    'BH.oM.Demo.IThing': ('interface', ()),
}

DETAILS: dict[str, dict[str, Any]] = {
    'BH.oM.Demo.Elements.Thing': {'fields': {'Count': 'long', 'Points': 'System.Collections.Generic.IReadOnlyList<int>'}},
    'BH.oM.Demo.IThing': {'properties': {'Name': {'type': 'string'}}},
}
"""

THING = """
from __future__ import annotations

from BH.oM.Demo.IThing import IThing
from bhom_schema._support import SchemaModel


class Thing(SchemaModel, IThing):
    \"\"\"A thing.\"\"\"
    Count: int = 0
    Points: list[int] = []
    Label: str = ''
"""

ITHING = """
from __future__ import annotations

from abc import ABC


class IThing(ABC):
    pass
"""

def write(root: Path, relative: str, text: str) -> None:
    """Writes a dedented file under a root."""
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(textwrap.dedent(text).lstrip("\n"), encoding="utf-8", newline="\n")

def namespaced(root: Path, thing: str = THING, extra: dict[str, str] | None = None) -> Path:
    """Builds a small package in the namespace layout, with its type index, and returns the folder that holds BH and bhom_schema."""
    write(root, "bhom_schema/_index/Demo_oM.py", INDEX)
    write(root, "BH/oM/Demo/IThing.py", ITHING)
    write(root, "BH/oM/Demo/Elements/Thing.py", thing)
    for relative, text in (extra or {}).items():
        write(root, relative, text)

    return root

def test_the_layout_is_found_from_any_root_a_workflow_passes(tmp_path: Path):
    """Checks that `src`, `src/bhom_schema` and `src/BH` all name the namespace layout when there is a BH folder, and the bhom_schema folder otherwise."""
    old = package(tmp_path / "old", {"Demo_oM/Thing.py": module("Thing", "BH.oM.Demo.Thing", "BH.oM.Demo", "Demo_oM")})
    assert layout_of(old) == layout_of(old.parent) and not layout_of(old).namespaced and layout_of(old).root == old

    new = namespaced(tmp_path / "new")
    for root in (new, new / "bhom_schema", new / "BH"):
        assert layout_of(root).namespaced and layout_of(root).root == new

def test_a_class_in_the_namespace_layout_is_named_by_its_path_and_described_by_the_index(tmp_path: Path):
    """Checks the C# name and namespace from the module path, the assembly, repository and kind from the index, interface members from DETAILS, and
    the recorded C# type of a field from DETAILS, with the default for the others."""
    manifest = read_package(namespaced(tmp_path))

    thing = manifest["BH.oM.Demo.Elements.Thing"]
    assert (thing.namespace, thing.assembly, thing.repo, thing.kind) == ("BH.oM.Demo.Elements", "Demo_oM", "BHoM/Demo_Toolkit", "class")
    assert thing.relative_path == "BH/oM/Demo/Elements/Thing.py"
    assert thing.bases == ["BH.oM.Demo.IThing"]
    assert {p.name: p.clr_type for p in thing.properties} == {"Count": "long", "Points": "System.Collections.Generic.IReadOnlyList<int>", "Label": "string"}
    assert [(p.name, p.clr_type) for p in manifest["BH.oM.Demo.IThing"].properties] == [("Name", "string")]
    assert not thing.notes

def test_a_changed_python_type_keeps_what_it_can_of_the_csharp_type(tmp_path: Path):
    """Checks the best match: a field that turns optional keeps its C# size, a list whose items change keeps its C# collection, and a field that turns
    into another kind of thing takes the default for its new Python type."""
    changed = THING.replace("Count: int = 0", "Count: int | None = None").replace("Points: list[int] = []", "Points: list[float] = []")
    thing = read_package(namespaced(tmp_path, changed))["BH.oM.Demo.Elements.Thing"]
    assert {p.name: p.clr_type for p in thing.properties}["Count"] == "long?"
    assert {p.name: p.clr_type for p in thing.properties}["Points"] == "System.Collections.Generic.IReadOnlyList<double>"

    other = read_package(namespaced(tmp_path / "other", THING.replace("Points: list[int] = []", "Points: set[int] = set()")))
    assert {p.name: p.clr_type for p in other["BH.oM.Demo.Elements.Thing"].properties}["Points"] == "System.Collections.Generic.HashSet<int>"

def test_a_changed_python_type_is_matched_against_its_clr_type_marker_too(tmp_path: Path):
    """Checks that today's layout picks the C# type the same way, from a `ClrType` marker that no longer fits the Python type."""
    pkg = package(tmp_path, {"Demo_oM/Thing.py": module("Thing", "BH.oM.Demo.Thing", "BH.oM.Demo", "Demo_oM", body=[
        "Count: Annotated[float, ClrType('long')] = 0",
        "Points: Annotated[list[float], ClrType('System.Collections.Generic.IReadOnlyList<int>')] = Field(default_factory=list)",
    ])})
    thing = read_package(pkg)["BH.oM.Demo.Thing"]
    assert [p.clr_type for p in thing.properties] == ["double", "System.Collections.Generic.IReadOnlyList<double>"]

@pytest.mark.parametrize(("relative", "expected"), [
    ("BH/oM/Demo/Elements/Truss.py", "Demo_oM"),
    ("BH/oM/Demo/Elements/Trusses/Truss.py", "Demo_oM"),
])
def test_a_class_not_in_the_index_takes_the_assembly_that_owns_its_namespace(tmp_path: Path, relative: str, expected: str):
    """Checks that a hand-written class goes to the assembly of its namespace, or of the longest namespace above it, with a note saying so."""
    truss = "from __future__ import annotations\n\nfrom bhom_schema._support import SchemaModel\n\n\nclass Truss(SchemaModel):\n    Span: float = 0.0\n"
    manifest = read_package(namespaced(tmp_path, extra={relative: truss}))

    info = next(i for i in manifest.values() if i.python_name == "Truss")
    assert (info.assembly, info.repo, info.kind) == (expected, "BHoM/Demo_Toolkit", "class")
    assert info.clr_name == ".".join(Path(relative).with_suffix("").parts)
    assert "owner of" in info.notes[0]

def test_a_class_in_a_new_namespace_needs_the_assembly_label(tmp_path: Path):
    """Checks that a class in a namespace no assembly owns is an error naming the `assembly:` label, that the label's assembly is then used, and that an
    assembly the index does not know is refused."""
    truss = "from __future__ import annotations\n\nfrom bhom_schema._support import SchemaModel\n\n\nclass Truss(SchemaModel):\n    Span: float = 0.0\n"
    root = namespaced(tmp_path, extra={"BH/oM/Bridges/Truss.py": truss})

    errors: list[ReadError] = []
    read_package(root, errors)
    assert len(errors) == 1 and "assembly:<Assembly>" in errors[0].message

    assert read_package(root, default_assembly="Demo_oM")["BH.oM.Bridges.Truss"].assembly == "Demo_oM"

    errors = []
    read_package(root, errors, default_assembly="Nowhere_oM")
    assert "Nowhere_oM is not in the type index" in errors[0].message

def test_a_class_file_must_be_named_like_its_class(tmp_path: Path):
    """Checks that a file named otherwise is an error, since the module path is the C# name."""
    root = namespaced(tmp_path, extra={"BH/oM/Demo/Other.py": "from bhom_schema._support import SchemaModel\n\nclass Truss(SchemaModel):\n    Span: float = 0.0\n"})
    errors: list[ReadError] = []
    read_package(root, errors)
    assert any("must be named Truss.py" in e.message for e in errors)

TRUSS = "from __future__ import annotations\n\nfrom bhom_schema._support import SchemaModel\n\n\nclass Truss(SchemaModel):\n    \"\"\"A truss.\"\"\"\n    Span: float = Field(0.0, description='The span.')\n"

def test_the_assembly_label_is_read_from_the_pull_request_labels():
    """Checks that the labels are split, that one `assembly:` label names the assembly, and that two of them are refused."""
    assert parse_labels(" documentation, assembly:Demo_oM ,") == ["documentation", "assembly:Demo_oM"]
    assert label_assembly(["documentation"]) is None
    assert label_assembly(["assembly:Demo_oM", "documentation"]) == "Demo_oM"
    with pytest.raises(ValueError, match="2 assembly labels"):
        label_assembly(["assembly:Demo_oM", "assembly:Other_oM"])

def test_py2cs_check_places_a_new_namespace_by_the_assembly_label(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    """Checks `py2cs check` on a class in a namespace no assembly owns: an error naming the label without it, a pass with it, and an error when the
    label's assembly is in a repository where no C# pull request may be raised.

    Protects the PR checks, which pass the labels of the pull request and the list of repositories of the base.
    """
    root = namespaced(tmp_path, extra={"BH/oM/Bridges/Truss.py": TRUSS.replace("from bhom_schema", "from pydantic import Field\nfrom bhom_schema")})
    allowed = tmp_path / "allowed.txt"
    allowed.write_text("BHoM/Demo_Toolkit\n", encoding="utf-8")
    arguments = ["check", "--root", str(root / "bhom_schema"), "--allowed-repos", str(allowed)]

    assert main(arguments) == 1
    assert "assembly:<Assembly>" in capsys.readouterr().out

    assert main([*arguments, "--labels", "documentation,assembly:Demo_oM"]) == 0
    assert "0 errors" in capsys.readouterr().out

    allowed.write_text("BHoM/Other_Toolkit\n", encoding="utf-8")
    assert main([*arguments, "--labels", "assembly:Demo_oM"]) == 1
    assert "not listed in Linked-PR-repositories.txt" in capsys.readouterr().out

    assert main([*arguments, "--labels", "assembly:Demo_oM,assembly:Other_oM"]) == 2

def test_py2cs_repos_and_plan_place_a_new_namespace_by_the_assembly_label(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    """Checks that the linked-PR commands read the same label: with it the new class names its repository, without it the class is a problem."""
    base = namespaced(tmp_path / "base")
    head = namespaced(tmp_path / "head", extra={"BH/oM/Bridges/Truss.py": TRUSS.replace("from bhom_schema", "from pydantic import Field\nfrom bhom_schema")})
    roots = ["--base-root", str(base / "bhom_schema"), "--head-root", str(head / "bhom_schema")]

    assert main(["repos", *roots, "--labels", "assembly:Demo_oM"]) == 0
    assert json.loads(capsys.readouterr().out) == ["BHoM/Demo_Toolkit"]
    assert main(["repos", *roots]) == 1
    assert "assembly:<Assembly>" in capsys.readouterr().err

    # No C# checkout is given, so the plan stops where it would draft the class: in the repository of the label's assembly
    main(["plan", *roots, "--labels", "assembly:Demo_oM", "--out", str(tmp_path / "plan")])
    assert "BH.oM.Bridges.Truss: no checkout of BHoM/Demo_Toolkit is available" in capsys.readouterr().out

def test_the_missing_assembly_labels_are_listed_and_made(tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch):
    """Checks `py2cs assembly-labels`: one label per assembly of the type index, the ones the repository lacks listed, and made with gh on --create."""
    root = namespaced(tmp_path)
    write(root, "bhom_schema/_index/Other_oM.py", "REPO = 'BHoM/Other_Toolkit'\n\nTYPES = {}\n\nDETAILS = {}\n")
    existing = tmp_path / "labels.json"
    existing.write_text(json.dumps([{"name": "bug"}, {"name": "assembly:Demo_oM"}]), encoding="utf-8")
    assert missing_labels(index_assemblies(root), ["assembly:Demo_oM"]) == ["assembly:Other_oM"]

    assert main(["assembly-labels", "--root", str(root / "bhom_schema"), "--existing", str(existing)]) == 0
    assert "missing: assembly:Other_oM" in capsys.readouterr().out

    calls: list[list[str]] = []
    monkeypatch.setattr(labels_module.subprocess, "run", lambda command, **_: calls.append(list(command)))
    assert main(["assembly-labels", "--root", str(root / "bhom_schema"), "--existing", str(existing), "--create"]) == 0
    assert [c[:4] for c in calls] == [["gh", "label", "create", "assembly:Other_oM"]]

    assert main(["assembly-labels", "--root", str(tmp_path / "none" / "bhom_schema"), "--existing", str(existing)]) == 0
    assert "no type index yet" in capsys.readouterr().out
