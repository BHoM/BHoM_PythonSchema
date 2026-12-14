"""The pull request labels py2cs reads, and the `assembly:<Assembly>` labels it keeps in step with the type index.

A class written by hand in a namespace that no assembly owns, such as a new `BH.oM.Foo`, cannot be placed by py2cs. Its pull request names the
assembly with the label `assembly:<Assembly>`, for example `assembly:Structure_oM`. One label per assembly of the type index is made by a maintainer
(`py2cs assembly-labels --create`), and the weekly generation reports the assemblies that have none.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

from py2cs.layout import layout_of, read_index

ASSEMBLY_LABEL_PREFIX = "assembly:"
LABEL_COLOUR = "c5def5"

def parse_labels(text: str) -> list[str]:
    """Splits the comma-separated labels a workflow passes into their names."""
    return [label.strip() for label in text.split(",") if label.strip()]

def label_assembly(labels: list[str]) -> str | None:
    """Returns the assembly that an `assembly:<Assembly>` label of the pull request names, or None when it has none. Raises ValueError for two of them,
    since the label applies to every class of the pull request that no assembly owns: classes for two new assemblies go in two pull requests."""
    assemblies = sorted({label[len(ASSEMBLY_LABEL_PREFIX):].strip() for label in labels if label.startswith(ASSEMBLY_LABEL_PREFIX)})
    if len(assemblies) > 1:
        raise ValueError(f"the pull request has {len(assemblies)} assembly labels ({', '.join(assemblies)}); keep one, and put the classes of each new "
                         "assembly in a pull request of their own")

    return assemblies[0] if assemblies else None

def label_name(assembly: str) -> str:
    """Returns the name of the label of an assembly."""
    return ASSEMBLY_LABEL_PREFIX + assembly

def index_assemblies(root: Path) -> list[str]:
    """Lists, sorted, the assemblies of the type index of a package in either layout."""
    return sorted(read_index(layout_of(root).index_folder).assemblies)

def missing_labels(assemblies: list[str], existing: list[str]) -> list[str]:
    """Returns the labels of the assemblies that the repository does not have yet, sorted."""
    have = set(existing)
    return [label_name(a) for a in assemblies if label_name(a) not in have]

def existing_labels(listing: Path | None) -> list[str]:
    """Returns the label names of the repository: from a file holding the JSON of `gh label list --json name`, or from `gh` itself."""
    text = listing.read_text(encoding="utf-8") if listing is not None else subprocess.run(
        ["gh", "label", "list", "--limit", "1000", "--json", "name"], capture_output=True, text=True, check=True).stdout
    return [str(entry["name"]) for entry in json.loads(text)]

def create_label(label: str) -> None:
    """Creates one assembly label in the repository with `gh`."""
    assembly = label[len(ASSEMBLY_LABEL_PREFIX):]
    description = f"New classes in a namespace no assembly owns go to the C# assembly {assembly}"
    subprocess.run(["gh", "label", "create", label, "--color", LABEL_COLOUR, "--description", description], check=True)
