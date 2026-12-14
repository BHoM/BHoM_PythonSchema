"""Where the classes of a package are, in either of its two layouts, and the type index of the namespace layout.

- Today's layout: one folder per C# assembly under `bhom_schema` (`bhom_schema/Structure_oM/Elements/Bar.py`), each class with a `__bhom__` marker.
- The namespace layout: one folder per C# namespace under `BH` (`BH/oM/Structure/Elements/Bar.py`), with no marker. The class's C# name is its module
  path; its assembly, kind and what Python cannot say come from the type index, `bhom_schema/_index/<Assembly>.py`.

Both are read into the same manifest, keyed by C# name. The index is read with ast, never imported.
"""

from __future__ import annotations

import ast
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, cast

ROOT_PACKAGE = "bhom_schema"
NAMESPACE_PACKAGE = "BH"
INDEX_FOLDER = "_index"
# The folders of the package that are written by hand, never generated: they are Python tools, not oM classes, so none of the one-class-per-file rules apply to them
HAND_WRITTEN = {"_support", "tables", "mapping"}
# Generated folders that hold no class: the type index
NOT_CLASSES = {INDEX_FOLDER}
# Generated files that hold no class
NOT_CLASS_FILES = {"__init__.py", "_version.py", "_registry.py"}
# A guessed assembly owns at least a namespace this long, such as BH.oM.Structure: BH.oM alone says nothing
SHORTEST_OWNED_NAMESPACE = 3

@dataclass(frozen=True)
class Layout:
    """The layout of a package: the folder module paths start from, and whether classes are laid out by namespace."""

    # The bhom_schema folder in today's layout; the folder that holds BH (and bhom_schema) in the namespace layout
    root: Path
    namespaced: bool

    @property
    def package(self) -> Path:
        """Returns the `bhom_schema` folder, which holds the support package, `_version.py` and the type index in both layouts."""
        return self.root / ROOT_PACKAGE if self.namespaced else self.root

    @property
    def import_root(self) -> Path:
        """Returns the folder to put on `sys.path` so the class modules and `bhom_schema` import from this package."""
        return self.root if self.namespaced else self.root.parent

    def class_modules(self) -> list[str]:
        """Lists the dotted module names of the class files, sorted as the files are."""
        return [self.module_of(path) for path in self.class_files()]

    @property
    def index_folder(self) -> Path:
        """Returns the folder of the type index, `bhom_schema/_index`."""
        return self.root / ROOT_PACKAGE / INDEX_FOLDER if self.namespaced else self.root / INDEX_FOLDER

    def class_files(self) -> list[Path]:
        """Lists the files of the package that hold a class, sorted: every `.py` file under `BH`, or under `bhom_schema` but the hand-written and generated
        files that hold none."""
        if self.namespaced:
            return sorted(p for p in (self.root / NAMESPACE_PACKAGE).rglob("*.py") if p.name != "__init__.py")

        files: list[Path] = []
        for path in sorted(self.root.rglob("*.py")):
            if path.name in NOT_CLASS_FILES or path.relative_to(self.root).parts[0] in HAND_WRITTEN | NOT_CLASSES:
                continue

            files.append(path)

        return files

    def is_class_module(self, module: str) -> bool:
        """Tells whether an imported module is one of the package's class modules, not the support package or a third-party one."""
        if self.namespaced:
            return module.startswith(NAMESPACE_PACKAGE + ".")

        return module.startswith(ROOT_PACKAGE + ".") and not module.startswith(ROOT_PACKAGE + "._support")

    def path_of(self, module: str) -> Path | None:
        """Returns the file of a class module, or None when the module is not one of the package's or its file does not exist."""
        if not self.is_class_module(module):
            return None

        parts = module.split(".") if self.namespaced else module.split(".")[1:]
        path = self.root.joinpath(*parts).with_suffix(".py")
        return path if path.exists() else None

    def module_of(self, path: Path) -> str:
        """Returns the dotted module name of a class file."""
        parts = path.relative_to(self.root).with_suffix("").parts
        return ".".join(parts if self.namespaced else (ROOT_PACKAGE, *parts))

def layout_of(root: Path) -> Layout:
    """Works out the layout of a package root, which may be the `bhom_schema` folder, the folder that holds it, or the `BH` folder.

    A `BH` folder in the root, or beside the `bhom_schema` folder given, means the namespace layout; anything else is today's layout. So the workflows
    pass the same `src/bhom_schema` before and after the switch.
    """
    if root.name == NAMESPACE_PACKAGE:
        return Layout(root.parent, True)

    if (root / NAMESPACE_PACKAGE).is_dir():
        return Layout(root, True)

    if root.name == ROOT_PACKAGE and (root.parent / NAMESPACE_PACKAGE).is_dir():
        return Layout(root.parent, True)

    if root.name != ROOT_PACKAGE and (root / ROOT_PACKAGE).is_dir():
        return Layout(root / ROOT_PACKAGE, False)

    return Layout(root, False)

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
