param(
    [string]$VenvPath = ".venv",
    [string]$RequirementsPath = "streamlit_app\requirements.txt",
    [switch]$BuildEmbeddingIndex,
    [switch]$RunApp
)

$ErrorActionPreference = "Stop"

$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$ResolvedVenvPath = Join-Path $ProjectRoot $VenvPath
$ResolvedRequirementsPath = Join-Path $ProjectRoot $RequirementsPath
$VenvPython = Join-Path $ResolvedVenvPath "Scripts\python.exe"
$VenvActivate = Join-Path $ResolvedVenvPath "Scripts\Activate.ps1"

Set-Location $ProjectRoot

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    throw "Python was not found on PATH. Install Python first, then run this script again."
}

if (-not (Test-Path -LiteralPath $ResolvedRequirementsPath)) {
    throw "Requirements file not found: $ResolvedRequirementsPath"
}

if (-not (Test-Path -LiteralPath $VenvPython)) {
    Write-Host "Creating virtual environment at $ResolvedVenvPath"
    python -m venv $ResolvedVenvPath
}

Write-Host "Installing dependencies from $ResolvedRequirementsPath"
& $VenvPython -m pip install --upgrade pip
& $VenvPython -m pip install -r $ResolvedRequirementsPath

Write-Host ""
Write-Host "Virtual environment is ready."
Write-Host "Activate it in this terminal with:"
Write-Host "  . `"$VenvActivate`""

if ($BuildEmbeddingIndex) {
    Write-Host ""
    Write-Host "Building local CPU embedding index..."
    & $VenvPython (Join-Path $ProjectRoot "phase3_rag_prototype\build_embedding_index.py") --include-user-index
}

if ($RunApp) {
    Write-Host ""
    Write-Host "Starting ScientistMind-Agent Streamlit app..."
    & $VenvPython (Join-Path $ProjectRoot "streamlit_app\run_app.py")
}
