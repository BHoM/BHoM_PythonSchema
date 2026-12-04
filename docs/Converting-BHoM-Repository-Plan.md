# Plan: converting every oM class of BHoM/BHoM into `bhom_schema`

Until now the package only held the classes of test repositories (`BHoM/CSharpSchema_Test`, `BHoM/DataSchema_Toolkit`) and the five
base classes they import from `BHoM.dll`. This plan adds the whole of [BHoM/BHoM](https://github.com/BHoM/BHoM) (`C:\Github\BHoM`):
`BHoM.dll` and its 29 oM assemblies, about 1,200 public classes, interfaces and enums (Structure_oM alone has about 235 source files).

It builds on two existing guides and does not repeat them:

- [Converting-All-oM-Classes.md](Converting-All-oM-Classes.md): the trial run into `_output` and checks 1 to 7.
- [Generating-the-Real-Package.md](Generating-the-Real-Package.md): the real run into `src/bhom_schema`, the success criteria and the commit.

What is new here is everything that changes once **the main BHoM repository** is in scope: decisions, the repository configuration,
the CI, scale, and the documentation.

## 1. Decisions to take first

| # | Decision | Recommendation | Why |
|---|---|---|---|
| D1 | May a Python pull request raise a linked C# pull request in BHoM/BHoM? | **No, not in the first stage.** Convert BHoM/BHoM, but keep it out of the list of repositories C# pull requests may be raised in | Today one file, `Converted-repositories.txt`, means both "convert this" and "C# PRs may be raised here". Adding BHoM/BHoM to it would let any Python PR touching e.g. `Structure_oM/Elements/Bar.py` open a draft in the main repository. That needs the agreement of the BHoM maintainers and the App installed on BHoM/BHoM |
| D2 | Include `Test_oM`? | **Yes** | BHoM_JSONSchema has it, and the two repositories should list the same types (check 2) |
| D3 | Which C# branch is converted? | `develop` of BHoM/BHoM, as for the other repositories | The weekly generation already clones `develop` |
| D4 | Publish to real PyPI once BHoM/BHoM is in? | **Later**, as its own step (section 9). Keep TestPyPI for alphas and releases until the package has run a few weekly cycles | [Workflows.md](Workflows.md) already names this as the trigger for real PyPI |
| D5 | How does the first, very large drop land? | **Through the weekly generation workflow** (commit straight to `develop`), not a pull request holding 1,300 files | See section 6: a Python PR would start the alignment and linked-PR machinery for every file |

D1 decides most of section 4. The rest of the plan assumes the recommendations.

## 2. Phase 0: local prerequisites

Found while preparing this plan (2026-12-03): the generator in `.ci/generation/PythonSchemaGeneration/bin` still held the
`BHoM.dll` of 2026-09-18 while `%ProgramData%\BHoM\Assemblies` held the one of 2026-11-24, so every run stopped with
`FileLoadException: Could not load file or assembly 'BHoM, Version=10.0.0.0'` (the same assembly name loaded twice from two paths).
Rebuilding the generator then failed, because `JsonSchema_oM.dll` and `JsonSchema_Engine.dll` are no longer installed.

1. Build, in this order, from `develop`: `C:\Github\BHoM\BHoM.sln`, `BHoM_Engine`, `JSONSchema_Toolkit`. Their post-build steps copy the
   dlls to `%ProgramData%\BHoM\Assemblies`.
2. Rebuild the generator so its own copies of `BHoM.dll` and the other references match:

   ```powershell
   dotnet build .ci/generation/PythonSchemaGeneration.sln -c Release
   ```

3. Note the commit of each repository you built; the trial results in phase 1 belong to those commits.

**Follow-up for the generator (small, worth doing in phase 2):** catch this mismatch and report it in one line ("the generator was
built against another BHoM.dll, rebuild it") instead of an unhandled exception from `TypeSelector.IsSelected`.

## 3. Phase 1: trial run on BHoM/BHoM only

Stage only BHoM/BHoM's dlls in a git-ignored folder, so toolkits installed on the machine (about 190 `_oM` dlls here) are not loaded:

```powershell
$trial = ".ci/unit-tests/_output/bhom-trial"
New-Item -ItemType Directory -Force "$trial/assemblies", "$trial/bhom_schema" | Out-Null
Copy-Item "$env:ProgramData\BHoM\Assemblies\BHoM.dll" "$trial/assemblies"
Get-ChildItem C:\Github\BHoM -Directory -Filter *_oM | ForEach-Object { Copy-Item "$env:ProgramData\BHoM\Assemblies\$($_.Name).dll" "$trial/assemblies" }
Copy-Item src/bhom_schema/__init__.py, src/bhom_schema/_version.py "$trial/bhom_schema"
Copy-Item -Recurse src/bhom_schema/_support "$trial/bhom_schema"
```

```powershell
dotnet .ci/generation/PythonSchemaGeneration/bin/Release/net8.0/PythonSchemaGeneration.dll --output .ci/unit-tests/_output/bhom-trial/bhom_schema --assemblies .ci/unit-tests/_output/bhom-trial/assemblies --repos BHoM/BHoM --manifest .ci/unit-tests/_output/bhom-trial/manifest.json --report .ci/unit-tests/_output/bhom-trial/report.txt --baseline-warnings .ci/generation/warnings-baseline.txt
```

Then run checks 1 to 7 of [Converting-All-oM-Classes.md](Converting-All-oM-Classes.md) against this folder, with two changes:

- **Check 2** (type list against BHoM_JSONSchema): restrict the comparison to the 30 BHoM/BHoM folders. Every difference inside them
  is a finding, since both repositories now read the same assemblies.
- **Check 6** (Python to C# round trip): run it here, not as optional. Linked C# PRs into BHoM/BHoM come later (D1), and they depend on
  `py2cs` reading these classes correctly. Compile the drafts of at least `Geometry_oM`, `Structure_oM` and `BHoM`.

Record the results in a table like section 5 of the trial guide: types available and generated, modules that import, Pyright errors,
structural problems, warnings by kind, run time.

**Expected warnings.** The current `warnings-baseline.txt` has only two kinds. The trial of 2026-10-26 on all installed assemblies found
more kinds, and several come from BHoM/BHoM itself, so expect the baseline check to fail and list them:

| Kind | Likely source in BHoM/BHoM | Expected decision |
|---|---|---|
| .NET type mapped to `Any` | `System.Type`, `System.IComparable`, `System.Drawing.Color` in `Graphics_oM`, `Programming_oM`, `Data_oM` | Accept; check that `Color` gets a real mapping, it is common in user data |
| Default that cannot be written, field required | `System.RuntimeType` defaults in `Programming_oM` / `Base` | Review each; required fields change how users build objects |
| Generic type cannot be instantiated for defaults | `Quantity<T>` in `Quantities_oM`, `PriorityQueue<T>` in `Data_oM` | Accept, list them in the release notes |
| Collection default with complex items replaced by an empty one | a few `Structure_oM` and `Environment_oM` defaults | Review each; fix in the generator if the default matters |

Exit: every module imports, Pyright strict reports 0 errors, the structural comparison reports 0 problems, and every warning kind
has a decision.

## 4. Phase 2: generator and `py2cs` fixes

For each problem phase 1 finds, the existing rule applies: fix the generator (or `py2cs`), add a regression type to
`.ci/unit-tests/csharp/Fixtures/FixtureAlpha_oM/Hardening.cs`, regenerate the goldens, never hand-edit generated files. Things to
check on this corpus in particular:

1. **Name clashes inside one assembly folder.** `BHoM.dll` has `BH.oM.Base`, `BH.oM.Base.Attributes`, `BH.oM.Base.Debugging` and more;
   check that no two types map to the same file, and that a class named like a Python keyword or a stdlib module still imports.
2. **Cross-assembly imports and cycles.** BHoM/BHoM is the most interconnected set (`Structure_oM` to `Physical_oM` to `Spatial_oM` to
   `Geometry_oM`). The report's "Types in reference cycles" must stay 0, or the lazy-loading fallback of the coding plan is needed.
3. **Import time** of `import bhom_schema` and of one deep class (`Structure_oM.Elements.Bar`). Measure it; if a single import pulls in
   hundreds of modules, keep `__init__.py` files empty (they are today) and note the number.
4. **The five base classes already committed** (`src/bhom_schema/BHoM/*.py`). They are regenerated as part of the whole `BHoM` folder;
   their names and fields must not change, because `DataSchema_oM`, `mapping` and `tables` import them.
5. **The mismatch message** from phase 0.

Run the C# tests and the Python tests after each fix (`.ci\unit-tests\run-all.ps1`).

## 5. Phase 3: repository configuration

With D1 as recommended, split the meaning of `Converted-repositories.txt`:

| File | Meaning | Content |
|---|---|---|
| `Converted-repositories.txt` | Converted by the generation and the release | `BHoM/BHoM`, `BHoM/CSharpSchema_Test`, `BHoM/DataSchema_Toolkit` |
| `Linked-PR-repositories.txt` (new) | Where a linked C# pull request may be raised | `BHoM/CSharpSchema_Test`, `BHoM/DataSchema_Toolkit` |

Changes that follow:

1. `.ci/generation/py2cs/ci.py`: read the allowed list from the new file. The `--allowed-repos` argument stays, only the file name passed changes.
2. `.github/actions/linked-pr-context/action.yml` and `.github/workflows/linked-csharp-pr.yml`: pass `base/Linked-PR-repositories.txt`.
3. **A Python PR that changes a BHoM/BHoM class** must say so rather than be silently ignored: `py2cs repos` already resolves the
   repository of each changed class, so make the linked-PR step write "BHoM/BHoM is converted but not open to linked pull requests;
   raise the C# change by hand" into its PR comment, and keep the **C# alignment** check, which then fails until someone merges the
   C# change in BHoM/BHoM by hand.
4. `.ci/unit-tests/python/test_py2cs/test_workflows.py`: `test_the_main_bhom_repository_is_never_written_to` becomes "BHoM/BHoM is converted
   but not in the linked-PR list"; add "every linked-PR repository is also converted".
5. `Included-repositories.txt` already lists BHoM/BHoM; nothing to change there or in the build cache.
6. `.ci/generation/warnings-baseline.txt`: write the reviewed kinds from phase 1 with `--write-baseline`.
7. Docs that describe the two-file rule: [Workflows.md](Workflows.md) ("To add a repository to the loop ...", the "Reads / Writes" table) and the
   README.

If D1 is "yes" instead, skip the split: add BHoM/BHoM to `Converted-repositories.txt`, install the GitHub App on BHoM/BHoM, check its `develop`
is protected (the App may open PRs, never push to `develop`), and agree the review process with the BHoM maintainers first.

## 6. Phase 4: CI at the new scale

The package grows from about 50 generated files to about 1,300. Measure each before and after on a branch, using the phase 1 output:

| Step | Concern | What to do if it is too slow or too big |
|---|---|---|
| Pyright strict over `src` (pr-checks, alpha, release) | Run time and memory on 1,300 files | Keep strict; if over a few minutes, run it only on changed files in pr-checks and on everything in the weekly run |
| `py2cs check`, `align`, `plan`, `notes` | They read the whole package with `read_package` | Profile `read_package`; restrict `align` to the changed classes (it already generates only those) |
| pytest JSON round trip against BHoM_JSONSchema | Now covers many more types | Parametrise per assembly so failures are readable |
| Weekly generation | A first commit of 1,300 files | One-off; later weeks only carry the C# changes of the week |
| Wheel | Size and install time | Check the wheel stays a few MB; no change expected |

Also check that `.gitattributes` keeps line endings stable, because a line-ending flip on 1,300 files makes the weekly diff unreadable.

## 7. Phase 5: landing it

Order matters, because a Python PR that changes `src/bhom_schema` starts the alignment check and the linked-PR workflow for every file.

1. **PR A (no generated files):** the generator and `py2cs` fixes of phase 2, the configuration of phase 3, the CI changes of phase 4,
   and the doc updates of phase 6. pr-checks must be green. Merge it.
2. **Dry run** of the weekly generation from the Actions tab (`dry_run` ticked). Read the attached report: the type count, the loaded
   assemblies (all 30 of BHoM/BHoM) and the warning kinds must match phase 1.
3. **Live run** of the weekly generation. It commits the new classes straight to `develop` with the workflow token, which starts no other
   workflow. Check the commit: only new files under `src/bhom_schema/<BHoM/BHoM assemblies>`, plus `BHoM/` gaining files; nothing under
   `_support`, `mapping`, `tables` or `DataSchema_oM` changes.
4. The next daily **alpha** publishes it to TestPyPI. Install it in a clean environment and run the smoke test of section 8.
5. Watch the next two weekly runs: each diff should only hold the C# changes of that week in BHoM/BHoM.

## 8. Phase 6: users, docs and downstream code

1. **Smoke test** in a clean virtual environment from TestPyPI: build a `Structure_oM` `Bar` with a `Geometry_oM` `Line`, dump it to JSON,
   load it back, and load a JSON file written by BHoM in C# (one from BHoM_JSONSchema's examples or from a Grasshopper export).
2. **`DataSchema_oM`, `mapping`, `tables`**: run their tests unchanged; they import only `bhom_schema.BHoM` base classes, which must be stable.
3. **Docs to update**: README (the "Changing the Python classes" rules apply to BHoM/BHoM classes, except that no linked PR is raised),
   [Generating-the-Real-Package.md](Generating-the-Real-Package.md) section 0 ("Current state"), [Workflows.md](Workflows.md) (the repository
   list in the opening lines and the diagram), [User-Guide-2-Extending-The-Schema.md](User-Guide-2-Extending-The-Schema.md) (users can now reuse
   e.g. `Geometry_oM.Point` instead of writing their own), and [Converting-All-oM-Classes.md](Converting-All-oM-Classes.md) (its remark that there is
   no repository filter is out of date since `--repos`).
4. **Agent skills and notebooks** in `databricks/genie-code` and `.ci/unit-tests/notebooks`: add a pointer to the BHoM/BHoM classes where they
   say only DataSchema classes exist, and republish the skills with `publish.py`.

## 9. Phase 7: release

1. Run *Release* with `dry_run` for the current BHoM version, read the release notes (the first notes with BHoM/BHoM will list about 1,200 added
   classes and no breaking changes; any breaking change means a base class moved, see phase 2 item 4).
2. Release for real when the BHoM maintainers agree.
3. Real PyPI (D4): add a pending publisher for `release.yml` on pypi.org, an environment `pypi`, and a publish job next to `publish-testpypi`.
   Alphas stay on TestPyPI.

## 10. Phase 8: final test build

Before each PR of this plan is opened, and once more after the weekly generation has committed the classes:

```powershell
dotnet build .ci/generation/PythonSchemaGeneration.sln -c Release
```

```powershell
.ci\unit-tests\run-all.ps1
```

```powershell
.venv\Scripts\python -m pip install -e ".[dev]"
```

```powershell
.venv\Scripts\python -m pip wheel . --no-deps -w .ci/unit-tests/_output/wheel
```

All four must succeed with no errors; `run-all.ps1` covers NUnit, pytest and Pyright.

## 11. Risks

| Risk | Effect | Mitigation |
|---|---|---|
| Linked C# PRs reach the main repository too early | Draft PRs opened in BHoM/BHoM without the maintainers' agreement | D1 and the split list of phase 3; a test pins the list |
| A toolkit installed on the build machine leaks in | Types from other repositories appear in the package | `--repos` from `Converted-repositories.txt` (already in the workflows); the dry-run report lists loaded assemblies |
| The base classes change shape | `DataSchema_oM`, `mapping`, `tables` and users' code break | Phase 2 item 4; the release notes list breaking changes first |
| CI becomes too slow | Pull requests wait | Phase 4 measurements before landing |
| A new C# construct appears in BHoM/BHoM later | The weekly run fails on a new warning kind | That is the intended behaviour of the baseline; review and update it |
| Required fields where C# has a default | Python users must pass values C# users do not | Listed in the warnings; fix in C# where the default is a C# oddity (as with `DFMACategory`) |

## 12. Done when

1. `develop` holds every class of BHoM/BHoM's `develop`, generated by the weekly workflow, and the second weekly run after it only
   carries that week's C# changes.
2. All modules import, Pyright strict reports 0 errors, the structural comparison reports 0 problems, and the type list equals
   BHoM_JSONSchema's for the 30 BHoM/BHoM folders.
3. No linked C# pull request can be raised in BHoM/BHoM (unless D1 was "yes"), and a test checks it.
4. pr-checks, the alpha and a dry-run release are green, and the final test build of phase 8 passes.
5. The docs listed in phase 6 describe the new state.
