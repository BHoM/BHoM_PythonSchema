"""Strict reading of a bhom_schema folder: every problem a hand-written class has, before any C# is drafted."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from py2cs.layout import layout_of, read_index
from py2cs.model import TypeInfo
from py2cs.reader import ReadError, read_package
from py2cs.resolve import Listing, normalise

@dataclass
class CheckResult:
    errors: list[ReadError] = field(default_factory=lambda: [])
    warnings: list[str] = field(default_factory=lambda: [])

def description_warnings(before: TypeInfo | None, after: TypeInfo) -> list[str]:
    """Warns about a new class, or a new property of a class, that has no description, because BHoM requires one on every oM class and property.

    `check_package` calls it for the classes a Python change adds or modifies, so `py2cs check` reports them before a C# draft is made.
    """
    warnings: list[str] = []
    if before is None and not after.description:
        warnings.append(f"{after.simple_name} has no description; add a docstring (BHoM requires one on every oM class)")
    known = {p.name for p in before.properties} if before is not None else set[str]()
    for prop in after.properties:
        if prop.name not in known and not prop.description:
            warnings.append(f"{after.simple_name}.{prop.name} has no description; add Field(description=...) (BHoM requires one on every oM property)")
    return warnings

def check_package(root: Path, base_root: Path | None = None, default_assembly: str | None = None, allowed: Listing | None = None) -> CheckResult:
    """Reads a bhom_schema folder strictly and collects every problem of the hand-written Python (errors) and every missing description or worked-out marker (warnings), without drafting any C#.

    The `check` command and the PR checks workflow run it first. With base_root (the package before the change) the new classes and properties are checked
    for descriptions; without it, only classes that have no written __bhom__ marker are, since those were written by hand.

    `default_assembly` is the assembly the PR label `assembly:<Assembly>` names, for a class in a namespace no assembly owns. A class placed by it must
    land in a repository of `allowed` (Linked-PR-repositories.txt), where its draft C# pull request can be raised.
    """
    result = CheckResult()
    head = read_package(root, result.errors, default_assembly)
    if default_assembly is not None and allowed is not None:
        result.errors += label_errors(root, head, default_assembly, allowed)

    base = read_package(base_root, []) if base_root is not None else None
    for clr_name in sorted(head):
        info = head[clr_name]
        warnings = list(info.notes)
        if base is not None:
            before = base.get(clr_name)
            if before is None or before != info:
                warnings += description_warnings(before, info)
        elif info.notes:
            warnings += description_warnings(None, info)
        result.warnings += [f"{info.relative_path}: {w}" for w in warnings]
    return result

def label_errors(root: Path, head: dict[str, TypeInfo], assembly: str, allowed: Listing) -> list[ReadError]:
    """Lists an error for each class placed in an assembly by the PR label whose repository is not one where C# pull requests may be raised."""
    repo = read_index(layout_of(root).index_folder).repo_by_assembly.get(assembly)
    listed = {normalise(r).lower() for r in allowed}
    errors: list[ReadError] = []
    for info in head.values():
        if info.assembly == assembly and any("assembly label" in note for note in info.notes) and (repo is None or normalise(repo).lower() not in listed):
            errors.append(ReadError(info.relative_path, 0, f"the label assembly:{assembly} names an assembly of {repo or 'no known repository'}, which is not "
                                    "listed in Linked-PR-repositories.txt, so no C# pull request can be raised for it"))

    return errors
