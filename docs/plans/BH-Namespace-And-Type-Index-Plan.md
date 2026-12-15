# C# namespaces in Python, no `__bhom__` block, no `ClrType`: plan

Goals:

- A notebook user imports a class the way C# names it.
- A generated class holds only its docstring and fields, written with plain Python types.
- Python users think only about Python. The tooling handles everything about C#: the C# name, assembly, repository and kind of a class, and the exact C# type of a field.

```python
# today
from bhom_schema.Structure_oM.Elements.Bar import Bar

class Polygon(SchemaModel, IImmutable, IBoundary, IPolyline):
    __bhom__: ClassVar[dict[str, Any]] = {'clr_name': 'BH.oM.Geometry.Polygon', 'assembly': 'Geometry_oM', ...}
    Vertices: Annotated[list[Point], ClrType('System.Collections.Generic.IReadOnlyList<BH.oM.Geometry.Point>')] = Field(...)

# proposed
from BH.oM.Structure.Elements.Bar import Bar

class Polygon(SchemaModel, IImmutable, IBoundary, IPolyline):
    Vertices: list[Point] = Field(...)
```

Where each piece of information goes:

- **Class facts:** `clr_name` and `namespace` are worked out from the module path. `assembly`, `repo`, `kind` and the rarer keys go into a generated **type index**, one file per assembly. That index replaces today's `_registry.py` files.
- **Field types:** when a field's exact C# type is not the default for its Python type, the C# type goes into the same index. `py2cs` picks the C# type by best match (Part 3).

The plan has four parts:

1. Part 1: the namespace layout
2. Part 2: class metadata
3. Part 3: field types
4. Part 4: how to roll the change out to the 1,200 classes on develop without breaking the workflows

## Where we stand

### The `__bhom__` block

Every generated class starts with a marker like this one (`Structure_oM/Elements/Bar.py`):

```python
__bhom__: ClassVar[dict[str, Any]] = {
    'clr_name': 'BH.oM.Structure.Elements.Bar',
    'assembly': 'Structure_oM',
    'namespace': 'BH.oM.Structure.Elements',
    'repo': 'BHoM/BHoM',
    'kind': 'class',
}
```

Counts across the 1,200 generated classes in `src/bhom_schema` (none of them is hand-written):

