# How interfaces find their implementers

**Question:** a generated interface such as `IBHoMObject` used to carry a list of 528 classes. Why, and is there a better way?

**Short answer:**
- Python needs to know which classes implement an interface, so it can load an interface-typed property from JSON the way BHoM's `_t` works
  in C#. It must do this without importing the whole package, and without the import cycles that a typed list of classes would cause.
- The first design wrote that list into every interface (option E below). It is the same list that BHoM_JSONSchema puts in its interface
  schemas.
- **Since 2026-12-07 the package uses option F instead:** one generated `_registry.py` per assembly folder, with one line per class. The
  interface files are back to a few lines. Users see no difference: every interface accepts exactly the same classes, in the same order.

Section 4 compares the options we considered, and section 6 describes the registry as it is implemented. Section 7 answers a related question: why an
interface's own properties are kept in its `__bhom__` marker rather than written as fields.

## 1. From lists in the interfaces to one registry per folder

**Before (option E):** every interface and abstract class carried its implementers in its metadata:

```python
class IBHoMObject(IObject):
    __bhom__: ClassVar[dict[str, Any]] = {
        'clr_name': 'BH.oM.Base.IBHoMObject',
        ...
        'kind': 'interface',
        'implementers': {
            'BH.oM.Acoustic.Panel': 'Acoustic_oM.Panel',
            'BH.oM.Acoustic.RT60': 'Acoustic_oM.RT60',
            ...   # 528 entries: C# class name -> module path below bhom_schema
        },
    }
```

**Now (option F):** the interface has no list, and each class is written once, in the registry of its assembly folder, with the interfaces it
implements. For example, in [Geometry_oM/_registry.py](../src/bhom_schema/Geometry_oM/_registry.py):

```python
CLASSES: dict[str, tuple[str, tuple[str, ...]]] = {
    # C# name (the _t value): (module below bhom_schema, the interfaces and abstract classes it implements)
    'BH.oM.Geometry.Arc': ('Geometry_oM.Arc', ('BH.oM.Base.IObject', 'BH.oM.Dimensional.IElement', 'BH.oM.Dimensional.IElement1D', 'BH.oM.Geometry.ICurve', 'BH.oM.Geometry.IGeometry')),
    ...
}
```

Both hold the same information: the concrete, non-generic classes in the package and the interfaces they implement, directly or through a
base. Both are **text**: nothing is imported when they are read.

| Measure | Before: lists in the interfaces | Now: registries |
|---|---|---|
| Where | 176 interface and abstract class files with a list | 30 `_registry.py` files, one per assembly folder |
| Entries | 3,115 (one per interface and class pair) | 810 (one per class) |
| Size | 330 KB, about 14% of the package's generated text | 197 KB |
| `IBHoMObject.py` | 550 lines | 20 lines |
| Adding one class changes | Every interface above it: 3 files for a typical class, up to 12 (`Bar`: 6) | One line in one file |

For comparison, BHoM_JSONSchema lists the implementers inside its interface schemas: `IObject.json` is 646 KB and `IBHoMObject.json` 335 KB.

## 2. What the implementers are for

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

The registry solves both problems: it tells Python which file holds each class, so Python can open just that one file.

**An example.** A Python user loads this JSON as an `Edge`:

```json
{ "_t": "BH.oM.Structure.Elements.Edge", "Curve": { "_t": "BH.oM.Geometry.Line", "Start": {...}, "End": {...} } }
```

The `Curve` property is typed `ICurve`, so Python has to decide which class to build. It works like this:

1. It reads `_t` in the curve: `BH.oM.Geometry.Line`.
2. It looks that name up among the implementers of `ICurve`, which come from the registries. They say the class is in the file
   `Geometry_oM/Line.py`.
3. It imports that one file, and nothing else.
4. It builds a `Line` from the JSON. If something is wrong, for example `Start` is missing, the error is about the `Line`. It is not a
   confusing list of failures for every possible curve.

If the curve has no `_t`, or its `_t` is not an implementer of `ICurve` (an `Edge`, say), the load is refused with a message that says so. If
the value is already a Python `Line` object rather than JSON, nothing needs looking up: it is accepted because a `Line` is an `ICurve`, like
`value is ICurve` in C#.

### `Polymorphic`: the code that does the lookup

The steps above are carried out by `Polymorphic`, a small piece of hand-written code in the package.

- **What it is.** A wrapper around the type of a property. `Polymorphic[ICurve]` still means "an `ICurve`", the same type for Python and its
  type checker, but it also tells Pydantic how to check and load the value. It is the Python equivalent of putting a custom `JsonConverter`
  on a C# property: the property type does not change, but loading it follows the four steps above.
