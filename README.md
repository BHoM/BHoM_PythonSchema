# BHoM_PythonSchema

Python (Pydantic) classes generated from the BHoM C# object model (oM).

- `src/BH/`: the generated classes, one file per class at the path of its C# name: `BH.oM.Structure.Elements.Bar` is
  `from BH.oM.Structure.Elements.Bar import Bar`. Every oM class of [BHoM/BHoM](https://github.com/BHoM/BHoM) (`Geometry_oM`, `Structure_oM`,
  `Environment_oM`...), plus the repositories in `Converted-repositories.txt`. Every file starts with the BHoM license block, without a year.
- `src/bhom_schema/`: what the classes use: the support package, the type index (`_index`, one module per assembly, with what a class file cannot
  say, such as the C# type of a `long` field), the table helpers and the mapping tools.
- `.ci/generation/PythonSchemaGeneration*`: the C# to Python converter (reads the compiled oM assemblies).
- `.ci/generation/py2cs`: the Python to C# converter, used by the linked-PR workflow to draft aligned C#.
- `.ci/unit-tests`: NUnit and pytest tests, plus `run-all.ps1` that runs everything.
- `.github/workflows`: the weekly generation, the PR checks and the linked C# pull request. See [docs/Workflows.md](docs/Workflows.md).
- `docs/`: the user guides, the workflows, the proposal for review and how interfaces find their implementers. `docs/plans` holds the
  coding plan and the plans for each feature, `docs/research` the research notes, audits and testing guides, and `docs/templates` a
  class to copy. **New to the package? Start with the user guides:**
  [guide 1, from flat tables to BHoM gold tables with Genie Code](docs/User-Guide-1-From-Flat-Tables-To-Gold.md) and
  [guide 2, reusing and extending the schema](docs/User-Guide-2-Extending-The-Schema.md).

## Development setup

Prerequisites: .NET 8 SDK, Python 3.12, and the BHoM assemblies installed in `%ProgramData%\BHoM\Assemblies`
(build the repositories listed in `Included-repositories.txt`). The generator tests use their own small test classes in `.ci/unit-tests/csharp/Fixtures`, so they need no other repository.

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -e ".[dev]"
.ci\unit-tests\run-all.ps1
```

`run-all.ps1` starts with a preflight that reports missing assemblies. It never builds a repo for you.

After building `C:\Github\BHoM`, `.ci\unit-tests\Trial-BHoM.ps1` converts all of BHoM/BHoM into the git-ignored `_output` folder and checks it
(imports, comparison with the C#, Pyright and the Python to C# round trip). It never writes to `src`.

## Installing and versions

The version of the package is the BHoM version of its classes: `bhom_schema.__bhom_version__` is `10.0` and `bhom_schema.__version__` is
`10.0.0` for a release. `develop` is regenerated every week and is `10.0.0.dev0`. A release is made by hand: the
*Release* workflow makes the branch `v10.0` and the tag `v10.0.0`, and attaches the wheel and the release notes (with a "Breaking changes"
section) to a GitHub Release. The wheel is also published to TestPyPI:

```powershell
pip install -i https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ bhom-schema
```

To upgrade, read the release notes first. See [docs/Workflows.md](docs/Workflows.md) for how a release is made.

## Saving and loading JSON

The classes read and write the same JSON as BHoM in C#:

```python
from BH.oM.FixtureAlpha.GeometryHolder import GeometryHolder

text = holder.model_dump_json()           # every object carries "_t", its C# class name
GeometryHolder.model_validate_json(text)  # an interface field (Geometry: IGeometryLike) loads the class that "_t" names
GeometryHolder.model_json_schema()        # the JSON Schema of the class
```

A value in an interface field needs `_t`, and only classes of the package (those its type index lists) are accepted. Enums are written by name. See
[docs/Interface-Implementers.md](docs/Interface-Implementers.md) for how interface fields are loaded, and their limits.

## Changing the Python classes

A change to `src/BH` in a pull request is turned into a draft C# pull request by `py2cs`. It reads the Python
without running it, so it only understands these rules:

- **One class per file**, at the path of its C# name: `src/BH/oM/Structure/Elements/Bar.py` for `BH.oM.Structure.Elements.Bar`. The
  folders are namespace packages: add no `__init__.py`.
- **A new class needs nothing else**: its C# name is its path, and its assembly and repository come from the type index, through the namespace
  of the classes next to it. A class in a namespace no assembly owns needs the label `assembly:<Assembly>` on the pull request.
- **Every field has a default** where C# would have one: `Name: str = ""`, `Stage: int = Field(0, description="...")`,
  `Tags: list[str] = Field(default_factory=list)`. A field without a default becomes a C# property without an initial value.
- **Every class and field has a description**: a docstring on the class, `Field(description="...")` on a field.
- **Supported types**: `str`, `int`, `float`, `bool`, `Decimal`, `datetime`, `timedelta`, `UUID`, `Any`, `list[...]`,
  `dict[...]`, `set[...]`, `tuple[...]`, `X | None` (or `Optional[X]`), and other classes of `BH`. Use
  `Annotated[float, Quantity("Length", "m")]` for physical quantities. A new field gets the usual C# type of its Python type (`int` is `int`, `float` is
  `double`). For another one, such as `long`, say so in the pull request: the C# reviewer changes it in the C# draft, and the type index then records it.
- **Generated or hand-written.** A class file counts as generated when the type index lists it. The generator and `py2cs verify --skip-failing` never
  delete a file the index does not list, so a new class you write stays until the C# is merged and generated.
- **Existing C# files are changed member by member**: only the properties that changed in Python are touched.
- **Where the C# pull request is raised**: only in the repositories listed in `Linked-PR-repositories.txt`. A class of BHoM/BHoM (converted, but not
  listed there) gets no linked pull request: the run says so, and the C# change is made by hand in BHoM/BHoM.
- **A class removed in Python is removed from its C# file**, with its attributes and comments, and nothing else in the file changes. When nothing meaningful is
  left in the file (only usings, empty namespaces and comments), the file is deleted. The C# pull request is still a draft that a person reviews and builds.

[docs/templates/NewClass.py](docs/templates/NewClass.py) is a class to copy. Check your change before pushing:

```powershell
$env:PYTHONPATH = ".ci/generation"
.venv\Scripts\python -m py2cs check --root src/bhom_schema
```

## Life of a Python change

The C# is the source of truth. A Python pull request is a **proposal**, and it is linked to a C# pull request in the
repository that owns the class.

1. Open the Python PR. `py2cs` drafts the linked C# PR (a draft, with a report). The Python PR is **never merged before its
   C# PR**.
2. The C# PR is reviewed and merged in its own repository, as usual. Reviewers may change it.
3. Before the Python PR can be merged, the **alignment check** must pass. It generates the Python from the merged C# and
   compares it with the PR. If they differ, change the Python PR to match what was merged. Or close the Python PR and let the
   next weekly generation bring in the same change; both give the same files.
4. If the C# PR is closed without merging, close the Python PR too, with a comment saying why. Otherwise the next weekly
   generation removes the change from the Python again.

```powershell
# After the C# is merged and built (the folder holds the built oM dlls)
.venv\Scripts\python -m py2cs align --base-root <Python before the PR> --head-root src/bhom_schema --assemblies <folder with the oM dlls>
```

It exits with 0 when they match, and lists every difference otherwise (the first value is from the C#, the second from your PR).

**Breaking changes** are listed in their own section of the C# PR, which also gets the `breaking-change` label. They are:
a property removed or renamed, a property whose type changed, an enum member removed or renumbered, a class removed, and a base
class or interface removed. BHoM needs an upgrade in Versioning_Toolkit for these so old files still open. Nothing is blocked
automatically; the reviewer decides.

The weekly generation writes the Python straight from the C# and commits it to `develop`. It is not a pull request, so it never
raises a C# PR.
