"""Builds tiny generated-style Python packages and C# trees on disk for the py2cs tests."""

from __future__ import annotations

import ast
import json
import os
import re
import textwrap
from collections.abc import Iterable
from pathlib import Path
from typing import Any

import pytest
from py2cs.github import MockGitHub, MockRepository
from py2cs.layout import index_values

GOLDEN = Path(__file__).resolve().parents[2] / "golden" / "py2cs"


def require_patcher() -> None:
    """Skips the calling test when the built C# patcher is missing, or fails it when the CI environment variable is true.

    Every test that plans changes to an existing C# file calls it first, because those plans run the Roslyn patcher.
    """
    from py2cs.patch import BUILD_HINT, default_patcher

    if default_patcher().exists():
        return
    message = f"the C# patcher is not built; {BUILD_HINT}"
    if os.environ.get("CI", "").lower() == "true":
        pytest.fail(message)
    pytest.skip(message)


def write(root: Path, relative: str, source: str) -> Path:
    """Writes dedented source text to a file under root (creating folders) and returns its path.

    Used by the py2cs tests that need one hand-made source file on disk.
    """
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(textwrap.dedent(source).lstrip("\n"), encoding="utf-8", newline="\n")
    return path


def assert_golden(name: str, actual: str) -> None:
    """Asserts that the text equals the committed golden file under golden/py2cs, ignoring line endings, or rewrites that file when UPDATE_GOLDEN=1.

    Protects the whole-file C# that csharp.emit_new drafts for new types from unintended changes.
    """
    path = GOLDEN / name
    actual = actual.replace("\r\n", "\n")
    if os.environ.get("UPDATE_GOLDEN") == "1":
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(actual, encoding="utf-8", newline="\n")
        return
    assert path.exists(), f"missing golden file {path} (run with UPDATE_GOLDEN=1)"
    assert actual == path.read_text(encoding="utf-8").replace("\r\n", "\n"), f"{name} differs"


class Module(str):
    """The source text of one generated-style class, which also carries what the type index says about it: C# name, assembly, repository, kind and details."""

    clr: str
    assembly: str
    repo: str | None
    kind: str
    details: dict[str, Any]

    def __new__(cls, text: str, clr: str, assembly: str, repo: str | None, kind: str, details: dict[str, Any]) -> Module:
        """Builds the module from its text and its type index entry."""
        instance = super().__new__(cls, text)
        instance.clr = clr
        instance.assembly = assembly
        instance.repo = repo
        instance.kind = kind
        instance.details = details
        return instance

def class_path(clr: str) -> str:
    """Returns the path, relative to the folder that holds BH, of the file of a C# type: its name as folders, with `` ` `` written as `_`."""
    return clr.replace("`", "_").replace(".", "/") + ".py"

def module(
    cls: str,
    clr: str,
    namespace: str,
    assembly: str,
    repo: str | None = "BHoM/Demo_Toolkit",
    kind: str = "class",
    bases: str = "SchemaModel",
    body: Iterable[str] = (),
    imports: Iterable[str] = (),
    details: Iterable[str] = (),
    fields: dict[str, str] | None = None,
    type_params: str = "",
    doc: str | None = None,
) -> Module:
    """Builds one generated-style Python class (a class, enum or interface) as the C# generator writes it, with no marker, and what the type index says about it.

    `imports` may name the old `bhom_schema.<Name>_oM.<Class>` modules; they are pointed at `BH.oM.<Name>.<Class>`. Each `details` entry (`'renamed_members': {...}`)
    and `fields` (the C# type of a field that is not the default for its Python type) go to the index. The base of every hand-built package in the py2cs tests.
    """
    body_lines = list(body)
    lines = ["from __future__ import annotations", ""]
    lines += ["from typing import Annotated, Any", "from pydantic import Field", "from bhom_schema._support import DisplayText, Quantity, SchemaModel"]
    lines += [re.sub(r"bhom_schema\.(\w+)_oM\.", r"BH.oM.\1.", line) for line in imports] + ["", "", f"class {cls}{type_params}({bases}):"]
    if doc:
        lines.append(f'    """{doc}"""')
    lines += [f"    {line}" for line in body_lines] or ([] if doc else ["    pass"])
    index_details: dict[str, Any] = ast.literal_eval("{" + ", ".join(details) + "}")
    if fields:
        index_details["fields"] = fields
    return Module("\n".join(lines) + "\n", clr, assembly, repo, kind, index_details)

