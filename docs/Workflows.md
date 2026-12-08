# GitHub workflows

These workflows run the loop between this repository and the repositories that own the C# classes, and make releases. The classes of
the repositories in `Converted-repositories.txt` are converted: [BHoM/BHoM](https://github.com/BHoM/BHoM),
[BHoM/CSharpSchema_Test](https://github.com/BHoM/CSharpSchema_Test) (a repository made for testing) and
[BHoM/DataSchema_Toolkit](https://github.com/BHoM/DataSchema_Toolkit). **Linked C# pull requests are only raised in the repositories in
`Linked-PR-repositories.txt`** (CSharpSchema_Test and DataSchema_Toolkit); no other repository is ever written to, BHoM/BHoM included.
BHoM_Engine and JSONSchema_Toolkit are only cloned and built (read only) because the generator needs them.

## How they fit together

```
 C# repositories (BHoM, BHoM_Engine, JSONSchema_Toolkit: read only; CSharpSchema_Test, DataSchema_Toolkit: get linked pull requests)
       │                                                            ▲
       │ cloned + built                                             │ draft PR "python-schema/pr-<N>"
       ▼                                                            │
┌──────────────────────────────┐   commit straight to develop   ┌───┴───────────────────────┐
│ python-schema-generation.yml │ ─────────────────────────────► │      linked-csharp-pr.yml │
│ Saturday 4 AM UTC, or manual │                                │ (see below)               │
│ C# ──► src/bhom_schema       │                                └───────────────────────────┘
└──────────────┬───────────────┘
               │ develop (regenerated every week)
               ▼
   a person changes src/bhom_schema on a branch and opens a pull request to develop
               │
               ├────────────────────────────────────────────┐
               ▼                                            ▼
┌──────────────────────────────┐              ┌─────────────────────────────────────────────────┐
│ pr-checks.yml                │              │ linked-csharp-pr.yml                            │
│ on every PR to develop       │              │ on a PR that changes src/bhom_schema            │
│ build, NUnit, pytest,        │              │                                                 │
│ Pyright; py2cs check;        │              │ one job: raise or update the draft, and add     │
│ C# alignment status (own job,│              │ a comment on the Python PR with its link        │
│ after the tests)             │              │                                                 │
│ writes only the build cache  │              │ PR closed:  linked-csharp-pr-close.yml          │
│ of its own PR                │              │                                                 │
└──────────────┬───────────────┘              │                                                 │
               │ when the run completes       │                                                 │
               ▼                              └─────────────────────┬───────────────────────────┘
┌──────────────────────────────┐                                    │ the C# draft is reviewed and merged in C#
│ build-cache.yml              │                                    ▼
│ gate (ubuntu): is the        │                  next weekly generation: the C# is the source of truth,
│ current state on develop?    │                  so src/bhom_schema ends up matching the merged C#
│ if not, refresh (windows):   │
│ build from develop and save  │
│ the cache on develop, where  │
│ every PR can read it         │
└──────────────────────────────┘

 Every day:
┌──────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ alpha-release.yml   develop moved since tag alpha-latest? ─► stamp X.Y.0aYYMMDDHHmm ─► pytest,       │
│                     Pyright ─► wheel ─► TestPyPI (trusted publishing) ─► move tag alpha-latest       │
└──────────────────────────────────────────────────────────────────────────────────────────────────────┘

 End of a milestone, by hand:
┌──────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ release.yml  (input X.Y, dry run by default)                                                         │
│ job build:  clone + build ─► generate --release X.Y ─► verify + Pyright ─► wheel + notes             │
│             not a dry run: branch vX.Y, tag vX.Y.0, GitHub Release (wheel + notes)                   │
│ job publish-testpypi (not a dry run): the wheel ─► TestPyPI, by trusted publishing                   │
└──────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

Order in one line: **generation** (weekly) → a Python **pull request** → **pr-checks** and **linked-csharp-pr** run side by side → the C#
draft is merged → the next **generation** brings the Python back in line → **release** (by hand) freezes it as `vX.Y`. After each
**pr-checks** run, **build-cache** saves the built C# repositories on `develop` when they changed, so the next pull request does not build them.

## The workflows

| Workflow | When | What it does |
|---|---|---|
| [python-schema-generation.yml](../.github/workflows/python-schema-generation.yml) | Every Saturday at 4 AM UTC, and by hand | Clones and builds the C# repositories, generates `src/bhom_schema` from the C#, checks it, and commits it straight to `develop`. Not a pull request. A class that cannot be converted, or does not import, is skipped with the classes that use it; if another check fails, nothing is committed |
| [pr-checks.yml](../.github/workflows/pr-checks.yml) | Every pull request to `develop` | Two jobs. **Build and tests**: installs the built assemblies of the repositories in `Included-repositories.txt` (the shared action `.github/actions/bhom-assemblies` keeps a build cache with one entry per repository, keyed by its commit, its dependencies' keys and the build tools, so only a changed repository and what depends on it are rebuilt), clones BHoM_JSONSchema read only as the test oracle for the JSON, runs `run-all.ps1` (build, NUnit, pytest, Pyright) and, for a PR that changes `src/bhom_schema`, `py2cs check`. **C# alignment run**: after the first job (so a changed C# repository is built once), and even when its tests fail; for such a PR, builds the generator and runs `py2cs align`, then posts the commit status **C# alignment**: green when the classes match the merged C# (or none changed), **pending** while they differ and a linked C# pull request is still open, red when they differ and none is open. Only red fails the job, so an open C# pull request sends nobody a failure email. See "The alignment check" |
| [build-cache.yml](../.github/workflows/build-cache.yml) | After every run of `pr-checks.yml` from this repository, and by hand on `develop` | A cache saved by a pull request is only visible to that pull request. **Does develop need a refresh?** (ubuntu, a few seconds) plans the build and looks for the current state among the caches of `develop`. When it is missing, **Build and save on develop** clones and builds the changed repositories from `develop`, never from the pull request, and saves the cache where every pull request can read it |
| [linked-csharp-pr.yml](../.github/workflows/linked-csharp-pr.yml) | A pull request that changes `src/bhom_schema`, and by hand | One job, **Raise or update draft**: finds the C# repositories the change touches, raises or updates a linked **draft** pull request in each, and comments on the Python PR with its link. A class removed in Python is removed from its C# file (the file is deleted when nothing meaningful is left), so a removal-only change gets a draft too. The shared action `.github/actions/linked-pr-context` does the finding |
| [linked-csharp-pr-close.yml](../.github/workflows/linked-csharp-pr-close.yml) | A Python pull request that changes `src/bhom_schema` is closed, and by hand | Closes the linked C# draft with a comment when the Python PR was closed unmerged, or only comments when it was merged. A separate workflow so that nothing of it shows on an open pull request |
| [release.yml](../.github/workflows/release.yml) | By hand only (dry run by default) | Regenerates with `--release X.Y`, checks, builds the wheel and the release notes; when not a dry run, pushes branch `vX.Y` and tag `vX.Y.0`, creates the GitHub Release and publishes to TestPyPI. See "Making a release" |
| [alpha-release.yml](../.github/workflows/alpha-release.yml) | A push to `develop` that changes the package, every day at 6 AM UTC, and by hand (dry run by default) | Publishes `develop` as it is, as the pre-release `X.Y.0aYYMMDDHHmm`, to TestPyPI. No C# build. Skipped when `develop` has not moved since the last alpha. See "Making an alpha release" |

## What each one reads and writes

| | Reads | Writes |
|---|---|---|
| Generation | `Included-repositories.txt` (what to build), `Converted-repositories.txt` (what to convert), `.ci/generation/warnings-baseline.txt` | `src/bhom_schema` on `develop`; a class that cannot be converted or does not import is skipped, with the classes that use it, and listed in the log |
| PR checks | the same, and the build cache of its pull request or of `develop` | the build cache of its own pull request, which no other pull request sees |
| Build cache | `Included-repositories.txt`, the `dependencies.txt` of each C# repository, and the caches of `develop` | the build cache on `develop` |
| Linked C# PR | `Linked-PR-repositories.txt`, `Converted-repositories.txt` | a branch `python-schema/pr-<N>` and a draft PR in the C# repository, and one comment on the Python PR |

`Linked-PR-repositories.txt` is the list of repositories a C# pull request may be raised in. A Python class names its own
repository (`__bhom__["repo"]`), so without that list a pull request could aim at any repository the GitHub App can reach. A class of a
repository that is converted but not in that list (BHoM/BHoM) is not an error: the run lists it in its summary, "make the C# change by hand",
and raises nothing for it. To add a repository to the loop, add it to the three text files (`Included-repositories.txt` so it is built,
`Converted-repositories.txt` so it is converted, `Linked-PR-repositories.txt` so it gets linked pull requests), and install the App on it.
To convert a repository without linked pull requests, add it to the first two only.

## One-time setup

Someone with admin rights on the organisation does this once.

1. **A GitHub App** that can push a branch and open pull requests. Permissions: *Contents: read and write*, *Pull requests: read and
   write*, *Metadata: read*. Install it on **BHoM_PythonSchema and the repositories in `Linked-PR-repositories.txt` only** (CSharpSchema_Test and DataSchema_Toolkit). A repository outside the installation
   cannot get a token, so the App cannot write to it.
2. **Credentials** in this repository (Settings, Secrets and variables, Actions): secrets `BHOM_APP_ID` and
   `BHOM_APP_PRIVATE_KEY` (the whole `.pem` text). The organisation may already hold both under these names for other workflows; a repository secret overrides it.
3. **`develop` must accept the weekly commit.** The generation pushes to `develop` with the workflow's own token. If `develop` is
   protected and requires pull requests, allow `github-actions[bot]` (or the App) to bypass that rule.
4. **Actions** are enabled, and the default workflow permissions can stay read-only: each workflow asks for what it needs.

## Running things

### Example: from a new Python field to a published package

This follows one change through every workflow: a property `NumberOfLifts` added to the existing class `Building`, in
`src/bhom_schema/DataSchema_oM/Building.py`. The class belongs to `BHoM/DataSchema_Toolkit` (its `__bhom__["repo"]`), which is in
`Linked-PR-repositories.txt`. Say the Python pull request gets the number 42. User guide 2 describes the same journey for the
person proposing the change; this is what the workflows do at each step.

```mermaid
sequenceDiagram
    actor A as Author
    participant PY as BHoM_PythonSchema
    participant CS as DataSchema_Toolkit
    participant T as TestPyPI
    A->>PY: 1-2. Open Python PR #42 (NumberOfLifts on Building)
    PY->>CS: linked-csharp-pr.yml opens draft C# PR "Python schema #42: Building"
    PY-->>A: Build and tests green, C# alignment pending, comment links the draft
    A->>CS: 3. Ask for a review
    CS->>CS: reviewed, ready for review, merged into develop
    A->>PY: 4. Re-run all jobs on #42
    PY-->>A: C# alignment green
    A->>PY: 5. Merge #42 into develop
    PY->>CS: linked-csharp-pr-close.yml comments on the C# PR
    PY->>T: 6. alpha-release.yml publishes 10.0.0aYYMMDDHHmm
    Note over PY: 7. Next weekly generation: Building.py already matches the C#
```

**1. Change the Python on a branch.** Add the field with a default and a description:

```python
    NumberOfLifts: Annotated[int | None, DisplayText('Number of lifts')] = Field(default=None, description='Number of passenger and goods lifts serving the building, each shaft counted once. Aliases: number of elevators, lift count, lifts.')
```

Check it before pushing. This is the same check that the pull request runs:

```powershell
$env:PYTHONPATH = ".ci/generation"
.venv\Scripts\python -m py2cs check --root src/bhom_schema
```

**2. Open the pull request to `develop`.** Two workflows start side by side:

| Workflow | What happens | Expected result |
|---|---|---|
| `pr-checks.yml`, job **Build and tests** | Builds, runs every test, and runs `py2cs check` on the changed classes | Green |
| `pr-checks.yml`, job **C# alignment run** | Builds `DataSchema_Toolkit` from its `develop`, generates `Building` from it and compares it with the pull request | The job is green, and the status **C# alignment** is **pending** (yellow): the C# has no `NumberOfLifts` yet and its pull request is open. No failure email is sent |
| `linked-csharp-pr.yml` | Drafts the C# change in `DataSchema_oM/Building.cs`, pushes it to the branch `python-schema/pr-42` of `DataSchema_Toolkit`, opens a **draft** pull request titled `Python schema #42: Building`, and comments on #42 with its link | A comment "Draft C# pull request: ..." on #42 |

Every new commit pushed to the branch runs both workflows again and updates the same C# draft.

**3. Review and merge the C# pull request.** In `DataSchema_Toolkit`, a reviewer reads the drafted property and may change it (for
example a better description), marks the draft ready for review, lets the repository's own checks run, and merges it into `develop`.
Nothing tells this repository that the merge happened.

**4. Re-run the checks of the Python pull request.** On #42, open **Checks** and click **Re-run all jobs**. The alignment now builds
the merged C# and the status **C# alignment** turns green. If the reviewer changed the C#, it turns red and the log lists the differences
(the first value is the C#, the second the pull request): copy the change into the Python and push, which runs the checks again.

**5. Merge the Python pull request into `develop`.** `linked-csharp-pr-close.yml` then adds a comment to the merged C# pull request.
When a Python pull request is closed without merging, it closes the C# draft instead.

**6. The package is published again, with nothing done by hand.** The merge is a push to `develop` that changes `src/bhom_schema`, so
`alpha-release.yml` starts. It stamps a version made of the BHoM version and the UTC time (for example `10.0.0a2612081430`), checks
that every module imports, runs the tests that need no C# and Pyright, builds the wheel and publishes it to TestPyPI. A few minutes after
the merge, a notebook gets the new property with:

```python
%pip install --upgrade --pre --no-cache-dir --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ "bhom-schema[mapping]"
```

**7. The next weekly generation changes nothing.** `python-schema-generation.yml` regenerates `src/bhom_schema` from the C#, which now
has `NumberOfLifts`. The Python already matches it, so `Building.py` is left as it is. Had the Python been merged without its C#
(step 4 prevents this), the generation would have removed the property again.

### Running a workflow by hand

- **The weekly generation:** run *Python schema generation* from the Actions tab (*Run workflow*). With `dry_run` ticked it generates
  and checks but does not commit; the generation report is attached to the run.
- **The linked C# pull request, on GitHub:** run *C# PR* with the number of an open Python pull request. With `dry_run` ticked (the
  default) it makes the App token for each repository and prints what it would do, which proves the installation and permissions.
  Unticked, it pushes `python-schema/pr-<N>` and opens or updates the draft, as in step 2.
- **The linked C# pull request, on a laptop, without writing anything.** In a scratch copy of `src/bhom_schema`, change a class, then
  (with the C# repository cloned next to this one):

  ```powershell
  $env:PYTHONPATH = ".ci/generation"
  $env:PY2CS_PATCHER = ".ci/generation/PythonSchemaGeneration.Patcher/bin/Release/net8.0/PythonSchemaGeneration.Patcher.dll"
  .venv\Scripts\python -m py2cs plan --base-root <before>/bhom_schema --head-root <after>/bhom_schema --clones-parent C:\Github --allowed-repos Linked-PR-repositories.txt --converted-repos Converted-repositories.txt --only-repo BHoM/DataSchema_Toolkit --python-pr BHoM/BHoM_PythonSchema#42 --out plan
  .venv\Scripts\python -m py2cs pr --plan-dir plan --repo BHoM/DataSchema_Toolkit --python-repo BHoM/BHoM_PythonSchema --python-pr 42 --dry-run
  ```

  Without a token the dry run is offline: it prints the branch, the files, the pull request title and the labels, and never calls GitHub.
  It does not write into the clone.
- **An alpha:** run *Alpha release* with `dry_run` ticked to check and build without publishing, or unticked to publish at once (see
  "Making an alpha release").

## Making a release

Run *Release* from the Actions tab at the end of a milestone, with the BHoM version as `Major.Minor` (for example `10.0`). It is a dry run
by default: it builds the C# repositories, regenerates with `--release 10.0`, checks the result, builds the wheel and writes the release notes,
and attaches them to the run. The generator stops the run when `10.0` is not the assembly version it read from `BHoM.dll` (or from another assembly when that is missing). Untick `dry_run` to:

1. commit the regenerated classes to a new branch `v10.0` and tag `v10.0.0` (a release is never made twice; an existing branch or tag stops the run);
2. create a GitHub Release with the wheel and the release notes (`python -m py2cs notes`: the breaking changes first, then the added, removed and changed classes);
3. publish the wheel to TestPyPI.

TestPyPI is reached with trusted publishing, so no password or token is stored. Set it up once, by an administrator:

- On test.pypi.org, add a pending publisher for the project `bhom-schema` with this repository, the workflow `release.yml` and the environment `testpypi`.
- In the repository settings, create the environment `testpypi` (it can require a reviewer).

Real PyPI is added the same way when BHoM/BHoM is in scope. The branch `v10.0` is left alone afterwards.

**Right after a release, bump the BHoM version on `develop`** to the next `Major.Minor`. The next weekly generation then writes it into `_version.py`. Until then
the alpha workflow fails on purpose: an alpha of `10.0` would sort below the release `10.0.0`, so `--pre` users would be served the old release.

## Making an alpha release

Alphas are made by `alpha-release.yml` when a change to `src/bhom_schema` or `pyproject.toml` is pushed to `develop` (a merged pull request), and every day at 6 AM UTC (the
weekly generation pushes with the workflow token, which starts no workflow, so the daily run picks it up), so nothing is done by hand. Python users install the
latest alpha with `pip install --pre bhom-schema`; without `--pre` they get the release. pip has no `--alpha` option.

- **Source.** `develop` as it is. Nothing is regenerated and no C# is built; `develop` is regenerated weekly and takes pull requests in between.
- **Version.** `python -m py2cs alpha-version` takes the BHoM version from `_version.py` and adds the UTC time: `10.1.0a2611031430`. Several alphas a day are fine, they order by time.
  The version is stamped in the runner's checkout only and never committed, so `develop` keeps `10.1.0.dev0`. It fails when the tag `v10.1.0` already exists (see the bump above).
- **Skip.** The tag `alpha-latest` points at the commit of the last published alpha. When `develop` is still there, the run does nothing, unless *force* is ticked.
- **Checks.** Every module imports, the tests that need no C# assemblies, Pyright, and the wheel carries the stamped version.
- **Publish.** The wheel goes to TestPyPI with trusted publishing, through the environment `testpypi-alpha`; then `alpha-latest` moves to the published commit. There is no GitHub Release and no tag per alpha.

Run it by hand from the Actions tab with `dry_run` ticked (the default) to check and build without publishing, or unticked to publish a merge at once.
It shares one concurrency group with the weekly generation and the release, so it never packages a half-pushed `develop`.

TestPyPI is set up once, by an administrator, for both the release and the alpha. On the repository, create the environments `testpypi` and `testpypi-alpha`
(Settings, Environments). On test.pypi.org, sign in with two-factor authentication, open *Your account*, *Publishing*, and add two pending publishers for the project
`bhom-schema`, owner `BHoM`, repository `BHoM_PythonSchema`: workflow `release.yml` with environment `testpypi`, and workflow `alpha-release.yml` with environment `testpypi-alpha`.
A publisher is bound to one workflow file, so both are needed. After the first upload, check that both are listed under the project's *Publishing* and add the other maintainers as owners.

## When is a Python pull request ready?

A Python PR is a proposal: it is ready once its linked C# pull request is merged. The status **C# alignment**, posted by `pr-checks.yml`, is
the check for that. It is pending until the Python equals what the C# `develop` generates, and green after. Nothing tells this repository when
a C# PR is merged, so after the merge **re-run the checks by hand** (Re-run all jobs on the PR page). The comment that `linked-csharp-pr.yml`
leaves on the Python PR links the C# draft. To stop a Python PR being merged first, make the status **C# alignment** a required check on
`develop` (Settings, Branches). A pending required check blocks the merge just as a failed one does. Require the status, not the job
**PR / C# alignment run**, which is green while it waits.

## The alignment check

`pr-checks.yml` runs `py2cs align` for a PR that changes `src/bhom_schema`. It generates the Python for the changed classes from
the C# `develop` branches it has just built, and compares it with the PR. Then it posts the commit status **C# alignment**:

```mermaid
flowchart TD
    S["A push to a Python PR"] --> C{"Does it change<br/>src/bhom_schema?"}
    C -- "no" --> G1["Status green"]
    C -- "yes" --> A{"py2cs align:<br/>do the classes match<br/>the merged C#?"}
    A -- "yes" --> G2["Status green"]
    A -- "no" --> O{"Is a linked C# PR<br/>still open?"}
    O -- "yes" --> P["Status pending, job green<br/>(no email)"]
    O -- "no" --> R["Status red, job red<br/>(email: a real difference)"]
    P -. "C# PR merged,<br/>Re-run all jobs" .-> S
```


| `py2cs align` | A linked C# pull request (`python-schema/pr-<N>` in a repository of `Linked-PR-repositories.txt`) | Status | Job |
|---|---|---|---|
| No class changed, or the classes match | Not looked up | Green | Green |
| The classes differ | At least one is still open | **Pending**: "waiting for the linked C# pull request to be merged" | Green, so no failure email |
| The classes differ | None is open (merged, closed, or never raised, as for a class of BHoM/BHoM) | Red | **Red**, with the differences in the log |

A difference is expected while the C# pull request is open, because the rule is that a Python PR is a proposal and is only merged after
its C# PR. After the C# PR is merged, re-run the checks. The job summary says which case applied and links the open C# pull requests.
A pull request from a fork gets a read-only token, so it posts no status; its job is red on any difference, as forks get no linked pull request.

## Safety

- The App token is made for one repository at a time and passed only to the step that needs it, through the environment. It is never
  printed, and error messages never contain it.
- The tooling (`py2cs` and the patcher) is taken from the **pull request**, so a fix to it works on the same pull request. That means
  anybody who can push a branch to this repository can run code with the App token, which they could already do by editing the workflow
  file itself; forks get nothing. What keeps this safe is the repository's own access: only trusted people have write access, the App
  token is made for one repository at a time, and the `develop` branch of every C# repository is protected, so the App can open pull requests
  but not push to `develop` (see "Protect the develop branch of the C# repository" in [Testing-On-GitHub.md](research/Testing-On-GitHub.md)).
  The Python before the change, and the list of repositories a C# pull request may be raised in, still come from the base branch.
- A pull request from a fork gets no linked pull request, because forks never receive the secrets.
- The linked-PR workflow has no `push` trigger, so the weekly generation commit can never start it.
- `.ci/generation/warnings-baseline.txt` lists the known kinds of generator warning. A new kind fails the weekly run, which means a
  change in BHoM that the generator does not handle yet. Review it, then update the baseline with `--write-baseline`.
