$ErrorActionPreference = "Stop"

$ProjectDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ProjectDir

$Python = Join-Path $ProjectDir ".venv\Scripts\python.exe"
$SourceDir = Join-Path $ProjectDir "source"
$BuildDir = Join-Path $ProjectDir "build"

function Assert-LastCommand {
    param([string]$Name)

    if ($LASTEXITCODE -ne 0) {
        throw "$Name failed with exit code $LASTEXITCODE"
    }
}

Write-Host "1. Running preprocessing..."
& $Python "$ProjectDir\preprocess.py"
Assert-LastCommand "Preprocessing"

Write-Host "2. Cleaning previous build..."
if (Test-Path $BuildDir) {
    Remove-Item $BuildDir -Recurse -Force
}

Write-Host "3. Building HTML..."
& $Python -m sphinx `
    -M html `
    $SourceDir `
    $BuildDir `
    --keep-going
Assert-LastCommand "HTML build"

Write-Host "4. Building PDF..."
& $Python -m sphinx `
    -M latexpdf `
    $SourceDir `
    $BuildDir `
    --keep-going
Assert-LastCommand "PDF build"

$HtmlPath = Join-Path $BuildDir "html\index.html"
$PdfPath = Join-Path $BuildDir "latex\TechnicalSafetyConcept.pdf"

if (-not (Test-Path $HtmlPath)) {
    throw "HTML output was not created: $HtmlPath"
}

if (-not (Test-Path $PdfPath)) {
    throw "PDF output was not created: $PdfPath"
}

Write-Host ""
Write-Host "Build completed successfully."
Write-Host "HTML: $HtmlPath"
Write-Host "PDF:  $PdfPath"