def package_root(package_folder: Path) -> Path:
    """Returns the folder that holds BH and bhom_schema, from the `bhom_schema` folder `package` returns (or that folder itself)."""
    return package_folder.parent if package_folder.name == "bhom_schema" else package_folder

def write_class(package_folder: Path, source: Module) -> Path:
    """Writes a class under BH, at the path of its C# name, and adds it to the type index of its assembly. Returns the file."""
    root = package_root(package_folder)
    path = root / class_path(source.clr)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(source, encoding="utf-8", newline="\n")
    index = root / "bhom_schema" / "_index" / f"{source.assembly}.py"
    index.parent.mkdir(parents=True, exist_ok=True)
    values = index_values(index.read_text(encoding="utf-8")) if index.exists() else {}
    types = dict(values.get("TYPES", {}))
    types[source.clr] = (source.kind, ())
    details = dict(values.get("DETAILS", {}))
    if source.details:
        details[source.clr] = source.details
    repo = source.repo or values.get("REPO")
    text = (f"REPO = {repo!r}\n\n" if repo else "") + f"TYPES = {types!r}\n\nDETAILS = {details!r}\n"
    index.write_text(text, encoding="utf-8", newline="\n")
    return path

def remove_class(package_folder: Path, clr: str) -> None:
    """Deletes the file of a C# type under BH and its lines in the type index."""
    root = package_root(package_folder)
    (root / class_path(clr)).unlink()
    for index in (root / "bhom_schema" / "_index").glob("*.py"):
        values = index_values(index.read_text(encoding="utf-8"))
        types = dict(values.get("TYPES", {}))
        if clr not in types:
            continue

        del types[clr]
        details = {key: value for key, value in values.get("DETAILS", {}).items() if key != clr}
        text = (f"REPO = {values['REPO']!r}\n\n" if values.get("REPO") else "") + f"TYPES = {types!r}\n\nDETAILS = {details!r}\n"
        index.write_text(text, encoding="utf-8", newline="\n")

def package(root: Path, files: dict[str, str]) -> Path:
    """Writes the given classes under <root>/BH, with the type index under <root>/bhom_schema/_index, and returns the `bhom_schema` folder, which py2cs reads
    as the Python package (base or head of a change).

    A `module(...)` goes to the path of its C# name, whatever its key. A plain text is a hand-written class, kept at its key with the old assembly folder
    `<Name>_oM` read as `BH/oM/<Name>`. Used by nearly every py2cs test to set up input.
    """
    pkg = root / "bhom_schema"
    (pkg / "_index").mkdir(parents=True, exist_ok=True)
    for relative, source in files.items():
        if isinstance(source, Module):
            write_class(pkg, source)
            continue

        path = root / re.sub(r"^(\w+)_oM/", r"BH/oM/\1/", relative)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(source, encoding="utf-8", newline="\n")
    return pkg

def demo_package(root: Path, extra_fields: Iterable[str] = ()) -> Path:
    """Builds the standard demo package in Demo_oM: an interface IdentityBase, a class ProjectInfo that derives from it (plus any extra fields) and an enum Mode.

    The default input of the diff, plan, align, PR and status tests.
    """
    return package(root, {
        "Demo_oM/IdentityBase.py": module("IdentityBase", "BH.oM.Demo.IdentityBase", "BH.oM.Demo", "Demo_oM", kind="interface", bases="ABC",
                                          imports=["from abc import ABC"]),
        "Demo_oM/ProjectInfo.py": module(
            "ProjectInfo", "BH.oM.Demo.ProjectInfo", "BH.oM.Demo", "Demo_oM", bases="SchemaModel, IdentityBase",
            imports=["from BH.oM.Demo.IdentityBase import IdentityBase"],
            body=["Reference: str = ''", "Name: str = ''", *extra_fields]),
        "Demo_oM/Mode.py": module(
            "Mode", "BH.oM.Demo.Mode", "BH.oM.Demo", "Demo_oM", kind="enum", bases="Enum", imports=["from enum import Enum"],
            details=["'renamed_members': {'None_': 'None'}"], body=["None_ = 0", "# Faster.", "Fast = 1"]),
    })


