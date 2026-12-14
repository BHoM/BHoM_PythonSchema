"""Helpers for the GitHub workflows: which repositories a Python change touches, and a check of a generated package."""

from __future__ import annotations

import ast
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

from py2cs.compare import compare_manifests
from py2cs.diff import diff_manifests
from py2cs.github import MockGitHub, MockRepository, GitHubClient, RestClient
from py2cs.layout import INDEX_FOLDER, layout_of
from py2cs.model import Manifest, TypeInfo, load_manifest
from py2cs.reader import Resolver, find_marker, read_package
from py2cs.resolve import Listing, ResolveError, resolve_repo

def load_allowed(path: Path) -> Listing:
    """Reads a list of repositories, one Owner/Name per line (# starts a comment), as a repository listing: Linked-PR-repositories.txt, where C# pull requests
    may be raised, or Converted-repositories.txt.

    The `repos` and `plan` commands use the first to refuse any class whose `__bhom__` names another repository, so a Python pull request cannot aim
    a draft pull request at a repository the GitHub App can reach but that is not part of the loop.
    """
    repos = [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip() and not line.strip().startswith("#")]
    return {repo: [] for repo in repos}

def manual_repos(converted: Listing | None, allowed: Listing | None) -> frozenset[str]:
    """Returns, lower-cased, the repositories whose classes are converted but in which no C# pull request may be raised, such as BHoM/BHoM.

    A Python change to one of their classes is not an error: `affected_repos` and `make_plan` leave it out with a note, and the C# change is made by hand.
    """
    allowed_names = {r.lower() for r in (allowed or {})}
    return frozenset(r.lower() for r in (converted or {}) if r.lower() not in allowed_names)

def is_manual(info: TypeInfo, manual: frozenset[str]) -> bool:
    """Tells whether a class names, in its marker, a repository whose C# changes are made by hand. Used by `affected_repos` and `make_plan`."""
    return info.repo is not None and info.repo.lower() in manual

# The label of the pull request that moves the classes to the namespace layout: it changes no C#, so it raises no linked pull request
LAYOUT_MIGRATION_LABEL = "layout-migration"

def same_csharp(base: Manifest, head: Manifest) -> bool:
    """Tells whether two manifests describe the same C#: the same classes, with the same bases, fields and members. Where the files are does not count,
    so moving the classes to another layout is no change."""
    return set(base) == set(head) and compare_manifests(base, head, allow_extra=False, ignore=frozenset({"path"})) == []

def linked_pr_skip(base: Manifest, head: Manifest, labels: list[str]) -> str | None:
    """Returns why a Python pull request raises no linked C# pull request at all, or None when it may: it has the `layout-migration` label, or its base and
    head describe the same C#. The `repos` command prints no repository then, so the linked-PR workflows do nothing."""
    if LAYOUT_MIGRATION_LABEL in labels:
        return f"the pull request has the label {LAYOUT_MIGRATION_LABEL}, so no linked C# pull request is raised"

    if same_csharp(base, head):
        return "the C# is the same before and after the change (only where the files are differs), so no linked C# pull request is raised"

    return None

def affected_repos(base: Manifest, head: Manifest, listing: Listing | None, manual: frozenset[str] = frozenset(), notes: list[str] | None = None) -> tuple[list[str], list[str]]:
    """Lists the C# repositories that own the classes a Python change adds, removes or modifies, and the classes whose repository cannot be resolved or is not allowed.
    A class of a manual repository is left out, and a note saying so is added to notes.

    The `repos` command prints the list as the matrix of the linked-PR workflow, which raises one draft pull request per repository.
    """
    repos: set[str] = set()
    problems: list[str] = []
    for change in diff_manifests(base, head).changes:
        info = head.get(change.clr_name) or base[change.clr_name]
        if is_manual(info, manual):
            if notes is not None:
                notes.append(f"{change.clr_name}: {info.repo} is converted but no linked C# pull request is raised in it; make the C# change by hand")

            continue

        try:
            repos.add(resolve_repo(info, listing).repo)
        except ResolveError as e:
            problems.append(str(e))
    return sorted(repos), problems

IMPORT_ALL = """
import importlib, json, sys
# -I ignores PYTHONPATH, so put the checked package first, ahead of any bhom_schema installed in the environment
sys.path.insert(0, sys.argv[1])
modules = json.loads(sys.stdin.read())
failures = []
for module in modules:
    try:
        importlib.import_module(module)
    except Exception as error:
        failures.append(f"{module}: {type(error).__name__}: {str(error)[:150]}")
print(json.dumps({"count": len(modules), "failures": failures}))
"""

GENERATED_HEADER = "# Generated by BHoM_PythonSchema"

