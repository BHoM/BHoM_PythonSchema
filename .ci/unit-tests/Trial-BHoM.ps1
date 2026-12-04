# Trial conversion of every oM class of BHoM/BHoM into the git-ignored _output\bhom-trial folder, then the checks:
# every module imports, the structural comparison, the type list against BHoM_JSONSchema, Pyright strict, and the
# Python to C# round trip (the drafts are compiled by the "bhom" case of RoundTripTests).
#
#   .\Trial-BHoM.ps1                                   full trial
#   .\Trial-BHoM.ps1 -JsonSchema C:\Github\BHoM_JSONSchema
#   .\Trial-BHoM.ps1 -SkipPyright -SkipRoundTrip
#
# It reads the dlls of BHoM/BHoM from %ProgramData%\BHoM\Assemblies (build C:\Github\BHoM first) and stages only those, so
# other installed toolkits are not converted. It never writes to src\bhom_schema.

param(
    [string]$BHoMRepo = "C:\Github\BHoM",
    [string]$JsonSchema = "C:\Github\BHoM_JSONSchema",
    [switch]$SkipPyright,
    [switch]$SkipRoundTrip
)

$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$trial = Join-Path $PSScriptRoot "_output\bhom-trial"
$python = Join-Path $root ".venv\Scripts\python.exe"
$generator = Join-Path $root ".ci\generation\PythonSchemaGeneration\bin\Release\net8.0\PythonSchemaGeneration.dll"
$installed = Join-Path $env:ProgramData "BHoM\Assemblies"
Set-Location $root
$env:PYTHONPATH = Join-Path $root ".ci\generation"

function Step($name, [scriptblock]$body) {
    Write-Host "`n=== $name" -ForegroundColor Cyan
    $watch = [Diagnostics.Stopwatch]::StartNew()
    & $body
    if ($LASTEXITCODE -ne 0) { throw "Stage failed: $name (exit code $LASTEXITCODE)" }
    Write-Host ("({0:N1} s)" -f $watch.Elapsed.TotalSeconds)
}

# ---- stage the dlls of BHoM/BHoM only
if (Test-Path $trial) { Remove-Item -Recurse -Force $trial -Confirm:$false }
New-Item -ItemType Directory -Force "$trial\assemblies", "$trial\bhom_schema" | Out-Null
$names = @("BHoM") + (Get-ChildItem $BHoMRepo -Directory -Filter *_oM | ForEach-Object { $_.Name })
$missing = $names | Where-Object { -not (Test-Path (Join-Path $installed "$_.dll")) }
if ($missing) { throw "Not installed in ${installed}: $($missing -join ', '). Build $BHoMRepo first." }

$names | ForEach-Object { Copy-Item (Join-Path $installed "$_.dll") "$trial\assemblies" }
Copy-Item src\bhom_schema\__init__.py, src\bhom_schema\_version.py "$trial\bhom_schema"
Copy-Item -Recurse src\bhom_schema\_support "$trial\bhom_schema"

# ---- generate (the baseline only reports here: a new warning kind is reviewed, not fatal, in a trial)
Step "dotnet build (generator and tests)" { dotnet build .ci\generation\PythonSchemaGeneration.sln -c Release --nologo -v quiet }
Step "generate BHoM/BHoM" {
    dotnet $generator --output "$trial\bhom_schema" --assemblies "$trial\assemblies" --repos BHoM/BHoM --manifest "$trial\manifest.json" --report "$trial\report.txt" --write-baseline "$trial\warnings-baseline.txt"
}
Get-Content "$trial\report.txt" -TotalCount 5

# ---- checks
Step "import, structural comparison and JSON schema type list" { & $python (Join-Path $PSScriptRoot "python\trial_checks.py") $trial $JsonSchema }

if (-not $SkipPyright) {
    '{ "include": ["bhom_schema"], "typeCheckingMode": "strict", "pythonVersion": "3.12", "extraPaths": ["."] }' | Out-File -Encoding ascii "$trial\pyrightconfig.json"
    Push-Location $trial
    try { Step "pyright strict" { & $python -m pyright --pythonpath $python } }
    finally { Pop-Location }
}

if (-not $SkipRoundTrip) {
    $drafts = Join-Path $PSScriptRoot "_output\roundtrip\bhom"
    Step "py2cs drafts" { & $python -m py2cs drafts --root "$trial\bhom_schema" --out $drafts }
    Step "Roslyn round trip (bhom)" { dotnet test .ci\generation\PythonSchemaGeneration.sln -c Release --no-build --nologo --filter "FullyQualifiedName~DraftsCompileAndReflectBack" }
}

Write-Host "`nTrial passed. Output in $trial" -ForegroundColor Green
