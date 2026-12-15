"""`py2cs verify`: the check the weekly generation runs on its output before committing it."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from py2cs.__main__ import main
from py2cs.ci import verify_package
from support import OUTPUT, require_output

def copy_fixtures(folder: Path) -> Path:
    """Copies the generated fixtures, their `BH` folder and `bhom_schema` package, into a folder and returns the `bhom_schema` folder."""
    shutil.copytree(require_output("fixtures").parent, folder, ignore=shutil.ignore_patterns("__pycache__", "*.json", "*.txt"), dirs_exist_ok=True)
    return folder / "bhom_schema"

def test_the_generated_fixtures_pass(capsys: pytest.CaptureFixture[str]):
    """Checks that `verify_package` and the `py2cs verify` command report no problems for the generated fixtures package against its C# manifest.

    Protects the check the weekly generation runs on its output before committing it.
    """
    package = require_output("fixtures")
    count, problems = verify_package(package, OUTPUT / "fixtures" / "manifest.json")
    assert problems == [] and count > 20

    assert main(["verify", "--package", str(package), "--manifest", str(OUTPUT / "fixtures" / "manifest.json")]) == 0
    assert "0 problems" in capsys.readouterr().out

def test_a_module_that_does_not_import_fails(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    """Checks that a generated module that fails to import is reported as an import failure and makes `py2cs verify` exit 1.

    Protects the weekly generation from committing a package that cannot be imported.
    """
    package = copy_fixtures(tmp_path)
    (tmp_path / "BH" / "oM" / "FixtureAlpha" / "Broken.py").write_text("from BH.oM.Nowhere import Missing\n", encoding="utf-8")

    _, problems = verify_package(package)
    assert any(p.startswith("import failed: BH.oM.FixtureAlpha.Broken: ModuleNotFoundError") for p in problems)

    assert main(["verify", "--package", str(package)]) == 1
    assert "error: import failed" in capsys.readouterr().out

def test_skip_failing_deletes_generated_modules_that_do_not_import_and_their_users(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    """Checks that `verify --skip-failing` deletes a generated module that does not import and the generated module that imports it, removes its lines from
    the type index, leaves their classes out of the comparison with the C# manifest, and passes.

    Protects the rule of the weekly generation that a class that cannot be converted is left out instead of stopping the whole package.
    """
    package = copy_fixtures(tmp_path)
    scalars = tmp_path / "BH" / "oM" / "FixtureAlpha" / "Scalars.py"
    scalars.write_text("from BH.oM.Nowhere import Missing\n" + scalars.read_text(encoding="utf-8"), encoding="utf-8")
    users = [p for p in (tmp_path / "BH").rglob("*.py") if p != scalars and "import Scalars" in p.read_text(encoding="utf-8")]
    manifest = OUTPUT / "fixtures" / "manifest.json"

    assert main(["verify", "--package", str(package), "--manifest", str(manifest), "--skip-failing"]) == 0
    out = capsys.readouterr().out
    assert "skipped: BH.oM.FixtureAlpha.Scalars" in out and "0 problems" in out
    assert not scalars.exists() and not any(p.exists() for p in users)
    index = (package / "_index" / "FixtureAlpha_oM.py").read_text(encoding="utf-8")
    assert "'BH.oM.FixtureAlpha.Scalars'" not in index and "'BH.oM.FixtureAlpha.LineLike'" in index

def test_skip_failing_never_deletes_a_hand_written_module(tmp_path: Path):
    """Checks that `verify --skip-failing` leaves a hand-written module that does not import in place, so it is still reported and the check fails.

    Protects hand-written classes from being deleted by the weekly generation.
    """
    package = copy_fixtures(tmp_path)
    broken = tmp_path / "BH" / "oM" / "FixtureAlpha" / "Broken.py"
    broken.write_text("from BH.oM.Nowhere import Missing\n", encoding="utf-8")

    assert main(["verify", "--package", str(package), "--skip-failing"]) == 1
    assert broken.exists()

def test_a_package_that_differs_from_the_csharp_manifest_fails(tmp_path: Path):
    """Checks that deleting a generated class file makes `verify_package` report that class as missing against the C# manifest.

    Protects the weekly generation from committing a package that lacks classes the C# has.
    """
    package = copy_fixtures(tmp_path)
    (tmp_path / "BH" / "oM" / "FixtureAlpha" / "Scalars.py").unlink()

    _, problems = verify_package(package, OUTPUT / "fixtures" / "manifest.json")
    assert "BH.oM.FixtureAlpha.Scalars: missing" in problems

def test_verify_accepts_the_bhom_schema_folder_or_the_folder_that_holds_bh(tmp_path: Path):
    """Checks that `verify_package` imports the same class modules whether it is given the `bhom_schema` folder (as the workflows do) or the folder holding `BH`."""
    package = copy_fixtures(tmp_path)
    count, problems = verify_package(package)
    assert count == len(list((tmp_path / "BH").rglob("*.py"))) and problems == []
    assert verify_package(tmp_path)[0] == count

def test_the_alpha_version_reads_the_version_file_from_either_root(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    """Checks that `py2cs alpha-version` finds `bhom_schema/_version.py` whether it is given the `bhom_schema` folder or the folder that holds BH."""
    package = copy_fixtures(tmp_path)
    for root in (package, tmp_path):
        assert main(["alpha-version", "--package", str(root)]) == 0
        assert capsys.readouterr().out.strip().split(".0a")[0] in (package / "_version.py").read_text(encoding="utf-8")