- **Where it is.** [src/bhom_schema/_support/polymorphic.py](../src/bhom_schema/_support/polymorphic.py), in the hand-written `_support`
  folder that the generator never overwrites. It is about 140 lines. Besides `Polymorphic`, it has three helpers:
  - `registered_classes` reads every `_registry.py` once and keeps the result;
  - `implementers_of` gives the implementers of an interface from it;
  - `load_class` imports the one file that a `_t` names.
- **How it is used.** Users never write it themselves. The generator writes it on every property whose C# type is an interface or an
  abstract class, including inside lists, dictionaries and nullable types. For example, from the generated `Structure_oM/Elements/Edge.py`:

  ```python
  Curve: Polymorphic[ICurve] | None = Field(default=None, description='Curve of the edge. ...')
  # C#: public virtual ICurve Curve { get; set; }
  ```

  A property typed with a plain class, such as `Start: Point` in `Line`, is not wrapped, because there is only one class to build.
  Base classes and interfaces in a class declaration (`class Line(SchemaModel, ICurve)`) are never wrapped either. `Polymorphic` is only
  about property values.

## 3. What the options had to do

| # | Requirement | Why |
|---|---|---|
| R1 | Load an interface-typed property from BHoM JSON (`_t`) | Saving and loading objects, and exchanging them with C#, is most of what "reusing the schema" means |
| R2 | Import only what is used | Notebooks restart often, and 11 s per restart is too slow |
| R3 | No import cycles | `IGeometry` can hold a `CompositeGeometry`, which holds a list of `IGeometry`. A cycle breaks imports |
| R4 | The same answer every time, whatever was imported before | A load must not succeed or fail depending on what the notebook happened to import earlier |
| R5 | The same allowed `_t` values as BHoM_JSONSchema | JSON valid in one must be valid in the other |
| R6 | Cheap to keep up to date | The package is regenerated every week |

## 4. The options we considered

### A. A union type of all implementers (Pydantic's built-in way)

The property is typed as the list of every class it can hold, `Line | Arc | Polyline | ...`, with `_t` as the "discriminator" that picks
one. A sketch, for the `Curve` property of `Edge`:

```python
# Edge.py would have to import every class that implements ICurve...
from bhom_schema.Geometry_oM.Arc import Arc
from bhom_schema.Geometry_oM.Line import Line
from bhom_schema.Geometry_oM.Polyline import Polyline
# ...and every other one, each of which imports what it uses in turn

class Edge(BHoMObject, IEdge):
    # Pydantic builds the class whose _t matches the JSON
    Curve: Annotated[Arc | Line | Polyline | ..., Field(discriminator="_t")] | None = None
```

- **Pros:** standard Pydantic, the easiest to read, and fast once loaded. Editors and the type checker understand it.
- **Cons:**
  - Every file with an `IObject` property would have to import 810 classes, which in turn import theirs. That breaks R2: in practice it
    imports the whole package.
  - It also breaks R3. When we measured it, listing implementers as real imports created 15 groups of classes that import each other, the
    largest with 25 classes.
- **Verdict:** rejected. It is correct, but it cannot be imported at a usable speed, and cannot be imported reliably at all.

### B. An abstract class and an `isinstance` check only

The interface is an empty abstract class (`class ICurve(IGeometry, ABC)`), implementers inherit from it, and a property typed `ICurve`
accepts any object that `isinstance` says is an `ICurve`. This was the first design. See gotcha 6 in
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
  `model_json_schema()` failed for every one of them.
- **Verdict:** kept as the base of the design (the interfaces are still abstract classes), but not enough on its own.

### C. A registry filled in as classes are imported

Each class adds itself to a global `_t` → class table when its module is imported, using Python's `__init_subclass__` hook (like a static
constructor that registers the type). Loading looks `_t` up in the table. This was the first plan for JSON support.

```python
# _t -> class, filled in as files are imported
REGISTRY: dict[str, type] = {}

class SchemaModel(BaseModel):
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        # Runs when the file of each class is imported
        REGISTRY[cls.__bhom__["clr_name"]] = cls

# In a fresh notebook:
from bhom_schema.Structure_oM.Elements.Edge import Edge
Edge.model_validate_json('{"Curve": {"_t": "BH.oM.Geometry.Arc", ...}}')  # fails: Arc.py was never imported
import bhom_schema.Geometry_oM.Arc
Edge.model_validate_json('{"Curve": {"_t": "BH.oM.Geometry.Arc", ...}}')  # the same line now works
```

