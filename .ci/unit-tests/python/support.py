"""Helpers shared by the pytest suites that import generated packages."""

from __future__ import annotations

import importlib
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest

REPO = Path(__file__).resolve().parents[3]
OUTPUT = REPO / ".ci" / "unit-tests" / "_output"


def require_output(name: str) -> Path:
    """Returns the folder of the generated `bhom_schema` package that the NUnit run wrote for a named set ('fixtures' or 'spike'), or fails the test in CI and skips it locally when it is missing.

    The pytest suites for the generated package and the alignment checks call it first, since they all depend on the generator's output.
    """
    package = OUTPUT / name / "bhom_schema"
    if (package / "__init__.py").exists():
        return package
    message = f"{package} not found: run `dotnet test` on the solution first (needs the BHoM assemblies for 'spike')"
    if os.environ.get("CI", "").lower() == "true":
        pytest.fail(message)
    pytest.skip(message)


def attach(package: Path) -> None:
    """Makes `BH...` and `bhom_schema...` imports resolve to a generated package and the `BH` folder beside it, instead of the committed ones in `src`.

    The generated `BH` becomes the only one, so a class the generator did not write cannot be found in `src` instead. The conftest fixtures of
    `test_fixtures` and `test_spike` call it so the tests import what the generator just wrote, not the committed package.
    """
    import bhom_schema

    path = str(package)
    if path in bhom_schema.__path__:
        bhom_schema.__path__.remove(path)

    # First, so the generated type index and support package are read, not those of src
    bhom_schema.__path__.insert(0, path)

    root = str(package.parent)
    if root in sys.path:
        sys.path.remove(root)

    sys.path.insert(0, root)
    for name in [name for name in sys.modules if name == "BH" or name.startswith("BH.")]:
        del sys.modules[name]

    import BH

    # A namespace package merges every BH on sys.path; a plain list keeps the generated one alone
    BH.__path__ = [str(package.parent / "BH")]
    importlib.invalidate_caches()

def module_names(package: Path) -> list[str]:
    """Lists the dotted module names of every generated class file: the files of the `BH` folder beside a `bhom_schema` package, such as
    `BH.oM.Structure.Elements.Bar`.

    The fixture and spike suites use it to import every generated module and rebuild its model.
    """
    root = package.parent
    return [".".join(file.relative_to(root).with_suffix("").parts) for file in sorted((root / "BH").rglob("*.py"))]

def run_pyright(root: Path, include: str = "BH\", \"bhom_schema") -> subprocess.CompletedProcess[str]:
    """Writes a strict `pyrightconfig.json` in the folder that holds a generated `BH` and `bhom_schema` and runs pyright over them, returning the
    completed process.

    The fixture and spike suites use it to check that the generator's output type-checks cleanly.
    """
    config = root / "pyrightconfig.json"
    config.write_text('{ "include": ["%s"], "typeCheckingMode": "strict", "pythonVersion": "3.12", "extraPaths": ["."] }' % include, encoding="utf-8")
    return subprocess.run(
        [sys.executable, "-m", "pyright", "--pythonpath", sys.executable],
        cwd=root, capture_output=True, text=True, timeout=600,
    )

def type_info_problems(package: Path, manifest: Any) -> list[str]:
    """Imports every generated class of a package and lists where `type_info` disagrees with a manifest: C# name, namespace, assembly, repository, kind or a field's C# type.

    The manifest is the C# one the generator wrote, or the one py2cs reads from the Python, so the runtime is checked against both. Interface members are not fields, so they are skipped.
    """
    from pydantic import BaseModel
    from bhom_schema._support.type_info import type_info
    problems: list[str] = []
    for name in module_names(package):
        cls = getattr(importlib.import_module(name), name.rsplit(".", 1)[-1], None)
        if not isinstance(cls, type):
            continue

        info = type_info(cls)
        expected = manifest.get(info.clr_name)
        if expected is None:
            problems.append(f"{name}: {info.clr_name} is not in the manifest")
            continue

        for label, actual, wanted in (("namespace", info.namespace, expected.namespace), ("assembly", info.assembly, expected.assembly), ("repo", info.repo, expected.repo), ("kind", info.kind, expected.kind)):
            if actual != wanted:
                problems.append(f"{info.clr_name}: {label} is {actual}, the manifest says {wanted}")

        if not issubclass(cls, BaseModel):
            continue

        fields = cls.model_fields
        for prop in expected.properties:
            field_name = prop.py_name or prop.name
            if field_name not in fields:
                problems.append(f"{info.clr_name}: no field {field_name}")
            elif info.field_type(field_name) != prop.clr_type:
                problems.append(f"{info.clr_name}.{field_name}: {info.field_type(field_name)}, the manifest says {prop.clr_type}")

    return problems

def index_problems(package: Path) -> list[str]:
    """Lists where the generated classes beside a package and its type index disagree: a class the index does not list, an index entry no class has
    or that does not load from the same root, a module with an `__init__.py`, a `__bhom__` marker or a `ClrType` left, and a field the index gives a C#
    type that the class does not have.

    The index replaces the markers and the registries, so every class must be found from its C# name alone.
    """
    from pydantic import BaseModel
    from bhom_schema._support.type_info import class_named, clr_name, index
    found = index()
    root = package.parent.resolve()
    problems = [f"{path.relative_to(root)} makes BH a regular package" for path in sorted((root / "BH").rglob("__init__.py"))]
    seen: set[str] = set()
    for name in module_names(package):
        text = (root / Path(*name.split("."))).with_suffix(".py").read_text(encoding="utf-8")
        if "__bhom__" in text or "ClrType" in text:
            problems.append(f"{name} still has a marker")

        cls = getattr(importlib.import_module(name), name.rsplit(".", 1)[-1], None)
        if not isinstance(cls, type):
            problems.append(f"{name} has no class of its name")
            continue

        clr = clr_name(cls)
        seen.add(clr)
        if clr not in found.kind_by_type:
            problems.append(f"{clr} is not in the index")
            continue

        fields: dict[str, str] = found.details_by_type.get(clr, {}).get("fields", {})
        own: dict[str, Any] = vars(cls).get("__annotations__", {})
        if issubclass(cls, BaseModel):
            problems.extend(f"{clr}: the index gives a C# type to {field}, which the class does not declare" for field in fields if field not in own)

    for clr in sorted(found.kind_by_type):
        cls = class_named(clr)
        if cls is None:
            problems.append(f"{clr} is in the index but no class has it")
        elif not Path(sys.modules[cls.__module__].__file__ or "").resolve().is_relative_to(root):
            problems.append(f"{clr} loads from {sys.modules[cls.__module__].__file__}, not from {root}")

    problems.extend(f"{clr} is in the index but was not listed" for clr in sorted(set(found.kind_by_type) - seen))
    return problems
