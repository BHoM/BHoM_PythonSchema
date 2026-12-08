# Proposal: BHoM_PythonSchema, the Python version of the BHoM object model

Contents: [1. Summary](#1-summary) · [2. Why Databricks users need it](#2-why-databricks-users-need-it) ·
[3. How it relates to BHoM_JSONSchema](#3-how-it-relates-to-bhom_jsonschema-and-jsonschema_toolkit) ·
[4. How the C# becomes Python](#4-how-the-c-becomes-python) · [5. How Databricks users use it](#5-how-databricks-users-use-it) ·
[6. Python users proposing C# changes](#6-python-users-proposing-c-changes) · [7. Automation](#7-automation) ·
[8. Evidence that it works](#8-evidence-that-it-works) · [9. Risks and open questions](#9-risks-and-open-questions)

## 1. Summary

**BHoM_PythonSchema** generates a Python package, `bhom-schema`, from the compiled BHoM oM assemblies. It is the Python sibling of BHoM_JSONSchema:

| | BHoM_JSONSchema | BHoM_PythonSchema |
|---|---|---|
| Produces | One `.json` JSON Schema file per oM type | One `.py` Python class per oM type |
| Read from | The compiled oM assemblies, by reflection | The same |
| Folder layout | `Geometry_oM/Line.json` | `Geometry_oM/Line.py` (same rule, same BHoM helper) |
| Purpose | **Validate** BHoM JSON produced outside C# | **Create, validate, read and write** BHoM objects in Python, and turn data tables into BHoM tables |
| Users | Anyone with a JSON validator | Python users, mainly on **Databricks** |

The package is used today on Databricks to turn engineers' flat data tables into "gold" tables that follow the BHoM schema (section 5).

**What exists today**, all on `develop`:

- **Every oM class of BHoM/BHoM** is converted: **1,150 of 1,150 classes** from 31 assemblies (`Geometry_oM`, `Structure_oM`,
  `Environment_oM`...), plus two smaller repositories (CSharpSchema_Test, DataSchema_Toolkit): **1,201 classes in total**.
- A **weekly workflow** rebuilds the C# and regenerates the Python, like BHoM_JSONSchema's.
- Releases follow the BHoM version: `bhom-schema` 10.0 holds the classes of BHoM 10.0.
- A **reverse path**: a Python user can propose a change in Python, and a **draft C# pull request** is raised for a C# developer to review.
  The C# stays the source of truth. This path is switched on only for repositories that opt in. **BHoM/BHoM is not one of them yet at this stage.**

## 2. Why Databricks users need it

More and more BHoM data work happens on **Databricks**, a data platform where engineers and data people work in **notebooks** (pages of
Python cells run on a cluster) over large tables. Revit models, for example, are extracted to Parquet files and analysed there. These
users write **Python**. They cannot reference `BHoM.dll` and they do not build C#.

Before this repository, they had three options, and none was good:

| Option | Problem |
|---|---|
| Ignore BHoM and name things freely | Every notebook invents its own column names, units and values, so tables cannot be joined or reused |
| Read the C# source on GitHub and copy by hand | Slow, error-prone, and it drifts as soon as the C# changes |
| Use BHoM_JSONSchema | Good for checking a JSON document. But a JSON Schema is not a class: you cannot create a `Bar`, get its defaults, look up its unit, or build a table from it. [Existing-Tools-Evaluation.md](research/Existing-Tools-Evaluation.md) explains why generating Python from the JSON Schemas loses too much |

`bhom-schema` gives them real classes. In C# terms: a **Pydantic** class (the Python library the package uses) is like a C# oM class whose
property types and constraints are checked every time an object is created or assigned. That matters on Databricks, where data comes from
tables and is often wrong. On top of the generated classes, the `bhom-schema` package has hand-written tools for Databricks (section 5): find a class,
check a table, map its columns, write BHoM tables.

## 3. How it relates to BHoM_JSONSchema and JSONSchema_Toolkit

The design follows BHoM_JSONSchema wherever it could:

| Topic | BHoM_JSONSchema | BHoM_PythonSchema |
|---|---|---|
| Input | Compiled assemblies in `%ProgramData%\BHoM\Assemblies` | The same |
| Which assemblies | `IsOmAssembly()` and `IsInOrg(config)` from `BH.Engine.JsonSchema` | Calls the same `BH.Engine.JsonSchema.Query.IsInOrg` |
| Where each type goes | `RelativeSchemaId(type)` | Calls the same `RelativeSchemaId`, so `Geometry_oM/Line.json` and `Geometry_oM/Line.py` line up |
| Which repositories are built | `Included-repositories.txt`, built in the order given by each repository's `dependencies.txt` | The same files and the same build order |
| When | Weekly workflow, Saturday 1 AM UTC | Weekly workflow, Saturday 4 AM UTC |
| JSON format | `_t` type discriminator, optional `_bhomVersion`, enums by name | Python writes and reads exactly this JSON (section 5.2) |
| Releases | By hand, a `vX.Y` branch per BHoM version | The same: branch `vX.Y`, tag `vX.Y.0`, a GitHub Release |

So **JSONSchema_Toolkit is a build dependency** of BHoM_PythonSchema. Its query methods decide which assemblies and types are in, and where
they go. If those rules change in the toolkit, both repositories follow.

## 4. How the C# becomes Python

### 4.1 The generator

The generator lives in [.ci/generation](../.ci/generation). It is a .NET 8 C# console app, structured much like
`.ci/Generation/SchemaGeneration` in BHoM_JSONSchema:

```
 compiled oM dlls ──► load (IsInOrg, IsOmAssembly) ──► extract types by reflection ──► map each .NET type to a Python type
                       ──► write one .py per type ──► check for import cycles ──► report + warning baseline
```

```powershell
dotnet PythonSchemaGeneration.dll --output src/bhom_schema --repos BHoM/BHoM,BHoM/DataSchema_Toolkit --baseline-warnings warnings-baseline.txt
```

`--repos` converts only the assemblies whose `AssemblyDescription` points at those repositories, plus what they depend on. The weekly run
passes the list in `Converted-repositories.txt`.

### 4.2 One class, side by side

The C# class `BH.oM.Geometry.Line` becomes `src/bhom_schema/Geometry_oM/Line.py`:

```python
# Generated by BHoM_PythonSchema from the C# oM type BH.oM.Geometry.Line. Do not edit by hand.

class Line(SchemaModel, ICurve):
    """A straight segment in space defining the shortest distance between two points in three-dimensional Euclidean geometry. ..."""
    __bhom__: ClassVar[dict[str, Any]] = {
        'clr_name': 'BH.oM.Geometry.Line',
        'assembly': 'Geometry_oM',
        'namespace': 'BH.oM.Geometry',
        'repo': 'BHoM/BHoM',
        'kind': 'class',
    }

    Start: Point = Field(default_factory=lambda: Point())
    End: Point = Field(default_factory=lambda: Point())
    Infinite: bool = Field(default=False, description='Defines the Line as a ray of infinite extents in both directions')
```

Read in C# terms:

| Python | C# meaning |
|---|---|
| `class Line(SchemaModel, ICurve)` | `public class Line : ICurve`. `SchemaModel` is the hand-written base that handles BHoM JSON (`_t`, enums, interface fields) |
| The `"""..."""` docstring | The class `[Description]` |
| `__bhom__` | Static metadata: the C# full name, assembly, namespace and **repository** of the type. It is how a Python change finds its C# file to automatically open a PR in the right C# repo. |
| `Start: Point = Field(default_factory=lambda: Point())` | `public virtual Point Start { get; set; } = new Point();` |
| `Field(description=...)` | The property `[Description]` |

A property with a quantity keeps its unit. For example, from `BH.oM.Structure.Elements.Bar`:

```python
OrientationAngle: Annotated[float, Quantity('Angle', 'rad')] = Field(default=0.0, description='Controls the local axis orientation ...')
```

`Annotated[float, Quantity('Angle', 'rad')]` is a `double` with the `[Angle]` attribute of Quantities_oM. `[DisplayText]` and other markers
are kept the same way.

### 4.3 How .NET types are mapped

| C# | Python |
|---|---|
| `string`, `bool`, `int`, `long`, `double`, `decimal` | `str`, `bool`, `int`, `float`, `Decimal`. `long` and similar keep their exact C# type in a `ClrType` marker |
| `Guid`, `DateTime`, `TimeSpan` | `UUID`, `datetime`, `timedelta` |
| `List<T>`, `HashSet<T>`, `Dictionary<K,V>`, arrays | `list[T]`, `set[T]`, `dict[K, V]` |
| `ReadOnlyCollection<T>`, `ReadOnlyDictionary<K,V>` and similar bases | The Python equivalent, with the exact C# base kept in `__bhom__` so it can be drafted back |
| Nullable `T?`, reference types that can be `null` | `T \| None` |
| `enum` (and `[Flags]`) | A Python enum with the same member names. `None` is spelt `None_`, because `None` is a Python keyword, and is still written `"None"` in JSON |
| `interface IFoo` | An abstract class. A field typed `IFoo` accepts any implementer; in JSON it loads the class named by `_t` |
| Generic `BHoMGroup<T>` | A generic Python class |
| A .NET type with no Python equivalent (for example `System.IComparable` or `System.Type`) | `Any`, with the C# type kept in a `ClrType` marker |
| Methods, extension methods, Engine code | Not converted. The oM has no logic, and the Python has none either |

### 4.4 When the generator cannot do something

Every compromise the generator makes is a **warning** in its report. Each warning is reduced to a "kind" with the names and numbers taken
out, for example `default value <n> is not a member of enum <type>, field is required`. The known kinds are listed in
[warnings-baseline.txt](../.ci/generation/warnings-baseline.txt). Today there are seven. **A new kind fails the weekly run.** That
usually means a C# change the generator does not handle yet: someone reviews it, fixes the generator or accepts the kind.

What the warnings cover today, for all of BHoM/BHoM:

| Kind | Count | Effect |
|---|---|---|
| A .NET type with no Python equivalent | 94 | Mapped to `Any`, with the C# type kept |
| A C# default that cannot be written in Python (for example an enum default of `0` that is not a member) | 10 | The field is required in Python |
| A default collection holding complex items | 6 | An empty collection is used |
| Others (generic constraints, a base type that is not oM) | 6 | Logged |

**A class that cannot be converted at all is skipped**, with every class that uses it, and the report says why. The run still writes
everything else. Today nothing in BHoM/BHoM is skipped. A second safety net does the same after generation: a generated module that fails to
import is deleted with the modules that import it, and listed. Hand-written files are never deleted.

### 4.5 How interfaces find their implementers

To load an interface-typed property from JSON, Python must know which classes implement the interface, and in which file each one is. `_t`
names the class, and only that one file is imported. In C#, the serialiser finds the type by name in the loaded assemblies. Python has
nothing to search until a module is imported, and importing all 1,201 modules takes about 11 s.

The generator writes this information as text. Each assembly folder gets a `_registry.py` with one line per class: its C# name (the `_t`
value), its file, and the interfaces and abstract classes it implements. For example, from
[Geometry_oM/_registry.py](../src/bhom_schema/Geometry_oM/_registry.py):

```python
'BH.oM.Geometry.Line': ('Geometry_oM.Line', ('BH.oM.Base.IObject', 'BH.oM.Dimensional.IElement', 'BH.oM.Dimensional.IElement1D', 'BH.oM.Geometry.ICurve', 'BH.oM.Geometry.IGeometry')),
```

An interface therefore accepts the same classes as in BHoM_JSONSchema, where each interface schema lists its implementers as the allowed
values of `_t`. That is why `IObject.json` is 646 KB.

We weighed six options:
- a union type of all implementers;
- an `isinstance` check only;
- a registry filled as classes are imported;
- importing the whole package;
- a list of implementers written into each interface (the first design);
- one generated registry per folder (now).

Only the last two met every requirement: loading JSON, importing only what is used, no import cycles, the same result whatever was imported
before, and the same `_t` values as BHoM_JSONSchema. We first wrote the lists into the interfaces. `IBHoMObject.py` then carried 528 entries,
and adding one class changed every interface above it. Since 2026-12-07 the registries hold the same information once per class, and
`IBHoMObject.py` is 20 lines. A check over all 189 interfaces confirmed that each one accepts exactly the same classes as before.

The options, their pros and cons, and how the registry works are in [Interface-Implementers.md](Interface-Implementers.md).

### 4.6 Why an interface's properties are kept as text

`BHoMObject` declares `Name`, `Tags` and its other properties as Python fields. `IBHoMObject` declares the same properties in C#, but in
Python they are only listed in its `__bhom__` marker, with their C# types and descriptions. This is deliberate:

- **A C# interface property stores nothing; a Python annotation is a stored field.** Pydantic would give the interface's properties to
  every class that implements it, as fields. A class that computes the property, or implements it explicitly, would gain a field that C#
  never writes to JSON, so the JSON and the JSON Schema would no longer match BHoM_JSONSchema.
- **The interface would decide the fields' order and types**, instead of the C# class.
- **Interfaces would have to import the types of their properties**, which creates import cycles. Today those types are generated
  without being imported.
- **The marker keeps what Python would lose:** the exact C# type (`System.Guid`, `HashSet<string>`) and the description, which the
  Python → C# drafter uses to write the interface back as `{ get; }` properties.

The cost is static type checking only: Pyright does not know that a value typed `IBHoMObject` has a `Name`. At run time the value is
always a real class, so it works. Declaring the properties for type checkers only is possible and is described, untested, in
[Interface-Implementers.md, section 7](Interface-Implementers.md#7-why-an-interfaces-own-properties-are-in-__bhom__-too).

## 5. How Databricks users use it

The user guides go into detail:
[User guide 1](User-Guide-1-From-Flat-Tables-To-Gold.md) covers daily use, and [User guide 2](User-Guide-2-Extending-The-Schema.md)
covers proposing a new class or property.

### 5.1 Install

In a Databricks notebook, one cell installs the package from the package index (like a NuGet restore), and the next restarts Python:

```python
%pip install --upgrade --pre --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ "bhom-schema[mapping]"
```

```python
dbutils.library.restartPython()
```

`--pre` gets the latest build of `develop`, which is published as an alpha within minutes of every change. Without it, users get the
latest release, `10.0.0` for BHoM 10.0.

### 5.2 Use the classes directly

```python
from bhom_schema.Geometry_oM.Point import Point
from bhom_schema.Geometry_oM.Line import Line

line = Line(Start=Point(X=0, Y=0, Z=0), End=Point(X=5, Y=0, Z=0))
text = line.model_dump_json()           # BHoM JSON: {"_t": "BH.oM.Geometry.Line", "Start": {...}, ...}
Line.model_validate_json(text)          # read it back; wrong types or unknown enum values are refused
```

JSON written here can be read by BHoM in C#, and the other way round. In Databricks, that also means BHoM objects can be stored in tables.

### 5.3 Bronze, silver, gold: the main workflow

Databricks teams organise data in three layers. BHoM becomes the contract of the last one:

```mermaid
flowchart LR
    B[("Bronze<br/>Revit data as extracted<br/>(Parquet files)")] --> S[("Silver<br/>the engineer's flat table,<br/>any column names")]
    S --> M{{"Mapping file<br/>(YAML, one per silver table)"}}
    M --> G[("Gold<br/>one table per BHoM class:<br/>Project, Building, Storey, Beam")]
    G --> P["Dashboards, production code,<br/>other teams"]
    GC(["Genie Code<br/>(Databricks AI assistant)<br/>proposes and explains"]) -.-> M
    U(["Engineer<br/>approves every change"]) -.-> M
```

- **Silver** is free: engineers name their columns however they like while they explore.
- A **mapping file** says which silver column is which property of which BHoM class, in which unit, and which text values are which enum
  members. Example: `typical_level_gap` in mm is `Storey.TypicalHeight` in metres; `"Steel - hot rolled"` is
  `StructuralMaterial.SteelHotRolled`.
- **Gold** tables are written by the package from silver and the mapping: one table per BHoM class, with BHoM property names, BHoM units,
  column comments taken from the C# descriptions, and constraints that allow only the enum members. **Every row is validated by the
  generated class first**, so nothing that BHoM would reject reaches gold. Rows are linked by `BHoM_Guid` (child to parent, up to the
  `Project`).

The package does the deterministic work. **Genie Code** is the AI assistant built into Databricks notebooks, and it does the judgement:
which column means which property, which text means which enum member. We publish a Genie Code **skill**, a packaged set of instructions,
in [databricks/genie-code](../databricks/genie-code). It uses three commands:

| The engineer types | What happens |
|---|---|
| `@bhom-mapping check my_catalog.my_schema.elements_flat` | Says whether the table is aligned with BHoM, in a few lines |
| `@bhom-mapping map my_catalog.my_schema.elements_flat` | Proposes the mapping, asks when unsure, shows a diff, and saves only after approval |
| `@bhom-mapping write gold my_catalog.my_schema.elements_flat` | Validates every row and writes the gold tables, or refuses and explains why |

This is why the C# descriptions matter so much here. Genie Code chooses a property by reading its `[Description]`, its unit and its enum
members, so **a well-described C# class is directly usable by an AI assistant**. For example, `DataSchema_oM.Storey.TypicalHeight` has a
description that explains how it is derived, its edge cases and its aliases ("slab-to-slab height, floor-to-floor height").

## 6. Python users proposing C# changes

Sometimes a column has no home in BHoM. The Python user would add a property, but they do not write C#. The repository lets them propose it in
Python, while **the C# stays the source of truth**:

```mermaid
flowchart TD
    A["Engineer adds a property in Python<br/>and opens a Python pull request"] --> B["Workflow drafts the C# change<br/>and opens a DRAFT pull request<br/>in the repository that owns the class"]
    B --> C["A C# developer reviews, changes,<br/>builds and merges it, as usual"]
    C --> D["Alignment check: the Python generated<br/>from the merged C# must equal the Python PR"]
    D --> E["Python PR merged; the package<br/>is republished automatically"]
    B -. "C# PR closed unmerged" .-> F["Python PR closed too;<br/>the next weekly run would undo it anyway"]
```

What a C# reviewer should know:

- The C# pull request is a **draft**, with a report of what changed, and **breaking changes** (a property removed, renamed or retyped, an
  enum member removed or renumbered, a class removed, a base removed) in their own section with a `breaking-change` label. The reviewer
  decides, and adds a Versioning upgrade if needed. Nothing is merged automatically.
- Existing C# files are changed **member by member** by a small Roslyn-based patcher. Only the properties that changed are touched, and
  formatting, comments and attributes elsewhere are kept. A new class is written in the BHoM style, with `[Description]` attributes and
  quantity attributes.
- The Python pull request **cannot be merged before** the C# one: the alignment check fails until the merged C# produces the same Python.
- It only happens in repositories listed in [Linked-PR-repositories.txt](../Linked-PR-repositories.txt), and only through a GitHub App
  installed on those repositories. Today the list holds CSharpSchema_Test (made for testing) and DataSchema_Toolkit.
  **BHoM/BHoM is converted but is not listed**: a Python change to a BHoM/BHoM class raises nothing, and the run asks for the C# change to be
  made by hand in BHoM/BHoM. Once this solution is approved, we will add BHoM/BHoM to `Linked-PR-repositories.txt`.
- A test drafts C# from all 1,201 generated Python classes, compiles it with Roslyn, and reflects it back through the generator: **0 compile
  errors**. So the Python to C# direction is checked on the real oM, not only on test classes.

## 7. Automation

All of it is GitHub Actions in this repository. [Workflows.md](Workflows.md) describes each workflow in full.

| Workflow | When | What it does |
|---|---|---|
| Python schema generation | Saturday 4 AM UTC, and by hand | Clones and builds `Included-repositories.txt` in dependency order, generates Python objects, checks (imports generated Python classes, comparison with the C#, Pyright type checker, updates the warning baseline), commits to `develop` |
| PR checks | Every pull request | Builds, then runs the NUnit, pytest and type-checker tests. For a Python change, also checks the rules and the alignment with the merged C# |
| Linked C# PR | A pull request that changes the Python | Raises or updates the draft C# pull request |
| Alpha release | Each change to `develop`, and daily | Publishes `10.0.0aYYMMDDHHmm` to the package index, which Databricks users get with `--pre` |
| Beta Release | By hand | Branch `v10.0`, tag `v10.0.0`, GitHub Release with release notes listing breaking changes, publishes `10.0.0` |

The C# repositories are only cloned and built **read only**: no workflow pushes to them. The only exception is the draft pull requests of
section 6, in the opted-in repositories.

## 8. Evidence that it works

Measured on BHoM `develop` on 2026-12-04:

| Check | Result |
|---|---|
| Classes converted from BHoM/BHoM | 1,150 of 1,150, from 31 assemblies, 0 skipped, in about 16 s |
| Classes in the package | 1,201 (BHoM/BHoM, CSharpSchema_Test, DataSchema_Toolkit) |
| Every module imports | Yes, 0 failures |
| Python read back without running it, compared with the C# metadata (names, bases, properties, types, defaults, enum members) | 0 differences |
| Pyright, the strictest Python type checker, in strict mode | 0 errors, about 9 s |
| Type list against BHoM_JSONSchema | Equal, apart from the attribute classes (left out on purpose) and one class newer than the last JSON generation |
| Python to C# round trip on all classes | Drafts compile with Roslyn, 0 errors, and reflect back to the same types |
| JSON compared against the published BHoM_JSONSchema schemas | Valid |
| Test suite | 107 NUnit tests and over 400 pytest tests, run on every pull request |
| Size of the package | Under 3 MB |

[Converting-BHoM-Repository-Plan.md](research/Converting-BHoM-Repository-Plan.md) has the details of the conversion of BHoM/BHoM, with every fix it
needed.

## 9. Risks and open questions

| Topic | Risk or question | Current answer, open to discussion |
|---|---|---|
| Where the package is published | Today on **TestPyPI**, the Python equivalent of a test NuGet feed | Move to **PyPI**, or to a private feed, once approved. The name `bhom-schema` is to be confirmed |
| Dependency on JSONSchema_Toolkit | The generator calls `IsInOrg` and `RelativeSchemaId` | Keeps the two repositories consistent. A change to those methods affects both, which we think is right |
| Other toolkits' oMs | Only three repositories are converted today | Adding one is one line in two text files. Its owner decides whether it also gets linked pull requests (a third file) |
| Versioning | Old Python data after a breaking C# change | Releases follow BHoM versions, and breaking changes are listed. Python has no equivalent of Versioning_Toolkit yet: an upgrade of old JSON goes through C# BHoM |
| Interface properties in Python | A value typed with an interface, such as `IBHoMObject`, has no properties for Pyright, because they are kept in `__bhom__` (section 4.6) | Accepted for now: it works at run time. Declaring them for type checkers only is to be tried |
| Attribute classes | Not converted | They describe C# code, not data. The same rule as for any non-data type |
| The 94 `Any` types | Some properties are not type-checked in Python | They are .NET types like `IComparable` or `System.Type` that have no meaning in a data table. The C# type is kept in the metadata |
