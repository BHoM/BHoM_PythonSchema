"""Where the classes of a package are, and the type index.

One folder per C# namespace under `BH` (`BH/oM/Structure/Elements/Bar.py`), with no marker in the file. The class's C# name is its module path; its assembly,
kind and what Python cannot say come from the type index, `bhom_schema/_index/<Assembly>.py`. The index is read with ast, never imported.
"""

from __future__ import annotations

import ast
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, cast

ROOT_PACKAGE = "bhom_schema"
NAMESPACE_PACKAGE = "BH"
INDEX_FOLDER = "_index"
# A guessed assembly owns at least a namespace this long, such as BH.oM.Structure: BH.oM alone says nothing
SHORTEST_OWNED_NAMESPACE = 3

@dataclass(frozen=True)
class Layout:
    """The layout of a package: the folder that holds `BH` and `bhom_schema`, from which every module path starts."""

    root: Path

    @property
    def package(self) -> Path:
        """Returns the `bhom_schema` folder, which holds the support package, `_version.py` and the type index."""
        return self.root / ROOT_PACKAGE

    @property
    def import_root(self) -> Path:
        """Returns the folder to put on `sys.path` so the class modules and `bhom_schema` import from this package."""
        return self.root

    def class_modules(self) -> list[str]:
        """Lists the dotted module names of the class files, sorted as the files are."""
        return [self.module_of(path) for path in self.class_files()]

    @property
    def index_folder(self) -> Path:
        """Returns the folder of the type index, `bhom_schema/_index`."""
        return self.package / INDEX_FOLDER

    def class_files(self) -> list[Path]:
        """Lists the files of the package that hold a class, sorted: every `.py` file under `BH`."""
        return sorted(p for p in (self.root / NAMESPACE_PACKAGE).rglob("*.py") if p.name != "__init__.py")

    def is_class_module(self, module: str) -> bool:
        """Tells whether an imported module is one of the package's class modules, not the support package or a third-party one."""
        return module.startswith(NAMESPACE_PACKAGE + ".")

    def path_of(self, module: str) -> Path | None:
        """Returns the file of a class module, or None when the module is not one of the package's or its file does not exist."""
        if not self.is_class_module(module):
            return None

        path = self.root.joinpath(*module.split(".")).with_suffix(".py")
        return path if path.exists() else None

    def module_of(self, path: Path) -> str:
        """Returns the dotted module name of a class file."""
        return ".".join(path.relative_to(self.root).with_suffix("").parts)

def layout_of(root: Path) -> Layout:
    """Works out the layout of a package root, which may be the folder that holds `BH` and `bhom_schema` (`src`), the `bhom_schema` folder or the `BH` folder.

    The workflows pass `src/bhom_schema`; the classes are in the `BH` folder beside it.
    """
    if root.name in (NAMESPACE_PACKAGE, ROOT_PACKAGE):
        return Layout(root.parent)

    return Layout(root)

@dataclass
class TypeIndex:
    """The type index as py2cs reads it: for each C# name, its assembly, kind, ancestors and details; and each assembly's repository."""

    assembly_by_type: dict[str, str] = field(default_factory=lambda: {})
    kind_by_type: dict[str, str] = field(default_factory=lambda: {})
    ancestors_by_type: dict[str, tuple[str, ...]] = field(default_factory=lambda: {})
    details_by_type: dict[str, dict[str, Any]] = field(default_factory=lambda: {})
    repo_by_assembly: dict[str, str] = field(default_factory=lambda: {})

    @property
    def assemblies(self) -> set[str]:
        """Returns the assemblies the index knows: those with a module, whether or not they have a type."""
        return set(self.repo_by_assembly) | set(self.assembly_by_type.values())

    def owner_of(self, namespace: str) -> str | None:
        """Returns the assembly that owns a namespace, or the longest namespace above it, such as `BH.oM.Structure.Elements` for a new
        `BH.oM.Structure.Elements.Trusses`. None when no namespace of at least three parts is owned."""
        assembly_by_namespace = {clr.rsplit(".", 1)[0]: assembly for clr, assembly in self.assembly_by_type.items()}
        parts = namespace.split(".")
        for length in range(len(parts), SHORTEST_OWNED_NAMESPACE - 1, -1):
            owner = assembly_by_namespace.get(".".join(parts[:length]))
            if owner is not None:
                return owner

        return None

def read_index(folder: Path) -> TypeIndex:
    """Reads every module of an `_index` folder (`REPO`, `TYPES` and `DETAILS`), or returns an empty index when the folder is missing."""
    index = TypeIndex()
    if not folder.is_dir():
        return index

    for path in sorted(folder.glob("*.py")):
        if path.stem.startswith("_"):
            continue

        values = index_values(path.read_text(encoding="utf-8"))
        assembly = path.stem
        if values.get("REPO"):
            index.repo_by_assembly[assembly] = str(values["REPO"])

        for clr, (kind, ancestors) in cast(dict[str, tuple[str, tuple[str, ...]]], values.get("TYPES", {})).items():
            index.assembly_by_type[clr] = assembly
            index.kind_by_type[clr] = kind
            index.ancestors_by_type[clr] = tuple(ancestors)

        index.details_by_type.update(cast(dict[str, dict[str, Any]], values.get("DETAILS", {})))

    return index

def index_values(text: str) -> dict[str, Any]:
    """Returns the values of the top-level assignments of an index module (REPO, TYPES, DETAILS), read as literals."""
    values: dict[str, Any] = {}
    for node in ast.parse(text).body:
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name) and node.value is not None:
            values[node.target.id] = ast.literal_eval(node.value)
        elif isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            values[node.targets[0].id] = ast.literal_eval(node.value)

    return values
