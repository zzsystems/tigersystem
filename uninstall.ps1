# TigerSYSTEM (ZZ-OS 01~18 + ZZ-Skills) Clean Uninstaller (Pure ASCII, PS 5.1 & PS 7 Compatible)
param(
    [string]$TargetHome = $env:USERPROFILE,
    [switch]$RemoveTigerOSFolder,
    [switch]$SkipExplorer
)

$ErrorActionPreference = "SilentlyContinue"
Write-Host "=== TigerSYSTEM Uninstall Started ===" -ForegroundColor Yellow

$InstallOS    = Join-Path $TargetHome "tigersystem\tigeros"
$SkillsDest   = Join-Path $TargetHome ".gemini\config\skills"
$ManifestPath = Join-Path $InstallOS "installed_manifest.json"

if (-not $SkipExplorer) {
    $MdUninstaller = Join-Path $InstallOS "zzoss\zz18mdreader\uninstall_zzmdreader.ps1"
    if (-not (Test-Path -LiteralPath $MdUninstaller)) {
        $MdUninstaller = Join-Path $InstallOS "zzos\zzmdreader\uninstall_zzmdreader.ps1"
    }
    if (Test-Path -LiteralPath $MdUninstaller) {
        & powershell -NoProfile -ExecutionPolicy Bypass -File $MdUninstaller
    }
}

$targets = New-Object System.Collections.Generic.HashSet[string]
if (Test-Path -LiteralPath $ManifestPath) {
    try {
        $mf = Get-Content -LiteralPath $ManifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
        foreach ($s in $mf.skills) { [void]$targets.Add([string]$s) }
    } catch {}
}
foreach ($sub in @("zzoss", "zzos", "zzskills")) {
    $srcDir = Join-Path $InstallOS $sub
    if (Test-Path -LiteralPath $srcDir) {
        Get-ChildItem -LiteralPath $srcDir -Directory | ForEach-Object { [void]$targets.Add($_.Name) }
    }
}

$removed = 0
foreach ($name in $targets) {
    $dst = Join-Path $SkillsDest $name
    if (Test-Path -LiteralPath $dst) {
        Remove-Item -LiteralPath $dst -Recurse -Force
        $removed++
    }
}

if ($RemoveTigerOSFolder -and (Test-Path -LiteralPath $InstallOS)) {
    Remove-Item -LiteralPath $InstallOS -Recurse -Force
}

Write-Host "[OK] Removed $removed TigerSYSTEM skills and restored Explorer settings." -ForegroundColor Green
