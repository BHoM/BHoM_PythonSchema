"""Checks `py2cs migrate-layout` on the generated packages and on the committed classes: the moved tree reads back as the same manifest, its type
index is the one the generator writes, and every module imports and type-checks."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from py2cs.__main__ import main
from py2cs.ci import verify_package
from py2cs.compare import compare_manifests
from py2cs.layout import read_index
from py2cs.migrate import MigrationError, ancestors_from_bases, migrate_layout
from py2cs.reader import read_package
from support import REPO, require_output, run_pyright

IMPORT_ALL = """
import importlib, pathlib, sys
root = pathlib.Path(sys.argv[1])
sys.path.insert(0, str(root))
failures = []
for path in sorted((root / 'BH').rglob('*.py')):
    name = '.'.join(path.relative_to(root).with_suffix('').parts)
    try:
        importlib.import_module(name)
    except Exception as e:
        failures.append(f'{name}: {e!r}')
print(len(failures))
print('\\n'.join(failures[:10]))
"""

def copy_package(source: Path, folder: Path) -> Path:
    """Copies a bhom_schema folder into a new folder and returns the copy."""
    package = folder / "bhom_schema"
    shutil.copytree(source, package, ignore=shutil.ignore_patterns("__pycache__", "pyrightconfig.json"))
    return package

@pytest.mark.parametrize("name", ["fixtures", "spike"])
def test_a_migrated_package_reads_back_as_the_same_manifest(tmp_path: Path, name: str):
    """Checks that the moved classes read back as the same manifest, file paths aside, so the C# they stand for is unchanged."""
    package = copy_package(require_output(name), tmp_path)
    before = read_package(package)

    migration = migrate_layout(package)

    assert len(migration.moved) == len(before) and not migration.left
    after = read_package(package)
    assert compare_manifests(before, after, allow_extra=False, ignore=frozenset({"path"})) == []
    assert all(info.relative_path.startswith("BH/") for info in after.values())

@pytest.mark.parametrize("name", ["fixtures", "spike"])
def test_the_migrated_type_index_is_the_one_the_generator_writes(tmp_path: Path, name: str):
    """Checks that the index written from the markers is, byte for byte, the index the generator wrote, and that the ancestors worked out from the bases
    are the ones the generator worked out."""
    source = require_output(name)
    package = copy_package(source, tmp_path)
    generated = read_index(source / "_index")
    assert ancestors_from_bases(read_package(package)) == generated.ancestors_by_type

    migrate_layout(package)

    for path in sorted((source / "_index").glob("*.py")):
        assert (package / "_index" / path.name).read_text(encoding="utf-8") == path.read_text(encoding="utf-8"), path.name

def test_a_migrated_class_has_no_marker_and_imports_from_bh(tmp_path: Path):
    """Checks the files of the new layout: no `__bhom__` or `ClrType`, no `__init__.py`, imports from `BH`, the assembly folders gone, and the other
    markers kept."""
    package = copy_package(require_output("fixtures"), tmp_path)
    migrate_layout(package)

    files = sorted((tmp_path / "BH").rglob("*.py"))
    texts = {path.relative_to(tmp_path).as_posix(): path.read_text(encoding="utf-8") for path in files}
    assert not [p for p, t in texts.items() if "__bhom__" in t or "ClrType" in t or "ClassVar" in t]
    assert not [p for p, t in texts.items() if "from bhom_schema." in t.replace("from bhom_schema._support", "")]
    assert sorted(p.name for p in package.iterdir()) == ["__init__.py", "_index", "_support", "_version.py"]

    beam = texts["BH/oM/FixtureAlpha/Beam.py"]
    assert "from BH.oM.Base.BHoMObject import BHoMObject\nfrom BH.oM.FixtureAlpha.Options import Options\n" in beam
    assert "\n\n\nclass Beam(BHoMObject):\n    Span: Annotated[float, Quantity('Length', 'm'), DisplayText('Span length')]" in beam
    assert "\n    Count: int = 3\n" in beam
    assert "from typing import Annotated\n" in beam

