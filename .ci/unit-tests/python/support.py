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
    """Makes `bhom_schema.<Assembly>...` imports resolve to a generated package folder, ahead of the committed classes in `src`.

    The conftest fixtures of `test_fixtures` and `test_spike` call it so the tests import what the generator just wrote, not the committed package.
    """
    import bhom_schema

    path = str(package)
    if path in bhom_schema.__path__:
        bhom_schema.__path__.remove(path)

    # First, so a test package is not shadowed by a same-named folder of the committed package (for example BHoM)
    bhom_schema.__path__.insert(0, path)
    importlib.invalidate_caches()


def module_names(package: Path) -> list[str]:
    """Lists the dotted module names of every generated class file in a package, skipping `__init__`, `_version` and `_registry` files and the hand-written `_support` and `tables` folders.

    The fixture and spike suites use it to import every generated module and rebuild its model.
    """
    names: list[str] = []
    for file in sorted(package.rglob("*.py")):
        relative = file.relative_to(package.parent).with_suffix("")
        if relative.parts[-1] in ("__init__", "_version", "_registry") or relative.parts[1] in ("_support", "tables", "mapping"):
            continue
        names.append(".".join(relative.parts))
    return names


def run_pyright(root: Path, include: str = "bhom_schema") -> subprocess.CompletedProcess[str]:
    """Writes a strict `pyrightconfig.json` in a generated package's root and runs pyright over it, returning the completed process.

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