def _import_all(package: Path) -> tuple[int, list[str], str | None]:
    """Imports every class module of a package, in either layout, in a separate interpreter and returns the number of modules, the failures as
    `module: Error: message`, and an error text when the check itself did not run.

    Used by `verify_package` and `skip_failing_modules`, so the checked package does not mix with the one installed in this environment.
    """
    layout = layout_of(package)
    environment = dict(os.environ, PYTHONPATH=str(layout.import_root))
    done = subprocess.run([sys.executable, "-I", "-c", IMPORT_ALL, str(layout.import_root)], input=json.dumps(layout.class_modules()), capture_output=True,
                          text=True, env=environment, timeout=900)
    try:
        found = json.loads(done.stdout.strip().splitlines()[-1])
        return int(found["count"]), list(found["failures"]), None
    except (ValueError, IndexError, KeyError):
        return 0, [], (done.stderr or done.stdout).strip()[:300]

def skip_failing_modules(package: Path) -> dict[str, str]:
    """Deletes the generated modules of a package that fail to import, again and again until every module left imports, and returns the C# name of each deleted
    class with the reason. A hand-written module (without the generated header) is never deleted, so it stays a failure.

    The `verify --skip-failing` command runs it in the weekly generation, so one class that does not import is left out instead of stopping the whole package.
    """
    skipped: dict[str, str] = {}
    layout = layout_of(package)
    while True:
        _, failures, _ = _import_all(package)
        deleted = False
        for failure in failures:
            module = failure.split(":", 1)[0]
            path = layout.path_of(module)
            if path is None or not path.read_text(encoding="utf-8").startswith(GENERATED_HEADER):
                continue

            marker = marker_of_file(package, path)
            skipped[str(marker["clr_name"]) if marker else module] = failure
            path.unlink()
            if not layout.namespaced:
                drop_from_registry(layout.root, module)

            if marker:
                drop_from_index(layout.package, str(marker["clr_name"]), str(marker.get("assembly", "")))

            deleted = True

        if not deleted:
            return skipped

def marker_of_file(package: Path, path: Path) -> dict[str, Any] | None:
    """Returns what a class file says about itself, in either layout (its `__bhom__` marker, or its C# name and assembly from its path and the type
    index), or None when the file has no class or it cannot be worked out."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    classes = [node for node in tree.body if isinstance(node, ast.ClassDef)]
    if not classes:
        return None

    try:
        return Resolver(package).marker_of(path, classes[0], tree).marker
    except ValueError:
        return find_marker(tree)

def drop_from_registry(package: Path, module: str) -> None:
    """Removes the line of a deleted class from the `_registry.py` of its assembly folder, so no interface field offers a class whose module is gone.

    `skip_failing_modules` calls it for every module it deletes; a module with no registry line (an interface, an enum) changes nothing.
    """
    parts = module.split(".")
    registry = package / parts[1] / "_registry.py"
    if len(parts) < 3 or not registry.is_file():
        return

    entry = f": ({'.'.join(parts[1:])!r}, "
    lines = registry.read_text(encoding="utf-8").splitlines(keepends=True)
    kept = [line for line in lines if entry not in line]
    if len(kept) != len(lines):
        registry.write_text("".join(kept), encoding="utf-8", newline="\n")

def drop_from_index(package: Path, clr_name: str, assembly: str) -> None:
    """Removes the TYPES and DETAILS lines of a deleted class from the type index module of its assembly, so `type_info` names no class whose module is gone.

    `skip_failing_modules` calls it for every generated module it deletes; nothing changes when the assembly has no index module.
    """
    index = package / INDEX_FOLDER / f"{assembly}.py"
    if not assembly or not index.is_file():
        return

    entry = f"    {clr_name!r}: "
    lines = index.read_text(encoding="utf-8").splitlines(keepends=True)
    kept = [line for line in lines if not line.startswith(entry)]
    if len(kept) != len(lines):
        index.write_text("".join(kept), encoding="utf-8", newline="\n")

def verify_package(package: Path, manifest: Path | None = None, skipped: frozenset[str] = frozenset()) -> tuple[int, list[str]]:
    """Checks a generated package: imports every module, and compares what py2cs reads back from the files with the C# manifest, leaving out the skipped C# classes.
    Returns the number of modules and the problems.

    The `verify` command runs it in the weekly generation workflow before anything is committed, so a package that does not import or does not match the C# is never committed.
    """
    problems: list[str] = []
    count, failures, error = _import_all(package)
    problems += [f"import failed: {f}" for f in failures]
    if error is not None:
        problems.append(f"the import check did not run: {error}")

    if manifest is not None:
        expected = {key: info for key, info in load_manifest(manifest).items() if key not in skipped}
        problems += compare_manifests(expected, read_package(package), allow_extra=False)
    return count, problems

def make_client(token_env: str | None, offline_repos: list[str] | None = None) -> tuple[GitHubClient, bool]:
    """Creates the GitHub client for the `pr` and `close` commands from a token held in an environment variable, and says whether it is an offline stand-in.

    The token is never on a command line. Without a token and with offline_repos, a MockGitHub with empty repositories stands in, so a dry run on a laptop prints what would be done without calling GitHub.
    """
    token = os.environ.get(token_env or "", "")
    if token:
        return RestClient(token), False
    if offline_repos is not None:
        return MockGitHub({repo: MockRepository() for repo in offline_repos}), True
    raise ValueError(f"the environment variable {token_env} holds no token")
