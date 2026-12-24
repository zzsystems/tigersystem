# TigerSYSTEM (ZZ-OS + Gemini CLI + Antigravity) Clean Uninstaller (Pure ASCII, PS 5.1 & PS 7 Compatible)
param(
    [string]$TargetHome = $env:USERPROFILE,
    [switch]$RemoveTigerOSFolder,
    [switch]$SkipExplorer
)

$ErrorActionPreference = "SilentlyContinue"
Write-Host "=== TigerSYSTEM Uninstall Started ===" -ForegroundColor Yellow

function Remove-PathSafe {
    param([string]$Path)
    if (-not $Path -or -not (Test-Path -LiteralPath $Path)) { return $false }
    $item = Get-Item -LiteralPath $Path -Force -ErrorAction SilentlyContinue
    if (-not $item) { return $false }
    if (($item.Attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0) {
        [System.IO.Directory]::Delete($Path, $false)
    } else {
        Remove-Item -LiteralPath $Path -Recurse -Force
    }
    return $true
}

$InstallBase     = Join-Path $TargetHome "tigersystem"
$InstallOS       = Join-Path $InstallBase "tigeros"
$GeminiRootDir   = Join-Path $TargetHome ".gemini"
$GeminiCfgDir    = Join-Path $GeminiRootDir "config"
$SkillsDest      = Join-Path $GeminiCfgDir "skills"
$GlobalJson      = Join-Path $GeminiCfgDir "skills.json"
$GeminiSkillsDir = Join-Path $GeminiRootDir "skills"
$GeminiCmdsDir   = Join-Path $GeminiRootDir "commands"
$ManifestPath    = Join-Path $InstallOS "installed_manifest.json"
$Utf8NoBom       = New-Object System.Text.UTF8Encoding($false)

if (-not $SkipExplorer) {
    $MdUninstaller = Join-Path $InstallOS "zzos\zz18mdreader\uninstall_zzmdreader.ps1"
    if (Test-Path -LiteralPath $MdUninstaller) {
        & powershell -NoProfile -ExecutionPolicy Bypass -File $MdUninstaller
    }
}

$targets       = New-Object System.Collections.Generic.HashSet[string]
$geminiSkills  = New-Object System.Collections.Generic.HashSet[string]
$geminiCmds    = New-Object System.Collections.Generic.HashSet[string]

if (Test-Path -LiteralPath $ManifestPath) {
    try {
        $mf = Get-Content -LiteralPath $ManifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
        foreach ($s in $mf.skills)          { if ($s) { [void]$targets.Add([string]$s) } }
        foreach ($s in $mf.gemini_skills)   { if ($s) { [void]$geminiSkills.Add([string]$s) } }
        foreach ($c in $mf.gemini_commands) { if ($c) { [void]$geminiCmds.Add([string]$c) } }
    } catch {}
}
foreach ($sub in @("zzos", "zzskills")) {
    $srcDir = Join-Path $InstallOS $sub
    if (Test-Path -LiteralPath $srcDir) {
        Get-ChildItem -LiteralPath $srcDir -Directory | ForEach-Object {
            [void]$targets.Add($_.Name)
            [void]$geminiSkills.Add($_.Name)
            [void]$geminiCmds.Add($_.Name)
        }
    }
}

$removedLegacy = 0
foreach ($name in $targets) {
    $dst = Join-Path $SkillsDest $name
    if (Remove-PathSafe -Path $dst) { $removedLegacy++ }
}

$removedGeminiSkills = 0
foreach ($name in $geminiSkills) {
    $dst = Join-Path $GeminiSkillsDir $name
    if (Remove-PathSafe -Path $dst) { $removedGeminiSkills++ }
}

$removedGeminiCmds = 0
foreach ($cmd in $geminiCmds) {
    $toml = Join-Path $GeminiCmdsDir ($cmd + ".toml")
    if (Test-Path -LiteralPath $toml) {
        Remove-Item -LiteralPath $toml -Force
        $removedGeminiCmds++
    }
}

# Clean tigersystem entries from Antigravity ~/.gemini/config/skills.json while keeping other entries intact
if (Test-Path -LiteralPath $GlobalJson) {
    try {
        $existing = Get-Content -LiteralPath $GlobalJson -Raw -Encoding UTF8 | ConvertFrom-Json
        if ($existing.entries) {
            $kept = New-Object System.Collections.Generic.List[object]
            foreach ($ent in $existing.entries) {
                $ep = [string]$ent.path
                if ($ep -and ($ep -notlike "*tigersystem/tigeros/zzos*") -and ($ep -notlike "*tigersystem/tigeros/zzskills*")) {
                    $kept.Add($ent)
                }
            }
            $gJson = (@{ entries = $kept.ToArray() } | ConvertTo-Json -Depth 5)
            [System.IO.File]::WriteAllText($GlobalJson, $gJson + "`n", $Utf8NoBom)
        }
    } catch {}
}

if ($RemoveTigerOSFolder -and (Test-Path -LiteralPath $InstallOS)) {
    Remove-Item -LiteralPath $InstallOS -Recurse -Force
}

Write-Host "[OK] Removed Gemini CLI ($removedGeminiSkills skills, $removedGeminiCmds /zz commands), legacy skills ($removedLegacy), and restored Explorer settings." -ForegroundColor Green
