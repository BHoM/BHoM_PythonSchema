# How interfaces find their implementers

**Question:** in C#, a property typed with an interface, such as `ICurve`, can hold any class that implements it. How does the Python
package know which classes those are, so that it can load such a property from BHoM JSON?

**Short answer:**
- The generator writes a type index, `bhom_schema/_index`, with one module per assembly and one line per type: its C# name (the `_t`
  value), its kind, and the interfaces and abstract classes it implements. The file of a class is its C# name (`BH/oM/Geometry/Line.py`).
  The lines are text: reading them imports nothing.
- When a JSON value arrives for an interface-typed property, Python reads its `_t`, finds that class's line, checks that the class
  implements the interface, and imports that one file.
- We compared six ways of doing this (section 3). This one loads every BHoM JSON value, imports only what is used, cannot create import
  cycles, gives the same answer whatever was imported before, accepts the same `_t` values as BHoM_JSONSchema, and changes one line when
  a class is added.

Section 5 answers a related question: why an interface's own properties are kept in the type index rather than written as fields.

## 1. The problem

In C#, a property can be typed with an interface:

```csharp
public class Edge : BHoMObject { public virtual ICurve Curve { get; set; } }   // a Line, an Arc, a Polyline...
```

When BHoM serialises an `Edge`, the curve is written with `"_t": "BH.oM.Geometry.Line"`. When it reads it back, it finds the type by name in
the BHoM assemblies, so it knows to build a `Line`.

Python has to do the same thing, but two differences make it harder:

1. **Python has no "loaded assemblies" to search.** A class exists only once its module (its `.py` file) has been imported. Nothing can find
   `BH.oM.Geometry.Line` from its name alone, unless something says which file it is in.
2. **Importing is not free.** Importing one class imports everything it refers to. On a laptop, `import Bar` takes about 2.4 s, and importing
   all 1,201 modules takes about 11 s. That would run every time a Databricks user restarts Python.

So Python needs, for each interface, the list of classes that implement it and the file each one is in, without importing them.

```mermaid
flowchart LR
    J["JSON value of Edge.Curve<br/>_t = BH.oM.Geometry.Line"] --> Q{{"Which classes implement ICurve,<br/>and in which file is Line?"}}
    Q --> L["Import BH/oM/Geometry/Line.py only<br/>and build a Line"]
```

## 2. What a solution must do

| # | Requirement | Why |
|---|---|---|
| R1 | Load an interface-typed property from BHoM JSON (`_t`) | Saving and loading objects, and exchanging them with C#, is most of what "reusing the schema" means |
| R2 | Import only what is used | Notebooks restart often, and 11 s per restart is too slow |
| R3 | No import cycles | `IGeometry` can hold a `CompositeGeometry`, which holds a list of `IGeometry`. A cycle breaks imports |
| R4 | The same answer every time, whatever was imported before | A load must not succeed or fail depending on what the notebook happened to import earlier |
| R5 | The same allowed `_t` values as BHoM_JSONSchema | JSON valid in one must be valid in the other |
| R6 | Cheap to keep up to date | The package is regenerated every week |

## 3. The options

Every option keeps one thing from C#: an interface is an abstract class, and a class lists the interfaces it implements as its bases
(`class Line(SchemaModel, ICurve)`). So `isinstance(line, ICurve)` is true, as `line is ICurve` is in C#. The options differ in how a
JSON value finds its class.

### A. A union type of all implementers (Pydantic's built-in way)

The property is typed as the list of every class it can hold, `Line | Arc | Polyline | ...`, with `_t` as the "discriminator" that picks
one. A sketch, for the `Curve` property of `Edge`:

```python
# Edge.py would have to import every class that implements ICurve...
from BH.oM.Geometry.Arc import Arc
from BH.oM.Geometry.Line import Line
from BH.oM.Geometry.Polyline import Polyline
# ...and every other one, each of which imports what it uses in turn

class Edge(BHoMObject, IEdge):
    # Pydantic builds the class whose _t matches the JSON
    Curve: Annotated[Arc | Line | Polyline | ..., Field(discriminator="_t")] | None = None
```