def cs(namespace: str, declaration: str) -> str:
    """Returns the text of a minimal C# file that declares one type in the given namespace.

    csharp_tree uses it to fake the existing .cs files of a C# repository.
    """
    return f"using System;\n\nnamespace {namespace}\n{{\n    {declaration}\n    {{\n    }}\n}}\n"


def csharp_tree(root: Path) -> Path:
    """Writes a fake C# repository (Demo_Toolkit) whose folders do not follow the namespaces, with same-named types, several types in one file and an obj folder to ignore, and returns its path.

    The locate, place, plan, PR and breaking-change tests run against it.
    """
    repo = root / "Demo_Toolkit"
    files = {
        "Demo_oM/AdministrativeInformation/ProjectInfo.cs": cs("BH.oM.Demo", "public class ProjectInfo : IdentityBase"),
        "Demo_oM/AdministrativeInformation/IdentityBase.cs": cs("BH.oM.Demo", "public interface IdentityBase : IObject"),
        "Demo_oM/Enums/Colour.cs": cs("BH.oM.Demo", "public enum Colour"),
        "Demo_oM/Enums/Shade.cs": cs("BH.oM.Demo", "public enum Shade"),
        "Demo_oM/Enums/Elements/Wall.cs": cs("BH.oM.Demo.Elements", "public class Wall : IObject"),
        "Demo_oM/Misc/Several.cs": cs("BH.oM.Demo", "public class Alpha : IObject") + cs("BH.oM.Demo", "public class Beta : IObject"),
        "Demo_oM/Curves/Line.cs": cs("BH.oM.Demo", "public class Line : IObject"),
        "Demo_oM/Other/Line.cs": cs("BH.oM.Other", "public class Line : IObject"),
        "Demo_oM/Elements/Door.cs": cs("BH.oM.Demo.Elements", "public class Door : IObject"),
        "Demo_oM/obj/Debug/Ghost.cs": cs("BH.oM.Demo", "public class Ghost : IObject"),
        "Other_oM/Thing.cs": cs("BH.oM.Other", "public class Thing : IObject"),
    }
    for relative, text in files.items():
        path = repo / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    return repo


class Recorder:
    """A RestClient transport for tests: answers from a table of canned replies and records every request it receives."""

    def __init__(self, answers: dict[tuple[str, str], tuple[int, Any]]):
        """Stores the canned answers keyed by (method, path) and starts an empty request log."""
        self.answers = answers
        self.requests: list[tuple[str, str, dict[str, str], Any]] = []

    def __call__(self, method: str, url: str, headers: dict[str, str], body: bytes | None) -> tuple[int, bytes]:
        """Acts as the RestClient transport: records the request (method, path, headers, parsed body) and returns the canned status and JSON, or 404 Not Found."""
        path = url.removeprefix("https://api.github.com")
        self.requests.append((method, path, headers, json.loads(body) if body else None))
        status, data = self.answers.get((method, path), (404, {"message": "Not Found"}))
        return status, json.dumps(data).encode()


def mock_github(*repos: str) -> MockGitHub:
    """Builds a MockGitHub that holds the Python repository BHoM/BHoM_PythonSchema and an empty repository for each name given.

    The linked-PR and status tests use it as the whole of GitHub, so nothing touches the network.
    """
    return MockGitHub({"BHoM/BHoM_PythonSchema": MockRepository(), **{repo: MockRepository() for repo in repos}})