- **Pros:** no lists in the files, nothing generated, small.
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

- **Pros:** no generated lists, and always complete within the package.
- **Cons:**
  - About 11 s on the first interface value of every session, and memory for classes that are never used (fails R2).
  - Importing everything at once is the most likely way to hit an import cycle (R3).
- **Verdict:** rejected because of R2.

### E. The generator writes the list into each interface, as text (the first design, replaced by F)

The generator already knows every implementer: it reads them from the compiled assemblies by reflection. So it writes them into each
interface's metadata as C# name → module path. `Polymorphic` (section 2) reads the list and imports one class when a `_t` names it.

```python
# Generated in Geometry_oM/ICurve.py: text only, nothing is imported
'implementers': {
    'BH.oM.Geometry.Arc': 'Geometry_oM.Arc',
    'BH.oM.Geometry.Line': 'Geometry_oM.Line',
    ...
}

# Generated in Structure_oM/Elements/Edge.py
Curve: Polymorphic[ICurve] | None = Field(default=None, ...)

# What Polymorphic does with a JSON value (simplified from _support/polymorphic.py)
tag = value["_t"]                             # "BH.oM.Geometry.Line"
location = implementers_of(ICurve)[tag]       # "Geometry_oM.Line"
cls = load_class(location)                    # imports Geometry_oM/Line.py, and nothing else
return cls.model_validate(value)              # a Line, checked as a Line
```

- **Pros:**
  - Meets R1 to R5.
  - Loading is deterministic. Only the class that `_t` names is imported. No cycles, because the entries are text, not imports.
  - It is BHoM_JSONSchema's rule ("an interface lists every class that implements it as the allowed values of `_t`"). The allowed set is
    the same in both, and a test compares them.
  - It is fixed at generation time, from the C#, which is the source of truth.
- **Cons:**
  - **Size and noise:** 3,115 entries, about 14% of the package, and the long lists are the first thing a reader sees in a base interface.
  - **Churn:** adding one class changes the file of every interface above it. A new structural element touches `IObject`, `IBHoMObject`
    and several Structure interfaces. That is why the weekly diff touches the base interfaces whenever any class is added.
  - **Closed world:**
    - Only classes in the package can be loaded. A `_t` from a toolkit that is not converted is refused with a clear message.
      BHoM_JSONSchema has the same limit.
    - A class added by hand in a Python pull request is not in the lists until the next generation. It is accepted as an object, but not
      yet from JSON.
- **Verdict:** chosen first, because it was the only option of A to E that met R1 to R5. The cons all come from **where** the list is
  stored, not from having it, which is what option F fixes.

### Summary

| | A. Union | B. `isinstance` only | C. Import-time registry | D. Import all | E. Lists in interfaces | **F. Registries (now)** |
|---|---|---|---|---|---|---|
| R1 loads JSON | Yes | **No** | Sometimes | Yes | Yes | Yes |
| R2 imports only what is used | **No** | Yes | Yes | **No** (about 11 s) | Yes | Yes |
| R3 no cycles | **No** (15 groups) | Yes | Yes | At risk | Yes | Yes |
| R4 deterministic | Yes | Yes | **No** | Yes | Yes | Yes |
| R5 same as BHoM_JSONSchema | Yes | No | No | Yes, within the package | Yes | Yes |
| R6 cheap to maintain | Generated | Nothing to do | Nothing to do | Nothing to do | Generated, but noisy diffs | Generated, one line per class |

## 5. Why not trim the lists instead?

Before option F, we considered only trimming the lists. Only 67 of the 176 lists were used by a generated property: the others belonged to
interfaces that no property is typed with, such as `IImmutable` or `IElement`. Dropping those would have removed about 40% of the text. We
did not do it:
- a hand-written class, or a future C# property, can use any interface;
- the saving was small next to option F, which removes the duplication altogether.

## 6. Option F: one generated registry per assembly folder (implemented)

Option F keeps option E's behaviour but stores the information **once per class** instead of **once per interface**. `implementers_of(ICurve)`
is "every class whose line names `BH.oM.Geometry.ICurve`". The answer is worked out once, on the first interface value, and kept, still
without importing any class.

### How it works

- **The generator** ([RegistryWriter.cs](../.ci/generation/PythonSchemaGeneration.Core/Emission/RegistryWriter.cs)) writes the
  `_registry.py` of every assembly folder it generates. It writes one line per concrete, non-generic class, with the generated, non-generic
  interfaces and abstract classes it implements. These are exactly the classes and interfaces that the lists used to hold.