- **Pros:** standard Pydantic, the easiest to read, and fast once loaded. Editors and the type checker understand it.
- **Cons:**
  - Every file with an `IObject` property would have to import 810 classes, which in turn import theirs. That breaks R2: in practice it
    imports the whole package.
  - It also breaks R3. Measured on the package, listing implementers as real imports creates 15 groups of classes that import each other,
    the largest with 25 classes.
- **Verdict:** rejected. It is correct, but it cannot be imported at a usable speed, and cannot be imported reliably at all.

### B. The abstract class and an `isinstance` check only

A property typed `ICurve` accepts any object that `isinstance` says is an `ICurve`, and nothing more is added. See gotcha 6 in
[CSharp-to-Python-Gotchas.md](research/CSharp-to-Python-Gotchas.md).

```python
# The interface is empty: it knows nothing about Line or Arc
class ICurve(IElement1D, IGeometry): ...

# Line declares that it is an ICurve, as in C#
class Line(SchemaModel, ICurve): ...

class Edge(BHoMObject, IEdge):
    # Accepts any object for which isinstance(value, ICurve) is true
    Curve: ICurve | None = None

Edge(Curve=Line())                                                  # works: a Line object is an ICurve
Edge.model_validate_json('{"Curve": {"_t": "BH.oM.Geometry.Line"}}')  # fails: nothing says where BH.oM.Geometry.Line is
```

- **Pros:** the interface knows nothing about its implementers. No lists, no cycles (R3), no extra imports (R2). It mirrors C#: a class
  declares the interfaces it implements, not the other way round.
- **Cons:** it cannot load JSON (fails R1). Given `{"Start": ..., "End": ...}`, it cannot know which class to build. Even with `_t`, it
  cannot find the class. Every `BHoMObject` has `Fragments` typed with `IFragment`, so no BHoM object could be loaded from JSON, and
  `model_json_schema()` would fail for every one of them.
- **Verdict:** kept as the base of every other option, but not enough on its own.

### C. A registry filled in as classes are imported

Each class adds itself to a global `_t` → class table when its module is imported, using Python's `__init_subclass__` hook (like a static
constructor that registers the type). Loading looks `_t` up in the table.

```python
# _t -> class, filled in as files are imported
REGISTRY: dict[str, type] = {}

class SchemaModel(BaseModel):
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        # Runs when the file of each class is imported
        REGISTRY[cls.__bhom__["clr_name"]] = cls

# In a fresh notebook:
from BH.oM.Structure.Elements.Edge import Edge
Edge.model_validate_json('{"Curve": {"_t": "BH.oM.Geometry.Arc", ...}}')  # fails: Arc.py was never imported
import BH.oM.Geometry.Arc
Edge.model_validate_json('{"Curve": {"_t": "BH.oM.Geometry.Arc", ...}}')  # the same line now works
```

- **Pros:** nothing generated, small.
- **Cons:**
  - A class is in the table only if something already imported it. Loading `{"_t": "BH.oM.Geometry.Arc"}` works if the notebook imported
    `Arc` earlier, and fails otherwise. That breaks R4, and it would be very confusing to users.
  - The allowed set is not fixed, so it cannot match BHoM_JSONSchema (R5).
- **Verdict:** rejected because of R4.

### D. Import the whole package on first use, then ask Python for the subclasses

At the first interface value, import all 1,201 modules, then find the implementers through each class's subclasses.

```python
def implementers_of(interface: type) -> dict[str, type]:
    # About 11 s the first time: every file of the package is imported
    for module in all_module_names():
        importlib.import_module(module)

    # Python now knows every class that derives from the interface
    return {cls.__bhom__["clr_name"]: cls for cls in all_subclasses(interface)}
```

- **Pros:** nothing generated, and always complete within the package.
- **Cons:**
  - About 11 s on the first interface value of every session, and memory for classes that are never used (fails R2).
  - Importing everything at once is the most likely way to hit an import cycle (R3).