def test_every_migrated_module_imports_and_type_checks(tmp_path: Path):
    """Checks that each module of the migrated fixture package imports, in a fresh process, and that pyright in strict mode finds no error in it."""
    package = copy_package(require_output("fixtures"), tmp_path)
    migrate_layout(package)

    done = subprocess.run([sys.executable, "-I", "-c", IMPORT_ALL, str(tmp_path)], capture_output=True, text=True, timeout=600)
    assert done.stdout.startswith("0\n"), done.stdout + done.stderr

    checked = run_pyright(tmp_path, include="BH")
    assert checked.returncode == 0, checked.stdout[-3000:]

def test_migration_is_deterministic_and_happens_once(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    """Checks that two migrations of the same package give the same files, and that a migrated package is refused."""
    trees: list[dict[str, str]] = []
    for name in ("a", "b"):
        package = copy_package(require_output("fixtures"), tmp_path / name)
        assert main(["migrate-layout", str(package)]) == 0
        trees.append({p.relative_to(tmp_path / name).as_posix(): p.read_text(encoding="utf-8") for p in sorted((tmp_path / name).rglob("*.py"))})

    assert trees[0] == trees[1]
    with pytest.raises(MigrationError, match="already in the namespace layout"):
        migrate_layout(tmp_path / "a" / "bhom_schema")

    assert main(["migrate-layout", str(tmp_path / "a")]) == 1
    assert "already in the namespace layout" in capsys.readouterr().err

def test_the_committed_classes_migrate_to_the_same_manifest(tmp_path: Path):
    """Checks every committed class: the migrated package reads back as the same manifest, and the ancestors worked out from the bases are the ones the
    generator wrote in the registries."""
    package = copy_package(REPO / "src" / "bhom_schema", tmp_path)
    before = read_package(package)
    registered = {clr: tuple(entry[1]) for clr, entry in read_index_registries(package).items()}
    worked_out = ancestors_from_bases(before)
    assert {clr: worked_out[clr] for clr in registered} == registered

    migrate_layout(package)

    assert compare_manifests(before, read_package(package), allow_extra=False, ignore=frozenset({"path"})) == []

def read_index_registries(package: Path) -> dict[str, tuple[str, tuple[str, ...]]]:
    """Reads the `_registry.py` of every assembly folder of a package."""
    from py2cs.layout import index_values
    found: dict[str, tuple[str, tuple[str, ...]]] = {}
    for registry in sorted(package.glob("*/_registry.py")):
        found.update(index_values(registry.read_text(encoding="utf-8")).get("CLASSES", {}))

    return found

def test_verify_and_skip_failing_work_in_the_namespace_layout(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    """Checks `py2cs verify` on a migrated package, given as `bhom_schema` or as the folder holding it: every class module under BH is imported. Then
    `--skip-failing` deletes a module that does not import, with its lines in the type index, and the package passes.

    Protects the generation and release workflows, which keep passing `src/bhom_schema`, across the switch.
    """
    package = copy_package(require_output("fixtures"), tmp_path)
    migrate_layout(package)
    count, problems = verify_package(package)
    assert count == len(list((tmp_path / "BH").rglob("*.py"))) and problems == []
    assert verify_package(tmp_path)[0] == count

    scalars = tmp_path / "BH" / "oM" / "FixtureAlpha" / "Scalars.py"
    lines = scalars.read_text(encoding="utf-8").split("\n", 1)
    scalars.write_text(lines[0] + "\nfrom BH.oM.Nowhere import Missing\n" + lines[1], encoding="utf-8")
    assert any("BH.oM.FixtureAlpha.Scalars" in p for p in verify_package(package)[1])

    assert main(["verify", "--package", str(package), "--skip-failing"]) == 0
    assert "skipped: BH.oM.FixtureAlpha.Scalars" in capsys.readouterr().out
    assert not scalars.exists()
    index = (package / "_index" / "FixtureAlpha_oM.py").read_text(encoding="utf-8")
    assert "'BH.oM.FixtureAlpha.Scalars'" not in index and "'BH.oM.FixtureAlpha.Beam'" in index

def test_the_alpha_version_reads_the_version_file_from_either_root(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    """Checks that `py2cs alpha-version` finds `bhom_schema/_version.py` whether it is given the `bhom_schema` folder or the folder that holds BH."""
    package = copy_package(require_output("fixtures"), tmp_path)
    migrate_layout(package)
    for root in (package, tmp_path):
        assert main(["alpha-version", "--package", str(root)]) == 0
        assert capsys.readouterr().out.strip().split(".0a")[0] in (package / "_version.py").read_text(encoding="utf-8")