- **One file per assembly folder, not one for the whole package.** The generator writes and cleans the package folder by folder. A run for
  some repositories (`--repos`) rewrites only their folders, and the registries of the other folders stay as they are. A single file for
  the whole package would lose the classes of the folders that the run left out.
- **A run for some types (`--types`)** keeps the lines of the classes it did not generate. It merges into the existing registry instead of
  replacing it.
- **`polymorphic.py`** reads the registries and inverts them into "interface → implementers", sorted by C# name, as the lists were.
- **A list written in a marker still wins.** A hand-written interface, or one written by an older generator, can still carry its own
  `implementers` list. When it does, that list is used.
- **`py2cs verify --skip-failing`**, which deletes a generated module that does not import, also removes that class's line from its
  registry. So no interface keeps a class whose file is gone. The lists had that gap.
- **py2cs and the other checks skip `_registry.py`**, as they skip `_version.py`. It is generated, but it is not a class.

### How we checked that nothing changed

- Before the change, we recorded the implementers that each of the 189 generated interfaces and abstract classes resolved to.
- Then we regenerated the package with the new generator and recorded them again.
- **All 189 are identical**, in content and in order. That covers 3,115 entries.
- Apart from the 30 new registries, every changed file differs from the committed one only by the removed list.
- The full test suite passes, including:
  - the JSON round trips;
  - the comparison with the published BHoM_JSONSchema schemas;
  - `model_json_schema()` for every class;
  - Pyright strict.

### What is better, and what is not

| | E (before) | F (now) |
|---|---|---|
| Behaviour, JSON, JSON Schema | Meets R1 to R5 | The same: users see no difference |
| Interface files | Up to 810 lines of list | A few lines, like the C# interface |
| Adding one class changes | Every interface above it | One line in one file |
| Where a reader looks to see what can go in an `ICurve` | The interface file | `implementers_of(ICurve)` in a notebook, or the registries |
| Size | 3,115 entries in 176 files, 330 KB | 810 entries in 30 files, 197 KB |
| Mirrors C# | Interfaces know their implementers (the JSON Schema way) | Classes declare what they implement (the C# way); the registries play the part of the loaded assemblies |

**What is not better:**
- A broken registry would break JSON loading for every interface that its classes implement. Before, a broken list broke one interface.
  Tests cover the registries, as they covered the lists.
- A class added by hand in a Python pull request is still not loadable from JSON until the next generation adds its line. That is the same
  as before. There is now one obvious place for the author to add the line by hand if they need it sooner.
- To see what can go in an interface, a reader can no longer open one file. They call `implementers_of` in a notebook instead.

### A possible next step

`registered_classes()` already maps every `_t` to its class's file. That makes a `load(json)` possible: it would load a BHoM object without
the caller knowing its class, like C#'s `FromJson`. It is not built yet.

## 7. Why an interface's own properties are in `__bhom__` too

**Question:** `BHoMObject` declares `BHoM_Guid`, `Name`, `Fragments`, `Tags` and `CustomData` as fields. `IBHoMObject` declares the same
five properties in C#, but in Python they are only text in its `__bhom__` marker. Why not write them as fields, like `BHoMObject`?

```python
# BHoM/IBHoMObject.py: the C# interface's properties, kept as text
class IBHoMObject(IObject):
    __bhom__: ClassVar[dict[str, Any]] = {
        'clr_name': 'BH.oM.Base.IBHoMObject',
        'kind': 'interface',
        'properties': {'BHoM_Guid': {'type': 'System.Guid'}, 'Name': {'type': 'string'}, ...},
    }

# BHoM/BHoMObject.py: the class that stores them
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
4. **The marker keeps what a Python annotation loses.** It holds the C# type (`System.Guid`, `HashSet<string>`) and the description of
   each property. `py2cs` and the manifest read it to draft the C# interface back. `py2cs` drafts each property as `{ get; }`, the one form
   that every implementer can satisfy, including immutable classes.

The interface still behaves as in C#. `isinstance(line, ICurve)` is true for every implementer. A field typed with the interface accepts
any implementer, and loads the class that `_t` names (section 2).

### What it costs

Only static type checking. If a variable is typed `IBHoMObject`, Pyright and the editor do not know that it has a `Name`, and flag
`x.Name` as an error. At run time it works, because the value is always an object of a real class such as `BHoMObject`. In a notebook,
autocomplete on a live object works too.

### If we want to remove that cost

The members could be declared for type checkers only, inside `if TYPE_CHECKING:`, as read-only properties, with the marker kept as the
source of truth:

```python
class IBHoMObject(IObject):
    __bhom__: ClassVar[dict[str, Any]] = {...}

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