- **Verdict:** rejected because of R2.

### E. The generator writes the list of implementers into each interface, as text

The generator knows every implementer: it reads them from the compiled assemblies by reflection. So it writes them into each interface's
metadata, as C# name → module path. This is how BHoM_JSONSchema does it: each interface schema lists its implementers as the allowed values
of `_t`.

```python
# What option E would generate in BHoM/IBHoMObject.py: text only, nothing is imported
class IBHoMObject(IObject):
    __bhom__: ClassVar[dict[str, Any]] = {
        'clr_name': 'BH.oM.Base.IBHoMObject',
        'kind': 'interface',
        'implementers': {
            'BH.oM.Acoustic.Panel': 'Acoustic_oM.Panel',
            'BH.oM.Acoustic.RT60': 'Acoustic_oM.RT60',
            ...   # 528 entries
        },
    }
```

- **Pros:** meets R1 to R5. Only the class that `_t` names is imported, and there are no cycles, because the entries are text. The
  allowed set is fixed at generation time, from the C#, and is the same as BHoM_JSONSchema's.
- **Cons:** the same class is written into every interface above it.
  - **Size and noise.** Measured on the package: 3,115 entries in 176 files, 330 KB, about 14% of the generated text. `IBHoMObject.py`
    would be 550 lines, almost all of it list. For comparison, BHoM_JSONSchema's `IObject.json` is 646 KB and `IBHoMObject.json` 335 KB.
  - **Churn.** Adding one class changes the file of every interface above it: 3 files for a typical class, up to 12. A new structural
    element would touch `IObject`, `IBHoMObject` and several Structure interfaces in every weekly diff.
  - **Trimming does not fix it.** Only 67 of the 176 lists are used by a generated property; the others belong to interfaces such as
    `IImmutable` that no property is typed with. Dropping them saves about 40%, but a hand-written class or a future C# property can use
    any interface, and the duplication stays.
- **Verdict:** right behaviour, wrong place to store it. Option F keeps the behaviour and stores each class once.

### F. One generated registry per assembly (chosen)

The same information as E, stored **once per class** instead of **once per interface**: each assembly gets a module of the type index
with one line per type, naming the interfaces it implements. The interface files stay as short as the C# interfaces. For example, from
[_index/Geometry_oM.py](../src/bhom_schema/_index/Geometry_oM.py):

```python
TYPES: dict[str, tuple[str, tuple[str, ...]]] = {
    # C# name (the _t value): (kind, the interfaces and abstract classes it implements)
    'BH.oM.Geometry.Arc': ('class', ('BH.oM.Base.IObject', 'BH.oM.Dimensional.IElement', 'BH.oM.Dimensional.IElement1D', 'BH.oM.Geometry.ICurve', 'BH.oM.Geometry.IGeometry')),
    ...
}
```

The module of a class is its C# name, so the line needs no file path. Before the classes were laid out by namespace, the same lines were
in a `_registry.py` per assembly folder, with the module of each class.

"The implementers of `ICurve`" is every line that names `BH.oM.Geometry.ICurve`. That answer is worked out once, on the first interface
value of a session, and kept, still without importing any class.

- **Pros:** everything E has (R1 to R5), and:
  - about 1,460 lines in 35 files, against E's 3,115 entries in 176 files (the index also lists the interfaces, enums and details that
    the class files cannot say);
  - adding a class changes one line in one file (R6);
  - it mirrors C#: a class declares what it implements, and the index plays the part of the loaded assemblies.
- **Cons:** see section 4.5. In short, to see what can go in an `ICurve`, a reader calls `implementers_of(ICurve)` in a notebook rather
  than opening one file.
- **Verdict:** chosen.

### Summary

