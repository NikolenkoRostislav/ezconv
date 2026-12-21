param(
    [string]$Action = "build"
)

$ErrorActionPreference = "Stop"

$AppName = "ezconv"
$Entry = "main.py"
$Venv = ".venv"

if ($Action -eq "clean") {
    Write-Host "=== Cleaning build artifacts and virtual environment ===" -ForegroundColor Cyan
    Remove-Item -Recurse -Force -ErrorAction SilentlyContinue "build", "dist", "$AppName.spec", $Venv
    Write-Host "Done!" -ForegroundColor Green
    exit 0
}

Write-Host "=== [Windows] Checking system dependencies ===" -ForegroundColor Cyan

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "Installing Python via winget..."
    winget install --id Python.Python.3.12 -e --source winget
}

if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
    Write-Host "Installing FFmpeg via winget..."
    winget install --id Gyan.FFmpeg -e --source winget
}

$sofficePath = "C:\Program Files\LibreOffice\program\soffice.exe"
if (-not (Get-Command soffice -ErrorAction SilentlyContinue) -and -not (Test-Path $sofficePath)) {
    Write-Host "Installing LibreOffice via winget..."
    winget install --id TheDocumentFoundation.LibreOffice -e --source winget
}

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "`nPython was installed, please close and reopen PowerShell and run .\install.ps1 again." -ForegroundColor Yellow
    exit 0
}

Write-Host "=== [Windows] Setting up virtual environment and Python dependencies ===" -ForegroundColor Cyan
if (-not (Test-Path $Venv)) {
    python -m venv $Venv
}

& "$Venv\Scripts\python.exe" -m pip install --upgrade pip
& "$Venv\Scripts\python.exe" -m pip install -r requirements.txt pyinstaller

Write-Host "=== [Windows] Building $AppName.exe ===" -ForegroundColor Cyan
& "$Venv\Scripts\pyinstaller.exe" --noconfirm --onefile --windowed --name $AppName $Entry

Write-Host "Done! Executable is at: dist\$AppName.exe" -ForegroundColor Green