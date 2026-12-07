# Why interfaces list their implementers

**Question:** why does a generated interface such as [IBHoMObject.py](../src/bhom_schema/BHoM/IBHoMObject.py) carry a list of 528 classes,
and is there a better way?

**Short answer:**
- The list is what lets Python load an interface-typed property from JSON, the way BHoM's `_t` works in C#.
- It does this without importing the whole package, and without the import cycles that a typed list of classes would cause.
- It is the same list that BHoM_JSONSchema puts in its interface schemas.

Section 4 compares the options we tried, and section 6 proposes a better place to keep the list: one generated registry instead of 176
copies.

## 1. What the list looks like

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

Every interface and abstract class gets one. Each list holds the concrete, non-generic classes in the package that implement the interface,
directly or through a base. The entries are **text**: nothing is imported when the interface is.

Today, across the 1,201 classes:

| Measure | Value |
|---|---|
| Interfaces and abstract classes with a list | 176 |
| Entries in all lists | 3,115 |
| Largest lists | `IObject` 810, `IBHoMObject` 528, `IImmutable` 190, `IResult` 77, `IFragment` 69 |
| Share of the package's generated text | 330 KB of 2.3 MB, about 14% |
| For comparison, in BHoM_JSONSchema | `IObject.json` is 646 KB and `IBHoMObject.json` 335 KB, for the same reason |

## 2. What the list is for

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

The list solves both problems: it tells Python which file holds each class, so Python can open just that one file.

**An example.** A Python user loads this JSON as an `Edge`:

```json
{ "_t": "BH.oM.Structure.Elements.Edge", "Curve": { "_t": "BH.oM.Geometry.Line", "Start": {...}, "End": {...} } }
```

The `Curve` property is typed `ICurve`, so Python has to decide which class to build. It works like this:

1. It reads `_t` in the curve: `BH.oM.Geometry.Line`.
2. It looks that name up in the list of `ICurve`. The list says the class is in the file `Geometry_oM/Line.py`.
3. It imports that one file, and nothing else.
4. It builds a `Line` from the JSON. If something is wrong, for example `Start` is missing, the error is about the `Line`. It is not a
   confusing list of failures for every possible curve.

If the curve has no `_t`, or its `_t` is not in the list of `ICurve` (an `Edge`, say), the load is refused with a message that says so. If
the value is already a Python `Line` object rather than JSON, nothing needs looking up: it is accepted because a `Line` is an `ICurve`, like
`value is ICurve` in C#.

### `Polymorphic`: the code that does the lookup

The steps above are carried out by `Polymorphic`, a small piece of hand-written code in the package.

- **What it is.** A wrapper around the type of a property. `Polymorphic[ICurve]` still means "an `ICurve`", the same type for Python and its
  type checker, but it also tells Pydantic how to check and load the value. It is the Python equivalent of putting a custom `JsonConverter`
  on a C# property: the property type does not change, but loading it follows the four steps above.
- **Where it is.** [src/bhom_schema/_support/polymorphic.py](../src/bhom_schema/_support/polymorphic.py), in the hand-written `_support`
  folder that the generator never overwrites. It is about 100 lines. Besides `Polymorphic`, it has two helpers: `implementers_of`, which reads
  the `implementers` list of an interface, and `load_class`, which imports the one file that a `_t` names.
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
[CSharp-to-Python-Gotchas.md](CSharp-to-Python-Gotchas.md).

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

### E. The generator writes the list into each interface, as text (chosen)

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
- **Verdict:** chosen, because it is the only option that meets R1 to R5. The cons all come from **where** the list is stored, not from
  having it.

### Summary

| | A. Union | B. `isinstance` only | C. Import-time registry | D. Import all | **E. Lists in interfaces** |
|---|---|---|---|---|---|
| R1 loads JSON | Yes | **No** | Sometimes | Yes | Yes |
| R2 imports only what is used | **No** | Yes | Yes | **No** (about 11 s) | Yes |
| R3 no cycles | **No** (15 groups) | Yes | Yes | At risk | Yes |
| R4 deterministic | Yes | Yes | **No** | Yes | Yes |
| R5 same as BHoM_JSONSchema | Yes | No | No | Yes, within the package | Yes |
| R6 cheap to maintain | Generated | Nothing to do | Nothing to do | Nothing to do | Generated, but noisy diffs |

## 5. Why not trim the lists instead?

Only 67 of the 176 lists are used today by a generated property: the others belong to interfaces that no property is typed with, such as
`IImmutable` or `IElement`. Dropping those would remove about 40% of the text. We have not done it:
- a hand-written class, or a future C# property, can use any interface;
- the saving is small next to the option below, which removes the duplication altogether.

## 6. A better option F: one generated registry (recommended follow-up)

Keep option E's behaviour, but store the information **once per class** instead of **once per interface**. The generator writes one file,
for example `bhom_schema/_registry.py`, with one line per concrete class:

```python
CLASSES = {
    # C# name (the _t value): (module path, the C# names of every interface and abstract class it implements)
    'BH.oM.Geometry.Line': ('Geometry_oM.Line', ('BH.oM.Geometry.ICurve', 'BH.oM.Geometry.IGeometry', 'BH.oM.Base.IObject', ...)),
    ...
}
```

`implementers_of(ICurve)` becomes "every entry whose list holds `BH.oM.Geometry.ICurve`". The answer is computed once and cached, still
without importing anything. The interface files go back to their name and properties only.

| | E (today) | F (one registry) |
|---|---|---|
| Behaviour, JSON, JSON Schema | Meets R1 to R5 | The same: users see no difference |
| Interface files | Up to 810 lines of list | A few lines, like the C# interface |
| Adding one class changes | Every interface above it (3 files for a typical class, up to 12; `Bar` touches 6) | One line in one file |
| Where a reader looks to see what can go in an `ICurve` | The interface file | The registry, or `implementers_of(ICurve)` in a notebook |
| Size | 3,115 entries spread over 176 files | 810 entries, one per concrete class, in one file (about the same amount of text) |
| A top-level object of unknown type, `{"_t": ...}` | Not supported: the caller must know the class | Possible: one `load(json)` that finds the class from `_t`, like C#'s `FromJson` |
| Mirrors C# | Interfaces know their implementers (the JSON Schema way) | Classes declare what they implement (the C# way); the registry plays the part of the loaded assemblies |

**Cons of F:**
- One more generated file to keep correct. A broken registry would break JSON loading for every interface at once; today, a broken list
  breaks one interface. Tests would cover it, as they cover the lists today.
- A class added by hand in a Python pull request is still not loadable from JSON until the next generation. The registry does not change
  that, but there is now one place for the author to add a line by hand if they want it sooner.
- A small change in four places: the generator's emitter (write the registry, stop writing lists), `polymorphic.py` (read the registry),
  py2cs (which already ignores the lists, so nothing to do there), and the tests that check the lists.

**Recommendation:**
- Move to F after this proposal is approved, as a separate pull request. It removes the noise reviewers ask about and makes the weekly diff
  show only what really changed.
- It also adds a real feature: loading any BHoM JSON object from its `_t`.
- Nothing that users or C# developers rely on changes: the JSON, the JSON Schema, the allowed `_t` values, and the rule that only classes in
  the package can be loaded.

Until then, option E is correct and fully tested: the JSON round trips, the comparison with the published BHoM_JSONSchema schemas, and
`model_json_schema()` for every class.