| | A. Union | B. `isinstance` only | C. Import-time registry | D. Import all | E. Lists in interfaces | **F. Index (chosen)** |
|---|---|---|---|---|---|---|
| R1 loads JSON | Yes | **No** | Sometimes | Yes | Yes | Yes |
| R2 imports only what is used | **No** | Yes | Yes | **No** (about 11 s) | Yes | Yes |
| R3 no cycles | **No** (15 groups) | Yes | Yes | At risk | Yes | Yes |
| R4 deterministic | Yes | Yes | **No** | Yes | Yes | Yes |
| R5 same as BHoM_JSONSchema | Yes | No | No | Yes, within the package | Yes | Yes |
| R6 cheap to maintain | Generated | Nothing to do | Nothing to do | Nothing to do | Generated, noisy diffs | Generated, one line per class |

```mermaid
flowchart TD
    S["Six options"] --> R1{"R1: loads BHoM JSON?"}
    R1 -- "no" --> B["B. isinstance only"]
    R1 -- "yes" --> R2{"R2 and R3: imports only what is used,<br/>without cycles?"}
    R2 -- "no" --> AD["A. Union<br/>D. Import all"]
    R2 -- "yes" --> R4{"R4: same answer<br/>whatever was imported?"}
    R4 -- "no" --> C["C. Import-time registry"]
    R4 -- "yes" --> R6{"R6: one change<br/>per added class?"}
    R6 -- "no" --> E["E. Lists in interfaces"]
    R6 -- "yes" --> F["F. One registry per assembly<br/>(chosen)"]
```

## 4. How the chosen design works

### 4.1 What is generated

```mermaid
flowchart LR
    A[("Compiled C# oM<br/>assemblies")] --> G["Generator<br/>(reflection)"]
    G --> C["One .py file per class<br/>BH/oM/Geometry/Line.py ..."]
    G --> R["One index module per assembly<br/>_index/Geometry_oM.py ..."]
    R --> P["polymorphic.py<br/>reads the index once,<br/>inverts it into<br/>interface → implementers"]
    C -. "imported only when<br/>a _t names the class" .-> P
```

- **The generator** ([IndexWriter.cs](../.ci/generation/PythonSchemaGeneration.Core/Emission/IndexWriter.cs)) writes the index module
  of every assembly it generates. It writes one line per type, with its kind and the generated, non-generic interfaces and abstract
  classes it implements, directly or through a base. The classes JSON can name are the classes and structs that are not generic.
- **Properties typed with an interface or an abstract class** are written as `Polymorphic[...]` (section 4.2), including inside lists,
  dictionaries and nullable types.

### 4.2 Loading a value: `Polymorphic`

A Python user loads this JSON as an `Edge`:

```json
{ "_t": "BH.oM.Structure.Elements.Edge", "Curve": { "_t": "BH.oM.Geometry.Line", "Start": {...}, "End": {...} } }
```

The `Curve` property is typed `ICurve`, so Python has to decide which class to build:

```mermaid
sequenceDiagram
    participant U as Notebook
    participant E as Edge (Pydantic)
    participant P as Polymorphic[ICurve]
    participant R as type index
    participant L as BH/oM/Geometry/Line.py
    U->>E: Edge.model_validate_json(text)
    E->>P: the Curve value, with _t = BH.oM.Geometry.Line
    P->>R: implementers of ICurve (read once per session)
    R-->>P: ..., BH.oM.Geometry.Line, ...
    P->>L: import this one file
    L-->>P: class Line
    P->>P: Line.model_validate(value): errors name the Line
    P-->>E: a Line object
    E-->>U: an Edge whose Curve is a Line
```

1. It reads `_t` in the curve: `BH.oM.Geometry.Line`.
2. It looks that name up among the implementers of `ICurve`, which come from the type index. The file of the class is its C# name,
   `BH/oM/Geometry/Line.py`.
3. It imports that one file, and nothing else.
4. It builds a `Line` from the JSON. If something is wrong, for example `Start` is missing, the error is about the `Line`. It is not a
   confusing list of failures for every possible curve.

If the curve has no `_t`, or its `_t` is not an implementer of `ICurve` (an `Edge`, say), the load is refused with a message that says so. If
the value is already a Python `Line` object rather than JSON, nothing needs looking up: it is accepted because a `Line` is an `ICurve`, like
`value is ICurve` in C#.