| Key | Classes that have it | Read by |
|---|---|---|
| `clr_name` | 1200 | `_support/schema_model.py` (`type_name`: writes and checks `_t`), `_support/polymorphic.py` (finds implementers), `tables/sql.py` (`bhom.type` table property) |
| `assembly`, `namespace` | 1200 | `py2cs` (`reader.py`), `OutputWriter` (`MissingAssemblyFolders`), manifest tests |
| `repo` | 1200 (3 values: `BHoM/BHoM`, `BHoM/DataSchema_Toolkit`, `BHoM/CSharpSchema_Test`) | `py2cs` (`ci.py`, `resolve.py`: which repository gets the C# pull request) |
| `kind` | 1200 (834 class, 197 interface, 155 enum, 14 abstract) | `mapping/catalog.py`, `tables/columns.py` |
| `properties` (interface members) | 88 | `py2cs`, manifest tests |
| `generic_params` | 47 | `py2cs`, manifest tests |
| `renamed_members` (enum members such as `None_`) | 10 | `_support/enums.py` |
| `notes` | 3 | people only |
| `flags` | 2 | `py2cs` (already visible from the `BHoMFlags` base) |
| `clr_bases` | 1 | `py2cs` |

The folder layout follows assemblies (`Structure_oM/...`), not namespaces. The C# namespace is therefore not visible in the import path, so it has to be written in each file.

### The `ClrType` marker

`PythonEmitter` adds `ClrType(...)` when a field's C# type is not the default C# type for its Python type. The defaults are `TypeMapper`'s `DefaultClr`: `int`→`int`, `float`→`double`, `list[T]`→`List<T>`, `Any`→`object`. The marker therefore covers exactly the cases where the C# type cannot be worked out from the Python annotation. There are 203 markers in 135 files:

| Group | Examples (count) | What reads it |
|---|---|---|
| Number size and char | `long` (6), `float` (1), `char` (2) | `tables/columns.py`: `long` is `BIGINT`, `float` is `FLOAT`, `char` is a one-character string |
| Collection type | `ReadOnlyDictionary<>` (40), `ReadOnlyCollection<>` (38), `IReadOnlyList<>` (15), `IEnumerable<>` (7), `HashSet`, `SortedDictionary`, `double[]`, `double[,]` | `py2cs` (rebuilds the C# property type), `tables` (element types such as a `long[]`'s `long`) |
| C# types with no Python equivalent | `System.IComparable` (42), `System.Type` (15), `Func<>` (5), `DateTimeOffset` (5), `MethodInfo`, `DataTable` | `py2cs` |
| Dictionary with a class as its key | `Dictionary<Frequency, ...>`, written as `list[tuple[...]]` | `_support/key_value_pairs.py`: writes BHoM's `k`/`v` arrays in JSON |

Because of this marker, a Python user who adds a field has to know C# types. The alignment check also requires the exact `ClrType` text the generator would write.

## Part 1: a `BH` package laid out by namespace

### Layout

The generator writes each class to the folder of its C# namespace, one module per class, named like the class:

```
src/
  BH/                          no __init__.py anywhere under BH (see below)
    oM/
      Base/
        BHoMObject.py
        IObject.py
        ...
      Structure/
        IProperty.py
        Elements/
          Bar.py               class Bar
          Node.py
      Analytical/Elements/ILink_1.py   class ILink_1[TNode]  ->  BH.oM.Analytical.Elements.ILink`1
  bhom_schema/                 runtime support and tools stay here
    _support/  tables/  mapping/  _version.py
    _index/                    new: the type index (Parts 2 and 3)
```

Inside a generated class, imports point at `BH`. The support imports stay as they are:

```python
from BH.oM.Analytical.Elements.ILink_1 import ILink_1
from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Structure.Offsets.Offset import Offset as Structure_Offsets_Offset
from bhom_schema._support import Polymorphic, Quantity
```

One distribution (`bhom-schema`, the same `pip install`) ships two top-level import packages:

- `BH` holds only the mirror of the C# object model.
- `bhom_schema` holds the Python-only machinery: JSON support, tables, mapping and the type index.

Keeping them apart stops non-C# names from showing up in the `BH.oM` tree. It also leaves `import bhom_schema.mapping` and `%pip install bhom-schema` in the Genie Code skill unchanged.

### Does it work? Checked against today's classes

I read the markers of all 1,200 classes and checked what moving to namespace folders would hit:

| Check | Result |
|---|---|
| Namespaces | 145, all under `BH.oM.` |
| A namespace whose types come from more than one assembly | 0 |
| Two classes with the same C# full name | 0 |
| A class with the same name as a sub-namespace beside it (`X.py` next to `X/`) | 0 |
| Names in one folder that differ only in case (Windows, macOS) | 0 |
| A namespace part that is a Python keyword | 0 |
| A Python class name that is not the C# name with `` `N `` written as `_N` | 0 |

So the layout works for today's classes as it stands. As more repositories are added these could stop being true, so the generator checks them on every run and **fails** on a clash (see "What changes where").

### One import form, and no `__init__.py` files

Users import a class from its own module:

```python
from BH.oM.Structure.Elements.Bar import Bar
```

`from BH.oM.Structure.Elements import Bar` is not offered. Supporting it would need generated code in every folder's `__init__.py` to hand back the class instead of the module.

With only the per-module form, no folder under `BH` needs an `__init__.py`. Every folder is a [PEP 420](https://peps.python.org/pep-0420/) namespace package. The generator writes no `__init__.py` under `BH`, and today's empty ones go away. I tried this in a scratch tree:

- The import works.
- pyright 1.1.414 checks a file that uses it with no errors.
- setuptools (`namespaces = true`, the default) finds every folder, so the wheel contains them all.

What it changes:

- **Walking the package with `pkgutil` finds nothing.** `pkgutil.walk_packages` only reports folders that have an `__init__.py`, so it returns an empty list for `BH`. `mapping/catalog.py` uses it today to list the classes; it lists them from the type index instead, which also avoids importing every module. `polymorphic.py` already moves to the index (Part 2), and the file-based readers in `py2cs` and the tests use `rglob` and need no change.
- **Two copies of `BH` merge.** Python joins the `BH` folders of every `sys.path` entry into one package. If an old and a new copy of `BH` are both on the path, a class missing from the first is silently loaded from the second. With regular packages, the first copy hides the rest instead. Where this matters:
  - The tests put a freshly generated tree in front of the installed package (`.ci/unit-tests/python/support.py`). That helper changes to make the generated `src` the only `BH` on the path.
  - A test checks that every module under `BH` loads from the same root as `bhom_schema`.
  - `py2cs verify` checks the same in CI.
- **A wrong import fails late.** `from BH.oM.Structure.Elements import Bar` does not raise an error; it gives the module `Bar`. The mistake shows when the module is called (`'module' object is not callable`). The guides show only the per-module form.
- **The first import of a module is slightly slower.** Python searches every `sys.path` entry for each folder level. This happens once per folder and is not noticeable beside importing pydantic.
- **The wheel must not pick up `__pycache__` folders.** A `__pycache__` folder now looks like a namespace package to setuptools. Add `exclude = ["*.__pycache__"]`. CI builds from a clean checkout, so this only matters for local builds.

### Does `BH` have to be globally unique?

Not in a registered sense. PyPI only registers **distribution** names (`bhom-schema`, which does not change). Import names such as `BH` are not registered anywhere. `BH` only has to be unique **within one Python environment**:

- **Another distribution that also installs a top-level `BH`.** pip does not warn when this happens. No such package is known, and `BH` is specific to BHoM. As namespace packages, the two would merge rather than overwrite each other, unless both ship the same file.
- **pythonnet.** pythonnet also exposes BHoM's .NET `BH` namespaces as Python modules, but no host runs it in the same process as this package, so the two never meet.
- **Room for other packages under `BH`.** Because the folders are namespace packages, a future package, such as a private toolkit's oM, can add `BH/oM/<Toolkit>/` from its own wheel, much as C# namespaces span several DLLs.

Linters that want lowercase module names (PEP 8, ruff `N999`) will flag `BH`. Every generated module is already PascalCase, so the project already ignores that rule for them.

## Part 2: no `__bhom__` block

### Where each key goes

| Key | New source |
|---|---|
| `clr_name` | Worked out from the module path and class (below); nothing stored |
| `namespace` | The module's package: `cls.__module__` minus the last part |
| `assembly` | Type index: the assembly whose index file lists the class |
| `repo` | Type index: once per assembly (`REPO = 'BHoM/BHoM'`), not once per class |
| `kind` | Type index (an abstract class cannot be told from an ordinary one in Python: `BaseComparisonConfig` is just `SchemaModel, IObject`) |
| `flags` | Already given by the `BHoMFlags` base. Dropped |
| `generic_params`, `clr_bases`, interface `properties`, `renamed_members` | Type index, in a `DETAILS` table for the few classes that have them |
| `notes` | A comment above the class (they are for people) and `DETAILS` |
| `implementers` (hand-written, read by `polymorphic.py`) | Dropped: the index already gives them |

### C# name from the module path

The module path is the C# full name, with `` `N `` written as `_N`:

```python
def clr_name(cls: type) -> str:
    namespace = cls.__module__.rpartition(".")[0]
    count = len(getattr(cls, "__type_params__", ()))
    name = cls.__name__.removesuffix(f"_{count}") + f"`{count}" if count else cls.__name__
    return f"{namespace}.{name}"
```

`BH.oM.Structure.Elements.Bar.Bar` gives `BH.oM.Structure.Elements.Bar`. `BH.oM.Analytical.Elements.ILink_1.ILink_1[TNode]` gives ``BH.oM.Analytical.Elements.ILink`1``. The check above found no class this rule gets wrong.

`type_name` runs every time an object is written to JSON, so the result is cached per class (`functools.cache`, or set once in `SchemaModel.__init_subclass__`).

The reverse direction gets simpler too. A `_t` value names its own module, so `load_class` no longer needs a stored module path: ``BH.oM.X.Y`2`` maps to module `BH.oM.X.Y_2`, class `Y_2`. The mapping YAML can then name classes by their C# names (`class: BH.oM.DataSchema.Storey`) instead of Python paths.

### The type index

The generator writes `bhom_schema/_index/<Assembly>.py`. It replaces each assembly folder's `_registry.py`, which now has nowhere to live because the folders follow namespaces. Like the registries, it is plain Python data: no class is imported to read it, it is byte-compiled, and pyright checks its types. Nobody edits it by hand.

```python
# Generated by BHoM_PythonSchema from the C# oM assembly Structure_oM. Do not edit by hand.
"""The classes of the assembly Structure_oM: their kind, the interfaces and abstract classes they implement, and what Python cannot say about them."""
REPO = 'BHoM/BHoM'
TYPES: dict[str, tuple[str, tuple[str, ...]]] = {
    'BH.oM.Structure.Elements.Bar': ('class', ('BH.oM.Analytical.IAnalytical', 'BH.oM.Base.IBHoMObject', 'BH.oM.Base.IObject', 'BH.oM.Dimensional.IElement', 'BH.oM.Dimensional.IElement1D', 'BH.oM.Dimensional.IElementM')),
    'BH.oM.Structure.IProperty': ('interface', ('BH.oM.Base.IBHoMObject', 'BH.oM.Base.IObject')),
    ...
}
DETAILS: dict[str, dict[str, Any]] = {
    'BH.oM.Structure.Elements.BarFEAType': {'renamed_members': {...}},
    'BH.oM.Structure.Results.BarResult': {'fields': {'ObjectId': 'System.IComparable', 'ResultCase': 'System.IComparable'}},
    ...
}
```

`TYPES` lists every generated type, not only the ones JSON can name. This lets `kind` come from it for interfaces, abstract classes and enums too. `Polymorphic` still uses only the concrete, non-generic classes, as it does today. `RegistryWriter.Merge` already keeps the lines of classes a partial run (`--types`) did not generate, and it carries over unchanged. `DETAILS[...]['fields']` is described in Part 3.

At runtime one cached function puts it all together:

```python
from bhom_schema import type_info
info = type_info(Bar)            # or type_info("BH.oM.Structure.Elements.Bar")
info.clr_name, info.namespace, info.assembly, info.repo, info.kind, info.details
info.field_type("Start")         # the C# type of a field (Part 3)
```

It reads every index file once, the same way `registered_classes()` reads the registries today. The callers that read `__bhom__` move to it:

| File | Today | After |
|---|---|---|
| `_support/schema_model.py` | `__bhom__["clr_name"]` | `clr_name(cls)` |
| `_support/polymorphic.py` | `__bhom__["clr_name"]`, `implementers`, walks `bhom_schema/*/_registry.py` | `clr_name(cls)`, walks `bhom_schema/_index/*.py`, loads classes by the C# name |
| `_support/enums.py` | `__bhom__["renamed_members"]` | `type_info(cls).details` |
| `tables/sql.py` | `__bhom__["clr_name"]` | `clr_name(model)` |
| `tables/columns.py` | `__bhom__["kind"]` | `type_info(cls).kind` |
| `mapping/catalog.py` | `__bhom__["kind"]`, and `pkgutil.walk_packages` to find the classes | The classes and their kind from the type index; `pkgutil` cannot walk folders without `__init__.py` |

### A hand-written class (`py2cs`)

`py2cs` currently has to *infer* a marker for a class added by hand (`infer_marker` in `reader.py`). It guesses the namespace from the class's sibling files and from the assembly's namespace prefix. With namespace folders this gets simpler:

- **Namespace and C# name:** read from the file's path, with no guessing. `src/BH/oM/Structure/Elements/Truss.py` is `BH.oM.Structure.Elements.Truss`.
- **Assembly:** the assembly that owns the class's namespace, or the longest prefix of it. The generator refuses a namespace owned by two assemblies, so an existing namespace always has exactly one owner.
  - **A new namespace below an existing one** (`BH.oM.Structure.Elements.Trusses`) goes to the owner of the longest prefix (`Structure_oM`). The draft C# PR states the guess. If it is wrong, the reviewer moves the class to the right C# project. The Python does not change, so the alignment check still passes; the next generator run records the real assembly in the index.
  - **A namespace with no owned prefix** (a new `BH.oM.Foo`) cannot be guessed. The developer adds the PR label `assembly:<Assembly>`, for example `assembly:Structure_oM`.
    - The label applies to every class of the PR that has no guess, so classes for two new assemblies go in two PRs.
    - The workflows read it and pass it to `py2cs`.
    - Without it, `py2cs check` fails with a message naming the label to add, and no draft C# PR is raised.
    - The assembly must be one the index knows, in a repository listed in `Linked-PR-repositories.txt`; otherwise the check fails and says so.
  - A hand-written marker block would bring back what this plan removes, so it is not an option.
- **Repository:** the assembly's `REPO`.
- **Kind:** `infer_kind` already works it out from the bases.

The new class stays out of the index until the next generator run writes it there. `type_info` falls back to the same inference for any class that is not in the index.

## Part 3: plain Python field types, C# types by best match

The aim is that a Python user never sees a C# type, nor a C# type alias. The Python file says `list[Point]`, `int`, `Any`. The exact C# type is kept where only tooling reads it, and `py2cs` picks a C# type by best match.

### 1. The Python file holds only Python types

```python
Vertices: list[Point] = Field(...)
Timestamp: int
ObjectId: Any = Field(...)
```

The generator stops writing `ClrType(...)`. `Quantity` and `DisplayText` stay: they describe the data in Python terms (a length in metres, a label), not C#.

### 2. The exact C# type goes into the type index

The index gets an entry for each field whose C# type is not the default for its Python type. That is the same roughly 200 fields that have a marker today:

```python
DETAILS = {
    'BH.oM.Geometry.Polygon': {'fields': {'Vertices': 'System.Collections.Generic.IReadOnlyList<BH.oM.Geometry.Point>'}},
    'BH.oM.Diffing.DeltaPayload': {'fields': {'Timestamp': 'long'}},
}
```

A field that is not listed has the default C# type of its Python type. The defaults are `TypeMapper.DefaultClr`, mirrored by one Python table in `bhom_schema._support`.

### 3. `py2cs` picks the C# type

For each field, the first rule that applies wins:

| Case | C# type |
|---|---|
| Field exists in C# and its Python type hasn't changed | Leave the C# alone: keep `IReadOnlyList<Point>`, `long`, `IComparable` |
| Field exists, its Python type changed, and the old C# type fits the new Python type | Keep the C# collection type and change only what's inside: `list[int]`→`list[float]` turns `IReadOnlyList<int>` into `IReadOnlyList<double>` |
| Field implements an interface member or overrides a base property | That member's C# type, so the property still matches it (`csharp.py` already does this for interfaces) |
| New field, or the old C# type no longer fits | The basic C# type: `List<T>`, `Dictionary<K,V>`, `HashSet<T>`, `int`, `double`, `string`, `object` |

What counts as "fits" for each Python type:

| Python | C# types it can stand for |
|---|---|
| `list[T]` | `List`, `IList`, `IReadOnlyList`, `IEnumerable`, `ICollection`, `ReadOnlyCollection`, `T[]` and the other members of the `same_collections` list family |
| `list[list[T]]` | The above nested, and `T[,]` |
| `dict[K,V]` | `Dictionary`, `IDictionary`, `ReadOnlyDictionary`, `SortedDictionary` |
| `set[T]` | `HashSet`, `ISet`, `SortedSet` |
| `list[tuple[K, V]]` | `List<Tuple<K,V>>`, or a dictionary keyed by a class |
| `int` | `int`, `long`, `short`, `byte`, `uint` and the other C# integer types |
| `float` | `double`, `float` |
| `str` | `string`, `char` |
| `datetime` | `DateTime`, `DateTimeOffset` |
| `Any` | `object`, `IComparable`, `System.Type`, `Func<>`, and similar C# types with no Python equivalent |

The table is one Python module shared by `py2cs`, the tests and the runtime. `compare.same_collections` becomes the list, dictionary and set rows of that table.

The existing C# type comes from the type index, which is fast and works offline. The Roslyn patcher sees the real file when it applies the change.

### 4. What else changes

- **`diff.py`** compares Python types instead of C# type strings. A change is breaking when the Python type changes, which is what a Python user actually sees.
- **`align.py`** gets simpler. The generator's Python for `IReadOnlyList<Point>` is plain `list[Point]`, which matches what the user wrote, so the user never has to write the generator's `ClrType` text.
- **`reader.py`** gives each field the C# type from the index, or the default when the index has none. The manifest it builds therefore still carries exact C# types, and `py2cs verify` can still compare it with the C# manifest.
- **Runtime (`tables/columns.py`, `tables/rows.py`, `_support/key_value_pairs.py`)** reads a field's C# type from `type_info(model).field_type(name)` instead of the field's metadata. `column_type`, `clr_elements` and `keyed_fields` take the class and field name as well as the annotation.
- **Hand-written fields not yet in C#** get the default C# type at runtime too, so a table column matches what `py2cs` will write: a new `int` is an `INT` column, and C# `int`.

### 5. Decisions

These were agreed:

1. **Python cannot ask for a special C# type.** If a new field should be `long` or read-only, a C# reviewer changes it in the draft C# pull request; `py2cs` only drafts that pull request. After the merge, the generated Python is still `int`, so the alignment check still passes. The draft pull request's description says which fields were given a default type, so the reviewer knows where to look.
2. **Integer range is checked in Python.** A Python `int` has no size limit, but a new field becomes C# `int` (32-bit). `SchemaModel` checks every integer field, on construction and on assignment, against the range of its C# type from the index or the default: `int`, `long`, `short`, `byte`, `uint` and so on, including the elements of integer lists. The out-of-range error names the field and the C# range. The check list is built once per class and cached. `int` stays the default; making `long` the default would make most new BHoM fields wrong.
3. **Table columns can lag the C#.** If C# later changes a field to `long`, its column stays `INT` until the next generator run updates the index. The weekly generation keeps the gap short. Making the column wider in an existing Delta table stays a manual step, as it is today.
4. **Dictionaries keyed by a class come from the index.** In Python they are a list of `(key, value)` pairs. Only `DETAILS[...]['fields']` says that a C# `Dictionary` is behind such a list, and that decides whether the JSON uses BHoM's `k`/`v` arrays. A list of pairs a user adds in Python becomes `List<Tuple<K,V>>` in C#.
5. **Units stay in the file.** `Quantity` and `DisplayText` remain, because they say something about the data a Python user can use.

## Alternatives considered

| Option | Why not |
|---|---|
| Keep `__bhom__`, but only for the keys that cannot be worked out | Still a block in every file, and still a second copy of facts the path already gives |
| Class attributes (`__clr_name__ = ...`) or a decorator (`@bhom(assembly=...)`) | The same data in another form; the file is no cleaner |
| Ship the generator's `manifest.json` and read it at runtime | Large (descriptions, every property) and loaded as a whole. The index is the small part the runtime needs, in a form pyright checks |
| One index file for everything | A partial run, or a later extension wheel, would rewrite one shared file. One file per assembly mirrors one DLL per assembly |
| Keep the assembly folders, add `BH.oM...` aliases through an import hook | Two import paths for every class. Pyright and IDEs would not follow the hook |
| Rename only the top level (`BH/Structure_oM/...`) | Still not how C# names types; the namespace still has to be stored |
| C#-named type aliases in the file (`Vertices: IReadOnlyList[Point]`, `Timestamp: Int64`) | Python users would still have to know and choose C# types |
| Different Python types for different C# types (`Sequence` for read-only lists) | Several C# types share one Python type, and `int` against `long` cannot be told apart at all |

## What changes where

**Generator (C#, `.ci/generation`)**

- `Mapping/Naming.cs`, `PyRef`, `TypeRegistry`: a type's relative path becomes its namespace path (`BH/oM/Structure/Elements/Bar`), not `<Assembly>/<namespace below its root>`. Import aliases for clashing names keep the assembly (`Loadcase as Structure_oM_Loadcase`), which `PyRef.Assembly` now gives. Decided in Phase 2: building them from the namespace would rewrite the bodies of 133 files in the switch, and `migrate-layout` keeps them as they are.
- `Emission/PythonEmitter.cs`:
  - Drop `Marker` and the `ClrType` marker. Write `notes` as comments.
  - Imports point to `BH...`.
  - Keep `actualClrName`, the field's real C# type, for the index.
- `Emission/RegistryWriter.cs`: becomes the index writer (`_index/<Assembly>.py` with `REPO`, `TYPES`, `DETAILS` including `fields`), carrying over `Merge`.
- Write no `__init__.py` under `BH`. `OutputWriter` stops writing the empty `__init__.py` files it writes for each folder today.
- New checks, which fail the run: a namespace owned by more than one assembly, a class that clashes with a sub-namespace, a case-only clash, a keyword in a namespace part, a duplicate C# name.
- `Emission/OutputWriter.cs`:
  - The output root becomes `src`, written to `src/BH` and `src/bhom_schema/_index`.
  - It deletes only class files that the type index lists (a file the index does not list is hand-written), so `_support`, `tables` and `mapping` can never be removed.
  - `MissingAssemblyFolders` reads the index instead of markers. The class-removal automation looks at namespace folders.
- `ManifestWriter`: unchanged (it already records `relativePath`, `pythonModule`, `assembly`, `repo`, `kind` and `clrType`).

**Runtime (`src/bhom_schema`)**

- New `_support/type_info.py` (`clr_name`, `type_info`, `TypeInfo.field_type`), exported from `bhom_schema`.
- New `_support/clr_types.py`: the Python-to-C# defaults and the "fits" table of Part 3, plus integer ranges.
- `SchemaModel`: cached `clr_name`, and the integer range check.
- The callers listed in Part 2 and Part 3.
- `pyproject.toml`: `[tool.setuptools.packages.find]` already finds namespace packages by default (`namespaces = true`). Add `include = ["BH*", "bhom_schema*"]` so nothing else in `src` is packaged, and `exclude = ["*.__pycache__"]`. Check that the wheel contains `BH/oM/...`.

**`py2cs`**

- `reader.py`:
  - Path-based C# names, with C# types taken from the index or the defaults, in place of markers and `ClrType`.
  - `infer_marker` shrinks to the assembly lookup: the namespace owner, the longest prefix, or the `assembly:<Assembly>` label passed in by the workflow (`--assembly`).
  - The old-layout reader is kept for the rollout (Part 4).
- `csharp.py`, `plan.py`, `patch.py`: the best-match rules. The draft pull request's description lists the fields given a default type.
- `diff.py`, `compare.py`: compare Python types; `same_collections` comes from the shared table.
- `ci.py`, `resolve.py`: the repository check reads `type_info(...).repo`.

**Tests, fixtures, docs**

- Golden files under `.ci/unit-tests/golden` lose their markers and `ClrType`, and move to namespace folders. Add a golden `_index/FixtureAlpha_oM.py`.
- `.ci/unit-tests/python/support.py` makes the generated `src` the only `BH` on the path. Today it puts the generated package first on `bhom_schema.__path__`.
- New tests:
  - `clr_name` matches the manifest for every class.
  - Every index entry imports.
  - There is no `__init__.py` under `BH`, and every module under `BH` loads from the same root as `bhom_schema`.
  - The best-match rules, with a case for each row of the two tables.
  - The integer range check.
- User guides (`User-Guide-2-Extending-The-Schema.md` no longer mentions `ClrType`), `.github/PULL_REQUEST_TEMPLATE.md`, `.ci/databricks/genie-code/skills/bhom-mapping` (`schema_overview("bhom_schema.Structure_oM")`, `class: bhom_schema.DataSchema_oM...`), `Interface-Implementers.md`, `templates/NewClass.py`.

## Part 4: rolling it out safely

The 1,200 classes are on develop, and these workflows read `src/bhom_schema` directly:

| Workflow | How it depends on the layout | Danger in a careless switch |
|---|---|---|
| `python-schema-generation.yml` (Saturday 04:00 UTC, pushes to develop) | `--output src/bhom_schema`, `py2cs verify --package src/bhom_schema`, `git add src/bhom_schema` | An old generator writes the old tree back beside the new one, or the new tree is never staged |
| `alpha-release.yml` (on push to develop under `src/bhom_schema/**`, and daily 06:00) | `py2cs alpha-version`/`verify --package src/bhom_schema`, path filter | Merging the switch publishes an alpha at once. Later changes under `src/BH` would publish nothing, because the path filter misses them |
| `pr-checks.yml` | `git diff -- src/bhom_schema`, `py2cs check`/`align` with base and head roots | The base is the old layout and the head the new one, so a reader that knows one layout sees every class removed and added |
| `linked-csharp-pr.yml` and `.github/actions/linked-pr-context` | `py2cs repos`/`plan` on base and head roots, path filter | **The serious one:** "every class changed" would raise draft C# pull requests in every linked repository |
| `linked-csharp-pr-close.yml` | Path filter | Misses later Python PRs under `src/BH` |
| `release.yml` | `--output src/bhom_schema`, `py2cs notes --base-root <previous tag>`, `git add src/bhom_schema` | Release notes compare the new layout with an old-layout tag |

All three publishing workflows share the `develop-publishing` concurrency group, so they never run at the same time. They can still run while the switch is merged.

### Principles

- **One switch, in one merge commit.** The generator, runtime, `py2cs`, workflows, docs and the regenerated tree change together. Develop is never in a state where the code expects one layout and the files have the other, and a single `git revert` undoes it.
- **The switch is proved to change nothing.** It must not change any class, field, C# type, JSON or table column. CI checks that before merge.
- **`py2cs` reads both layouts during the transition.** Base roots from before the switch are old layout, so the workflows keep working across it.
- **Nothing else writes to develop while it happens.**

### Phase 0: preparation (several small PRs; output unchanged)

Each of these merges on its own. None of them changes the generated tree, so the workflows keep running as they are.

1. Runtime: `clr_name`, `type_info`, `clr_types`, the index reader, and the integer range check, with a fallback to today's markers and `ClrType`. Move all callers to them. Behaviour is unchanged, and tests show the two sources agree for all 1,200 classes.
2. Generator: write the type index next to today's output (additive), including `DETAILS[...]['fields']`. A test checks that the index and the markers agree on every class and field.
   The index of the committed classes is not generated locally, because a machine's installed assemblies can differ from develop. It arrives with the next run of `python-schema-generation.yml`; until then `type_info` reads the markers, and the test of the committed index is skipped.
3. `py2cs`:
   - The reader detects the layout of a root: `src/BH` with the index, or `src/bhom_schema/<Assembly>_oM` with markers. Both give the same manifest, keyed by C# name.
   - Add the best-match rules.
   - Add `py2cs migrate-layout <root>`: a deterministic conversion of an old-layout tree to the new one (move files, rewrite imports, drop markers and `ClrType`). It is used to check the switch, and by anyone who has to rebase an open Python PR across it.
   - Done this way:
     - The best-match table lives in `bhom_schema/_support/clr_types.py`, which now uses only the standard library. `py2cs` loads that file by its path, because the linked-PR workflow runs it on a bare Python. The table follows the generator's `TypeMapper`, so a Python list also stands for a set of unhashable items and for `FragmentSet`. The same matching applies to a `ClrType` marker in today's layout.
     - The reader takes either `src`, `src/bhom_schema` or `src/BH`. A `BH` folder next to `bhom_schema` means the namespace layout, so the workflows can keep passing `src/bhom_schema`. `read_package` takes the assembly from the PR label as `default_assembly`; Phase 0.6 passes it in.
     - `migrate-layout` writes the type index from the markers, in the same text as the generator. A marker's `notes` also become comments above the class. The blank line after the marker goes with it, and an interface left with no body gets `pass`.
     - Checked on the fixture, spike and committed packages: each migrated tree reads back as the same manifest, imports, and passes pyright in strict mode. Its index is byte for byte the one the generator writes.
4. Workflows: give every command a package root that can be either layout. Add `src/BH/**` and `src/bhom_schema/_index/**` to the path filters. They match nothing yet, so this is harmless.
   - Done this way:
     - The workflows keep passing `src/bhom_schema`. `py2cs` works out the layout from it: a `BH` folder beside it means the namespace layout.
     - `verify` and `verify --skip-failing` import the class modules of either layout. In the namespace layout, a skipped class is removed from the type index only, since there are no registries.
     - `alpha-version` finds `bhom_schema/_version.py` from either root.
     - The path filters (linked-PR, close, alpha) list `src/BH/**`. `src/bhom_schema/**` already covers the index.
     - The change checks in `pr-checks.yml` diff `src/bhom_schema` and `src/BH`.
     - The generation and release commits stage `src` as a whole (`git add --all -- src`), so new files under `src/BH` and deleted assembly folders are committed too.
5. A guard in `linked-csharp-pr.yml`: when the C#-name manifests of base and head are equal, raise nothing. Also skip the run when the PR has the label `layout-migration`. Both are tested with `MockGitHub` in `py2cs`.
   - Done this way: both guards are in `py2cs repos`, which the shared action `linked-pr-context` runs for both linked-PR workflows.
     - When base and head describe the same C# (`same_csharp`: the same classes, bases, fields and members, wherever the files are), it names no repository.
     - It also names none when `--labels` holds `layout-migration`. The action passes the pull request's labels.
     - With no repository named, the workflow neither raises nor closes a draft, and a note on the run says why.
6. The `assembly:<Assembly>` label:
   - `pr-checks.yml` reads it from the PR and passes it to `py2cs check`. `.github/actions/linked-pr-context` does the same for `py2cs repos` and `py2cs plan` in `linked-csharp-pr.yml`.
   - `linked-csharp-pr.yml` also runs on the PR `labeled` and `unlabeled` events, so adding the label re-plans without a new commit.
   - A small script creates one label per assembly from the type index (`gh label create`, run by a maintainer), and the generation workflow reports assemblies with no label.
   - Done this way:
     - `py2cs check`, `repos` and `plan` take `--labels`, the PR's labels comma-separated. An `assembly:<Assembly>` label places a class in a namespace no assembly owns. Two such labels are an error.
     - With `--allowed-repos`, `check` also fails when the label's assembly belongs to a repository not in `Linked-PR-repositories.txt`. `pr-checks.yml` passes the base's list.
     - After adding the label, a PR re-runs `pr-checks.yml` by hand, as it already does after a C# merge. `linked-csharp-pr.yml` re-runs by itself on `labeled` and `unlabeled`.
     - The small script is a `py2cs` command: `py2cs assembly-labels --root src/bhom_schema` lists the missing labels, and `--create` makes them with `gh`. The generation workflow runs it without `--create` and puts the missing labels in its run summary. That step never fails the run.

### Phase 1: freeze (the day of the switch)

1. List the open Python PRs that touch `src/bhom_schema` (`gh pr list`). Merge them first, or agree that they will rebase with `py2cs migrate-layout` after the switch.
2. Disable the scheduled workflows that write to develop until the switch is merged and checked:

   ```powershell
   gh workflow disable python-schema-generation.yml
   ```

   ```powershell
   gh workflow disable alpha-release.yml
   ```

3. Tell the users which alpha will change the imports.

### Phase 2: the switch PR

The branch is cut from develop after Phase 0. It has the label `layout-migration` and holds two commits, merged with a merge commit and not squashed:

1. **A pure move:** `git mv` of every generated file to its namespace folder, with contents unchanged. Git then records each move as a rename at 100% similarity, so `git log --follow` and `git blame` still reach the history from before the switch. A squash would merge the move with the edits, and small files whose contents changed would lose their history.
2. **The regenerated tree and everything that reads it:**
   - The output of the new generator: no markers, no `ClrType`, `BH` imports, `_index`.
   - The per-folder `_registry.py` and empty `__init__.py` files deleted.
   - The workflows: `--output src`, `git add src/BH src/bhom_schema/_index`, and the path filters without the old folders.
   - The guides, the PR template and the Genie Code skill.

Checks on the PR; all must pass before merge:

| Check | What it proves |
|---|---|
| The new generator, run in CI from the C# develop branches, gives exactly the files of the PR (byte-equal) | The tree is what the scheduled job will write, so the first Saturday after the switch is a no-op |
| `py2cs migrate-layout` applied to the base tree gives the same files | The move and the generator agree |
| `py2cs diff` between base (old layout) and head (new layout) is empty: same classes, fields, defaults and exact C# types | Nothing about the model changed; the C# PR guard will raise nothing |
| JSON written by the base package and by the head package is identical for every fixture | `_t`, `k`/`v` pairs and enums are unchanged |
| `tables.sql` DDL is identical for every class between base and head | `BIGINT`, `FLOAT`, element types and `bhom.type` come out the same from the index as they did from `ClrType` |
| `py2cs verify` against the C# manifest; pytest; pyright | Every module imports, and the Python reads back as the C# says |
| `python -m build`, then a clean virtual environment with the wheel: `from BH.oM.Structure.Elements.Bar import Bar`, a `Bar` JSON round trip, `schema_overview()` | The wheel ships `BH` and `bhom_schema/_index` |
| A `linked-csharp-pr.yml` dry run (`workflow_dispatch`, `dry_run: true`) for the PR | It plans no C# change |

### Phase 3: after the merge (done)

1. The merge is a push to develop under the new paths, so `alpha-release.yml` would publish an alpha. Keep it disabled until checks 2 and 3 pass, then run it by hand (`dry_run: false`). That alpha is the first with the new imports; its notes say so and show the old and new import side by side.
2. Run `python-schema-generation.yml` by hand with `dry_run: true`, then for real. It must report "No changes: the Python already matches the C#."
3. Install the alpha in a Spark notebook and run the guide's flat-table-to-gold example and the `bhom-mapping` skill.
4. Re-enable the scheduled workflows:

   ```powershell
   gh workflow enable python-schema-generation.yml
   ```

   ```powershell
   gh workflow enable alpha-release.yml
   ```

5. Open Python PRs rebase with `py2cs migrate-layout` (the command was removed in the clean-up).

### Rollback

Disable the scheduled workflows again and `git revert -m 1 <merge commit>`. Because the switch is one merge commit, this restores the old tree and the old workflows together. Notebooks can pin the previous alpha (`pip install "bhom-schema==<previous alpha>"`) until the fix is in. Existing Delta tables are untouched either way: their `bhom.type` property and `_t` values are C# names, which do not change.

### Clean-up (done)

Done after Phase 3, when no release tag existed (`release.yml` compares a release with the previous `v*.0` tag, and there is none), so no tree in the old layout could be a base:

- The `__bhom__` marker and `ClrType` fallbacks are gone from `type_info`, `polymorphic` and the field readers. `ClrType` stays only as the carrier that hands the C# type from the index to the table helpers; it is never written in a class file.
- The old-layout reader, `py2cs migrate-layout` and the `layout-migration` label are gone, with the old-layout fixture and their tests.
- The generator no longer lists or deletes `bhom_schema/<Assembly>_oM` folders, and `schema_overview` no longer reads `bhom_schema.<Assembly>` names.
- An import shim for `bhom_schema.<Assembly>_oM...` paths was not added.
- A class file starts with the BHoM license block as comments, with no years, and no `# Generated by` line. The generator and `py2cs verify --skip-failing` treat a class file as generated when the type index lists it; a file the index does not list is hand-written and is never deleted.

## Decided

- **Import form:** only `from BH.oM.Structure.Elements.Bar import Bar`, with no `__init__.py` under `BH` (Part 1).
- **Namespace packages:** `BH`, `BH.oM` and every folder below them stay PEP 420 namespace packages, open to other wheels. The test and `py2cs verify` check that guard against two merged copies (Part 1).
- **pythonnet:** no host runs it in the same process as this package.
- **Assembly of a class `py2cs` cannot place:** given by the PR label `assembly:<Assembly>`, not by a command-line option, because the workflows are where it is needed (Part 2, Phase 0.6).
- **Field types:** plain Python types, C# types by best match, and the five decisions in Part 3.

## Steps

1. Phase 0.1: runtime `clr_name`, `type_info`, `clr_types` and the integer range check, with the marker fallback; move the callers.
2. Phase 0.2: generator writes the type index, including field C# types.
3. Phase 0.3: `py2cs` reads both layouts; best-match rules; `migrate-layout`.
4. Phase 0.4 to 0.6: workflow roots and path filters; the C# PR guard; the `assembly:<Assembly>` label.
5. Phase 1: freeze.
6. Phase 2: generator namespace layout, no markers, no `ClrType`, no `__init__.py` under `BH`, clash checks; the two-commit switch PR with its checks.
7. Phase 3: alpha, generation no-op, notebook check, re-enable schedules.
8. Test build, at the end of every phase that changes code:
   - `dotnet build .ci/generation/PythonSchemaGeneration.sln -c Release` and `dotnet test .ci/generation/PythonSchemaGeneration.sln -c Release`
   - `pytest` and `pyright`
   - `python -m build`, then install the wheel in a clean virtual environment and run `from BH.oM.Structure.Elements.Bar import Bar`, a JSON round trip of a `Bar` with an interface field, and `bhom_schema.mapping.schema_overview()`
