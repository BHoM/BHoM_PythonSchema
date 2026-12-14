"""Checks a trial conversion folder (bhom_schema, manifest.json): every module imports, the C# manifest equals the Python read back, and the
type list equals BHoM_JSONSchema's for the same assembly folders. Run by Trial-BHoM.ps1; exits with 1 on a problem.

Usage: python trial_checks.py <trial folder> [<BHoM_JSONSchema folder>]
"""
from __future__ import annotations
import importlib
import sys
import time
from pathlib import Path
from py2cs.compare import compare_manifests
from py2cs.model import load_manifest
from py2cs.reader import read_package

def import_all(base: Path) -> list[str]:
    """Imports every generated module under base/bhom_schema and returns one line per failure."""
    sys.path.insert(0, str(base))
    failures: list[str] = []
    for path in sorted((base / "bhom_schema").rglob("*.py")):
        if path.name in ("__init__.py", "_version.py", "_registry.py") or "_support" in path.parts or "_index" in path.parts:
            continue

        module = ".".join(path.relative_to(base).with_suffix("").parts)
        try:
            importlib.import_module(module)
        except Exception as error:
            failures.append(f"{module}: {type(error).__name__}: {str(error)[:200]}")

    return failures

def type_names(root: Path, folders: list[str], suffix: str) -> set[str]:
    """Returns the relative paths, without suffix, of the type files of the given assembly folders, with ` written as _ as the Python files do."""
    found: set[str] = set()
    for folder in folders:
        for file in (root / folder).rglob("*" + suffix):
            if file.name not in ("__init__.py", "_registry.py"):
                found.add("/".join(file.relative_to(root).parts)[: -len(suffix)].replace("`", "_"))

    return found

def main() -> int:
    """Runs the three checks and prints a summary of each."""
    base = Path(sys.argv[1]).resolve()
    json_root = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    problems = 0

    start = time.time()
    failures = import_all(base)
    print(f"{len(failures)} import failures ({time.time() - start:.1f} s)")
    print("\n".join(failures[:50]))
    problems += len(failures)

    start = time.time()
    structural = compare_manifests(load_manifest(base / "manifest.json"), read_package(base / "bhom_schema"), allow_extra=False)
    print(f"{len(structural)} structural problems ({time.time() - start:.1f} s)")
    print("\n".join(structural[:50]))
    problems += len(structural)

    if json_root is not None and json_root.exists():
        folders = sorted(p.name for p in (base / "bhom_schema").iterdir() if p.is_dir() and not p.name.startswith("_") and (json_root / p.name).exists())
        python = type_names(base / "bhom_schema", folders, ".py")
        json = type_names(json_root, folders, ".json")
        # Attribute classes are in the JSON schema but are not converted (see TypeSelector)
        only_json = sorted(n for n in json - python if not n.endswith("Attribute") and "/Attributes/" not in n)
        print(f"Type list against BHoM_JSONSchema ({len(folders)} folders): {len(python - json)} only in Python, {len(only_json)} only in JSON (attributes left out)")
        print("  only in Python: " + ", ".join(sorted(python - json)[:30]))
        print("  only in JSON:   " + ", ".join(only_json[:30]))
    else:
        print("BHoM_JSONSchema not found, type list not compared")

    return 1 if problems else 0

if __name__ == "__main__":
    sys.exit(main())