These steps are carried out by `Polymorphic`, a small piece of hand-written code in the package.

- **What it is.** A wrapper around the type of a property. `Polymorphic[ICurve]` still means "an `ICurve`", the same type for Python and its
  type checker, but it also tells Pydantic how to check and load the value. It is the Python equivalent of putting a custom `JsonConverter`
  on a C# property: the property type does not change, but loading it follows the four steps above.
- **Where it is.** [src/bhom_schema/_support/polymorphic.py](../src/bhom_schema/_support/polymorphic.py), in the hand-written `_support`
  folder that the generator never overwrites. It is about 140 lines. Besides `Polymorphic`, it has three helpers:
  - `registered_classes` reads the type index once and keeps the classes JSON can name;
  - `implementers_of` gives the implementers of an interface from it;
  - `load_class` imports the one file that a `_t` names.
- **How it is used.** Users never write it themselves. The generator writes it on every property whose C# type is an interface or an
  abstract class. For example, from the generated `BH/oM/Structure/Elements/Edge.py`:

  ```python
  Curve: Polymorphic[ICurve] | None = Field(default=None, description='Curve of the edge. ...')
  # C#: public virtual ICurve Curve { get; set; }
  ```

  A property typed with a plain class, such as `Start: Point` in `Line`, is not wrapped, because there is only one class to build.
  Base classes and interfaces in a class declaration (`class Line(SchemaModel, ICurve)`) are never wrapped either. `Polymorphic` is only
  about property values.
- **The JSON Schema.** `model_json_schema()` describes an interface property as BHoM_JSONSchema does: `_t` is required and one of the
  implementers, and an if/then rule per class gives the rest.

### 4.3 Keeping the index right

- **One module per assembly, not one for the whole package.** A run for some repositories (`--repos`) rewrites only the modules of their
  assemblies, and the other modules stay as they are. A single file for the whole package would lose the classes the run left out.
- **A run for some types (`--types`)** keeps the lines of the types it did not generate: it merges into the existing module instead of
  replacing it.
- **`py2cs verify --skip-failing`**, which deletes a generated module that does not import, also removes that class's lines from the
  index. So no interface keeps a class whose file is gone.
- **An interface written by hand** may carry its own `implementers` list in a marker. When it does, that list is used instead of the
  index.

### 4.4 How it is tested

- **The generator (NUnit):** the index lists each class with its interfaces; a run for one repository lists only the types it
  generates; a run for some types keeps the other lines.
- **The generated test classes (pytest):** an interface finds exactly its implementers in the index; every entry of the index loads
  from its C# name; an interface property accepts
  an implementer and refuses any other class; an error names the class that `_t` chose.
- **The real package:** an `Edge` saved to JSON loads back with its `Curve` as a `Line`, and every class has a JSON Schema.
- **BHoM_JSONSchema:** the JSON that Python writes is validated against the published schemas, and the JSON Schema of an interface
  property has the same shape, so the allowed `_t` values are the same (R5).
- **Pyright strict** passes on the whole package.

### 4.5 Limits

- **Closed world.** Only classes in the package can be loaded. A `_t` from a toolkit that is not converted is refused with a clear message.
  BHoM_JSONSchema has the same limit.
- **A class added by hand** in a Python pull request is accepted as an object at once, but not from JSON until the next generation adds its
  line. The author can add the line by hand if they need it sooner.
- **A broken index** would break JSON loading for every interface that its classes implement. Tests cover the index.
- **To see what can go in an interface,** a reader calls `implementers_of(ICurve)` in a notebook, or searches the index.

### 4.6 A possible next step

`registered_classes()` already maps every `_t` to its class's file. That makes a `load(json)` possible: it would load a BHoM object without
the caller knowing its class, like C#'s `FromJson`. It is not built yet.

## 5. Why an interface's own properties are in the type index

**Question:** `BHoMObject` declares `BHoM_Guid`, `Name`, `Fragments`, `Tags` and `CustomData` as fields. `IBHoMObject` declares the same
five properties in C#, but in Python they are only text in the type index. Why not write them as fields, like `BHoMObject`?

