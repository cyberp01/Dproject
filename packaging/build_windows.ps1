$ErrorActionPreference = "Stop"

$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
Set-Location $RepoRoot

uv sync --group build
uv run pyinstaller --clean --noconfirm packaging/DProject.spec

$DistDir = Join-Path $RepoRoot "dist/DProject"
$InputDir = Join-Path $DistDir "input"
$OutputDir = Join-Path $DistDir "output"
$ConfigDir = Join-Path $DistDir "config"

if (Test-Path $ConfigDir) {
    Remove-Item -Recurse -Force $ConfigDir
}
New-Item -ItemType Directory -Force -Path $InputDir | Out-Null
New-Item -ItemType Directory -Force -Path $OutputDir | Out-Null
New-Item -ItemType Directory -Force -Path $ConfigDir | Out-Null
Copy-Item -Recurse -Force (Join-Path $RepoRoot "config/*") $ConfigDir

Write-Host "Built Windows onedir package at: $DistDir"
Write-Host "Copy source CSV files into: $InputDir"
Write-Host "Run: $DistDir\DProject.exe"
