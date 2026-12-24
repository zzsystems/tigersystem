# TigerSYSTEM (ZZ-OS + Claude Code + Codex CLI + Gemini CLI + Antigravity) Clean Uninstaller (Pure ASCII)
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
$AgentsSkillsDir = Join-Path $TargetHome ".agents\skills"
$ClaudeSkillsDir = Join-Path $TargetHome ".claude\skills"
$ClaudeCmdsDir   = Join-Path $TargetHome ".claude\commands"
$CodexSkillsDir  = Join-Path $TargetHome ".codex\skills"
$CodexPromptsDir = Join-Path $TargetHome ".codex\prompts"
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
$agentsSkills  = New-Object System.Collections.Generic.HashSet[string]
$claudeSkills  = New-Object System.Collections.Generic.HashSet[string]
$claudeCmds    = New-Object System.Collections.Generic.HashSet[string]
$codexSkills   = New-Object System.Collections.Generic.HashSet[string]
$codexPrompts  = New-Object System.Collections.Generic.HashSet[string]

if (Test-Path -LiteralPath $ManifestPath) {
    try {
        $mf = Get-Content -LiteralPath $ManifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
        foreach ($s in $mf.skills)          { if ($s) { [void]$targets.Add([string]$s) } }
        foreach ($s in $mf.gemini_skills)   { if ($s) { [void]$geminiSkills.Add([string]$s) } }
        foreach ($c in $mf.gemini_commands) { if ($c) { [void]$geminiCmds.Add([string]$c) } }
        foreach ($s in $mf.agents_skills)   { if ($s) { [void]$agentsSkills.Add([string]$s) } }
        foreach ($s in $mf.claude_skills)   { if ($s) { [void]$claudeSkills.Add([string]$s) } }
        foreach ($c in $mf.claude_commands) { if ($c) { [void]$claudeCmds.Add([string]$c) } }
        foreach ($s in $mf.codex_skills)    { if ($s) { [void]$codexSkills.Add([string]$s) } }
        foreach ($c in $mf.codex_prompts)   { if ($c) { [void]$codexPrompts.Add([string]$c) } }
    } catch {}
}
foreach ($sub in @("zzos", "zzskills")) {
    $srcDir = Join-Path $InstallOS $sub
    if (Test-Path -LiteralPath $srcDir) {
        Get-ChildItem -LiteralPath $srcDir -Directory | ForEach-Object {
            [void]$targets.Add($_.Name)
            [void]$geminiSkills.Add($_.Name)
            [void]$geminiCmds.Add($_.Name)
            [void]$agentsSkills.Add($_.Name)
            [void]$claudeSkills.Add($_.Name)
            [void]$claudeCmds.Add($_.Name)
            [void]$codexSkills.Add($_.Name)
            [void]$codexPrompts.Add($_.Name)
        }
    }
}

$removedLegacy       = 0
$removedGeminiSkills = 0
$removedGeminiCmds   = 0
$removedAgentsSkills = 0
$removedClaudeSkills = 0
$removedClaudeCmds   = 0
$removedCodexSkills  = 0
$removedCodexPrompts = 0

foreach ($name in $targets)      { if (Remove-PathSafe -Path (Join-Path $SkillsDest $name))      { $removedLegacy++ } }
foreach ($name in $geminiSkills) { if (Remove-PathSafe -Path (Join-Path $GeminiSkillsDir $name)) { $removedGeminiSkills++ } }
foreach ($cmd  in $geminiCmds)   { $f = Join-Path $GeminiCmdsDir ($cmd + ".toml"); if (Test-Path -LiteralPath $f) { Remove-Item -LiteralPath $f -Force; $removedGeminiCmds++ } }
foreach ($name in $agentsSkills) { if (Remove-PathSafe -Path (Join-Path $AgentsSkillsDir $name)) { $removedAgentsSkills++ } }
foreach ($name in $claudeSkills) { if (Remove-PathSafe -Path (Join-Path $ClaudeSkillsDir $name)) { $removedClaudeSkills++ } }
foreach ($cmd  in $claudeCmds)   { $f = Join-Path $ClaudeCmdsDir ($cmd + ".md");   if (Test-Path -LiteralPath $f) { Remove-Item -LiteralPath $f -Force; $removedClaudeCmds++ } }
foreach ($name in $codexSkills)  { if (Remove-PathSafe -Path (Join-Path $CodexSkillsDir $name))  { $removedCodexSkills++ } }
foreach ($cmd  in $codexPrompts) { $f = Join-Path $CodexPromptsDir ($cmd + ".md"); if (Test-Path -LiteralPath $f) { Remove-Item -LiteralPath $f -Force; $removedCodexPrompts++ } }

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

Write-Host "[OK] Removed Claude ($removedClaudeSkills skills, $removedClaudeCmds cmds), Codex ($removedCodexSkills skills, $removedCodexPrompts prompts, $removedAgentsSkills agents), Gemini ($removedGeminiSkills skills, $removedGeminiCmds cmds), legacy ($removedLegacy)." -ForegroundColor Green