```python
# bhom_schema/_index/BHoM.py: the C# interface's properties, kept as text
DETAILS: dict[str, dict[str, Any]] = {
    'BH.oM.Base.IBHoMObject': {'properties': {'BHoM_Guid': {'type': 'System.Guid'}, 'Name': {'type': 'string'}, ...}},
}

# BH/oM/Base/IBHoMObject.py: the interface itself
class IBHoMObject(IObject):
    pass

# BH/oM/Base/BHoMObject.py: the class that stores them
class BHoMObject(SchemaModel, IBHoMObject):
    BHoM_Guid: UUID = Field(default_factory=uuid4)
    Name: str = ''
    ...
```

**Short answer:** a C# interface property is a promise that an implementer provides a value. It stores nothing. In Pydantic, an annotation
on a class is a stored field that every subclass inherits. Writing the interface's properties as annotations would turn the promise into
storage, and the Python classes would stop matching C# and BHoM_JSONSchema.

### What would go wrong if they were fields

1. **Every implementer would get the interface's properties as fields.** Pydantic collects annotations from every base class, including a
   plain `ABC` that is not a model. For `BHoMObject` this changes nothing, because it already has the five fields. But C# lets a class
   provide an interface property in other ways:
   - computed from other properties (`public double Length => ...`);
   - as an explicit implementation (`ICurve IElement1D.Curve`), which is not a public property of the class;
   - read-only, set by a constructor.

   In each case the Python class would gain a field that C# never writes to JSON. The JSON, the JSON Schema and the constructor would then
   differ from C#: a value could even become required that C# never asks for.
2. **The interface would decide the fields' order and types.** Pydantic orders inherited fields by the Python base classes, not by the C#
   class. Two interfaces declaring the same property with different types, or a class narrowing a type, would make the fields conflict.
3. **Interfaces would import their property types, and that creates import cycles.** Classes import the interfaces they implement; an
   interface imports little more than the interfaces it inherits from ([Gotcha 6](research/CSharp-to-Python-Gotchas.md#6-interfaces-and-the-mro-error)). A field
   `Fragments` on `IBHoMObject` would import `FragmentSet`, then `IFragment` and what they use, and some of those paths lead back to
   classes that import `IBHoMObject`. Today the generator only *mentions* those types: it generates them without importing them.
4. **The index keeps what a Python annotation loses.** It holds the C# type (`System.Guid`, `HashSet<string>`) and the description of
   each property. `py2cs` and the manifest read it to draft the C# interface back. `py2cs` drafts each property as `{ get; }`, the one form
   that every implementer can satisfy, including immutable classes.

The interface still behaves as in C#. `isinstance(line, ICurve)` is true for every implementer. A field typed with the interface accepts
any implementer, and loads the class that `_t` names (section 4.2).

### What it costs

Only static type checking. If a variable is typed `IBHoMObject`, Pyright and the editor do not know that it has a `Name`, and flag
`x.Name` as an error. At run time it works, because the value is always an object of a real class such as `BHoMObject`. In a notebook,
autocomplete on a live object works too.

### If we want to remove that cost

The members could be declared for type checkers only, inside `if TYPE_CHECKING:`, as read-only properties, with the index kept as the
source of truth:

```python
class IBHoMObject(IObject):
    if TYPE_CHECKING:
        @property
        def Name(self) -> str: ...
```

Python skips that block when it runs, so Pydantic never sees the members, nothing is imported and nothing changes at run time. A read-only
property matches the `{ get; }` that `py2cs` drafts. Plain abstract properties, not hidden from Python, would probably not work: the
Pydantic field in `BHoMObject` would not count as implementing them, and `BHoMObject()` would fail with "Can't instantiate abstract
class".

This has not been tried. Before we adopt it, we would check that:
- Pyright accepts every implementer's field in place of the interface's read-only property, across all 189 interfaces;
- the type checking of the package does not become noticeably slower;
- `py2cs` reads the new block without drafting it twice.
