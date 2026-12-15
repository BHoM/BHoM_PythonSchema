# Generating the real `bhom_schema` package

[Converting-All-oM-Classes.md](Converting-All-oM-Classes.md) is a **trial run** into the git-ignored `_output` folder. This guide
is the **real run**: the generated classes land in `src/BH` (and the type index in `src/bhom_schema/_index`), the package that Python projects install, and you commit
them. All commands are PowerShell, run one at a time from the repository root.

## 0. Current state: BHoM/BHoM and the repositories in `Converted-repositories.txt`

`src/BH` holds the classes of the repositories listed in `Converted-repositories.txt`: every oM class of
[BHoM/BHoM](https://github.com/BHoM/BHoM) (about 1,150), [CSharpSchema_Test](https://github.com/BHoM/CSharpSchema_Test) and
[DataSchema_Toolkit](https://github.com/BHoM/DataSchema_Toolkit). The weekly generation writes them; see
[Converting-BHoM-Repository-Plan.md](Converting-BHoM-Repository-Plan.md) for how BHoM/BHoM was added and how to run that generation at once.
The `--repos` option chooses the repositories: it converts the assemblies whose description points at them, and their dependencies. A run
with `--repos` only cleans up the classes of the assemblies of those repositories. A class that cannot be converted is skipped, with the classes that
use it, and the report says why.

To convert only CSharpSchema_Test on a laptop,

build it (`dotnet build CSharpSchema_Test.sln -c Release -p:SkipAssemblyCopy=true`), copy its dlls with `BHoM.dll` and
`Quantities_oM.dll` into an empty folder, then:

```powershell
dotnet .ci/generation/PythonSchemaGeneration/bin/Release/net8.0/PythonSchemaGeneration.dll --output src --assemblies <folder> --repos BHoM/CSharpSchema_Test
```

The rest of this guide describes a run over every installed assembly. The weekly generation instead passes `--repos` with the list of
`Converted-repositories.txt`; do the same on a laptop to get what CI gets.

## 1. Read this first: what a real run does

- It writes about 1,250 files: one `.py` per C# type under `src/BH/<C# namespace path>/` (no `__init__.py`), and one `src/bhom_schema/_index/<Assembly>.py` per assembly, the type index that `type_info` reads. The rest of
  `src/bhom_schema` (`_support`, `__init__.py`, `mapping`, `tables`) is hand-written and is never touched.
- On every run it **deletes** the class files that the type index listed for the assemblies it wrote and that are no longer generated, so removing a C# type
  removes its Python file. A class file counts as generated when the type index lists it; anything you hand-edit in one is lost, so never edit generated files.
- The input is whatever is compiled in `%ProgramData%\BHoM\Assemblies` on this machine. That folder holds every BHoM toolkit you
  have built, at whatever commit you built it, so a local run is only as current and as clean as your last builds.
- The generator needs no internet.

### Known limits of the generated package

The trial run (see section 5 of the trial guide) found four generator bugs, now fixed; a full run imports all 1,800 modules, passes
Pyright strict and the structural comparison. What remains is deliberate and shows up as warnings:

| Limit | Effect |
|---|---|
| `Overview.DFMACategory` defaults to the undefined enum value 0 in C# | The field is required in Python, and so are the fields holding a `dKoP` `Overview` or `AdministrativeInformation` (for example `UpperFloor()` needs its `AdministrativeInformation`) |
| About 16 other defaults cannot be written (for example `System.RuntimeType`) | Those fields are required |
| About 104 .NET types have no Python equivalent | Mapped to `Any`, with the C# type kept in the type index |

## 2. Before you start

1. **Build the C# you want converted.** For the main repo, build `C:\Github\BHoM\BHoM.sln`; the post-build step copies the dlls to
   `%ProgramData%\BHoM\Assemblies`. For a toolkit (for example `C:\Github\dKoP_Toolkit`), build it too. A toolkit that is not built
   is not converted.
2. **Decide the scope.** Without `--repos`, the run converts every installed assembly whose description points at
   `github.com/BHoM/` (about 70 assemblies on the trial machine). With `--repos`, only those repositories and what they reference.
   To use another organisation or a different assembly folder, use the options in section 3.
3. **Use a clean branch** off `develop`, so the result is one reviewable commit:

```powershell
git switch develop
```

```powershell
git switch -c schema-initial-generation
```

4. **Check the working tree is clean** (an untracked `docs` file is fine):

```powershell
git status --short
```

## 3. Run the conversion into `src`

Build the generator:

```powershell
dotnet build .ci/generation/PythonSchemaGeneration.sln -c Release
```

Generate straight into the package, with a manifest and report kept outside the repository's tracked files:

```powershell
New-Item -ItemType Directory -Force .ci/unit-tests/_output/real | Out-Null
```

```powershell
dotnet .ci/generation/PythonSchemaGeneration/bin/Release/net8.0/PythonSchemaGeneration.dll --output src --manifest .ci/unit-tests/_output/real/manifest.json --report .ci/unit-tests/_output/real/report.txt
```

You should see a line like `Generated 1800 of 1800 types, wrote 2033 files, 165 warnings.` in about 20 seconds.

Options when the default is not what you want:

| Option | Meaning |
|---|---|
| `--assemblies <folder>` | Read dlls from another folder instead of `%ProgramData%\BHoM\Assemblies` |
| `--org BHoM,Other` | Organisations whose assemblies are included (matched against the repo URL in each assembly description) |
| `--types A,B` | Convert only these types (a partial run: **do not** use this for the real package, it deletes nothing but gives an incomplete result) |

Open `.ci/unit-tests/_output/real/report.txt` and read the `Loaded assembly` and `Skipped assembly` lines. If a toolkit you expect
is missing, it was not built or its description has no BHoM repo URL.

## 4. Check the result

All checks run against the real package. The first three are fast.

**Count.** `Types available` and `Types generated` in the report must be equal, and the number of files in `src/BH`
should be close to the number in the summary line, less the type index modules:

```powershell
(Get-ChildItem src/BH -Recurse -Filter *.py).Count
```

**Import every module.** Save this script as `.ci/unit-tests/_output/real/import_all.py` (git-ignored), then run it:

```python
import importlib, pathlib, sys
root = pathlib.Path("src").resolve()
sys.path.insert(0, str(root))
failures = []
for path in sorted((root / "BH").rglob("*.py")):
    module = ".".join(path.relative_to(root).with_suffix("").parts)
    try:
        importlib.import_module(module)
    except Exception as error:
        failures.append((module, type(error).__name__, str(error)[:100]))
print(len(failures), "failures")
for failure in failures:
    print(failure)
```

```powershell
.venv\Scripts\python .ci/unit-tests/_output/real/import_all.py
```

**Type-check.** The repository's `pyrightconfig.json` already includes `src` in strict mode:

```powershell
.venv\Scripts\python -m pyright
```

**Structural comparison** of the C# manifest with the Python read back from the files:

```python
import sys
from pathlib import Path
sys.path.insert(0, ".ci/generation")
from py2cs.compare import compare_manifests
from py2cs.model import load_manifest
from py2cs.reader import read_package
problems = compare_manifests(
    load_manifest(Path(".ci/unit-tests/_output/real/manifest.json")),
    read_package(Path("src/bhom_schema")),
    allow_extra=False,
)
print(len(problems), "problems")
print("\n".join(problems[:40]))
```

**The existing test suite**, which now also sees the real package:

```powershell
.ci\unit-tests\run-all.ps1
```

**Determinism.** Run the generator a second time (same command as above). Then:

```powershell
git status --short
```

Nothing may change between the two runs apart from what the first run already added. If files change, the output is not
deterministic and must not be committed.

**Try it as a user.** The package is installed in editable mode in the project `.venv`, so this works immediately:

```powershell
.venv\Scripts\python -c "from BH.oM.Geometry.Point import Point; print(Point(X=1, Y=2, Z=3))"
```

## 5. Success criteria for committing

1. `Types available` equals `Types generated` in the report.
2. Every module imports (0 failures).
3. Pyright strict reports 0 errors.
4. The structural comparison reports 0 problems.
5. `run-all.ps1` finishes green, including the build step.
6. A second run produces no further changes.
7. The warning list has been read (see the warning kinds in the trial guide) and no new kind appeared.

## 6. Commit

Review the size of the change before staging; a first run adds about 1,250 new files and no edits to hand-written ones:

```powershell
git status --short | Select-String -NotMatch "^\?\? src/(BH|bhom_schema/_index)/"
```

That should print nothing except unrelated files you expect (for example your docs). If it lists a modified file under
`src/bhom_schema` other than `_index`, stop: the generator must not change them.

```powershell
git add src/BH src/bhom_schema/_index
```

```powershell
git commit -m "Generate bhom_schema from the BHoM oM"
```

A commit message hook or the repository's own conventions may require an issue reference; follow them. Push and open a pull
request only when you are ready for review, because the diff is too large to read in full: reviewers should rely on the report
and checks above plus a spot check of a few files (see check 6 in the trial guide).

## 7. Updating later

Rebuild the C# you changed, repeat section 3, then review `git diff`. The diff should contain only the types that changed in C#
(plus removals of types deleted in C#). A diff that touches many unrelated files means the installed dlls differ from the last
run, for example one toolkit built from a different branch; fix the inputs rather than committing the noise.

The weekly generation workflow (phase 8 of the plan) will do exactly this in a clean environment: clone the repositories in
`Included-repositories.txt`, build them, run this command and commit the result straight to `develop` (no pull request, since the
C# is the source of truth). Until that exists, the package is only as reproducible as the machine it was generated on, so note
the commits of the repositories you built in the pull request description.

## 8. If something goes wrong

| Symptom | Likely cause and fix |
|---|---|
| `Missing --output` | The option is `--output <folder>`, not a positional argument |
| `Generated 0 of 0 types` | `%ProgramData%\BHoM\Assemblies` is empty or the `--org` filter excludes everything; build BHoM and check `report.txt` |
| A toolkit's types are missing | The toolkit was not built, or its assembly description has no `github.com/<org>/<repo>` URL |
| Many unexpected files deleted in `git status` | The installed assemblies are a smaller set than when the package was last generated; restore with `git restore src/BH src/bhom_schema/_index` and rebuild the missing toolkits |
| Different output on every run | Do not commit; run the determinism check and report which files differ |
| You ran with `--types` by mistake | `git restore src/BH src/bhom_schema/_index` and `git clean -fd src/BH src/bhom_schema/_index`, then run without `--types` |
