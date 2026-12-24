# TigerSYSTEM (Public ZZ-OS - 4-Set + Living Wiki) Universal 1-Line Installer & Updater
# Supports ALL 4 AI CLIs out of the box: Claude Code (claude) + Codex CLI (codex) + Gemini CLI (gemini) + Antigravity (agy)
# 100% Pure ASCII for universal Windows PowerShell 5.1 & PowerShell 7 compatibility (irm | iex & -File)
# Note: Only public tigeros/zzos is distributed. Any local private tigeros/zzskills folder is preserved untouched.
param(
    [string]$RepoUrl    = "https://github.com/zzsystems/tigersystem",
    [string]$Branch     = "main",
    [string]$TargetHome = $env:USERPROFILE,
    [switch]$SkipExplorer,
    [switch]$SkipSkillsRegister,
    [switch]$SkipGeminiCli,
    [switch]$SkipClaudeCli,
    [switch]$SkipCodexCli,
    [switch]$SkipPythonCheck,
    [switch]$SkipHangeulGuard,
    [switch]$SkipFileSync,
    [switch]$LegacyCopyToGlobalSkills
)

$ErrorActionPreference = "Stop"

function Find-RealPython {
    $cands = @(
        "C:\Python314\python.exe",
        "C:\Python313\python.exe",
        "C:\Python312\python.exe",
        "C:\Python311\python.exe",
        (Join-Path $env:LOCALAPPDATA "Programs\Python\Python314\python.exe"),
        (Join-Path $env:LOCALAPPDATA "Programs\Python\Python313\python.exe"),
        (Join-Path $env:LOCALAPPDATA "Programs\Python\Python312\python.exe"),
        (Join-Path $env:LOCALAPPDATA "Programs\Python\Python311\python.exe"),
        (Join-Path $env:LOCALAPPDATA "Programs\Python\Python310\python.exe")
    )
    foreach ($c in $cands) {
        if ($c -and (Test-Path -LiteralPath $c)) { return $c }
    }
    $cmd = Get-Command python -ErrorAction SilentlyContinue
    if ($cmd -and $cmd.Source -and ($cmd.Source -notlike "*\WindowsApps\python.exe")) {
        return $cmd.Source
    }
    return $null
}

function Remove-PathSafe {
    param([string]$Path)
    if (-not $Path -or -not (Test-Path -LiteralPath $Path)) { return }
    $item = Get-Item -LiteralPath $Path -Force -ErrorAction SilentlyContinue
    if (-not $item) { return }
    if (($item.Attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0) {
        [System.IO.Directory]::Delete($Path, $false)
    } else {
        Remove-Item -LiteralPath $Path -Recurse -Force
    }
}

function Get-SkillFrontmatterField {
    param([string]$SkillMdPath, [string]$FieldName, [string]$Fallback = "")
    if (-not (Test-Path -LiteralPath $SkillMdPath)) { return $Fallback }
    try {
        $lines = [System.IO.File]::ReadAllLines($SkillMdPath, [System.Text.Encoding]::UTF8)
        $inFm = $false
        $pattern = '^\s*' + [regex]::Escape($FieldName) + '\s*:\s*(.+)$'
        foreach ($ln in $lines) {
            if (-not $inFm) {
                if ($ln.Trim() -eq "---") { $inFm = $true; continue }
                else { break }
            } else {
                if ($ln.Trim() -eq "---") { break }
                if ($ln -match $pattern) {
                    $val = $Matches[1].Trim()
                    if (($val.StartsWith('"') -and $val.EndsWith('"')) -or ($val.StartsWith("'") -and $val.EndsWith("'"))) {
                        if ($val.Length -ge 2) { $val = $val.Substring(1, $val.Length - 2) }
                    }
                    $val = $val -replace '[\r\n]+', ' '
                    if ($val.Length -gt 160) { $val = $val.Substring(0, 157) + "..." }
                    if ($val) { return $val }
                }
            }
        }
    } catch {}
    return $Fallback
}

function Escape-QuotedString {
    param([string]$Text)
    if (-not $Text) { return "" }
    return $Text.Replace('\', '\\').Replace('"', '\"').Replace("`r", ' ').Replace("`n", ' ')
}

function New-DirLinkOrCopy {
    param([string]$LinkPath, [string]$TargetPath)
    Remove-PathSafe -Path $LinkPath
    try {
        New-Item -ItemType Junction -Path $LinkPath -Target $TargetPath -Force -ErrorAction Stop | Out-Null
    } catch {
        Copy-Item -LiteralPath $TargetPath -Destination $LinkPath -Recurse -Force
    }
}

Write-Host ""
Write-Host "=========================================================================" -ForegroundColor Cyan
Write-Host "  TigerSYSTEM ZZ-OS Universal 1-Line Installer" -ForegroundColor Cyan
Write-Host "  Supports: Claude Code | Codex CLI | Gemini CLI | Antigravity" -ForegroundColor Cyan
Write-Host "=========================================================================" -ForegroundColor Cyan

$InstallBase      = Join-Path $TargetHome "tigersystem"
$InstallOS        = Join-Path $InstallBase "tigeros"
$GeminiRootDir    = Join-Path $TargetHome ".gemini"
$GeminiCfgDir     = Join-Path $GeminiRootDir "config"
$GeminiSkillsDir  = Join-Path $GeminiRootDir "skills"
$GeminiCmdsDir    = Join-Path $GeminiRootDir "commands"
$AgentsSkillsDir  = Join-Path $TargetHome ".agents\skills"
$ClaudeRootDir    = Join-Path $TargetHome ".claude"
$ClaudeSkillsDir  = Join-Path $ClaudeRootDir "skills"
$ClaudeCmdsDir    = Join-Path $ClaudeRootDir "commands"
$CodexRootDir     = Join-Path $TargetHome ".codex"
$CodexSkillsDir   = Join-Path $CodexRootDir "skills"
$CodexPromptsDir  = Join-Path $CodexRootDir "prompts"
$SkillsDest       = Join-Path $GeminiCfgDir "skills"
$GlobalJson       = Join-Path $GeminiCfgDir "skills.json"
$WsAgentsJson     = Join-Path $InstallBase ".agents\skills.json"
$ManifestPath     = Join-Path $InstallOS "installed_manifest.json"
$Utf8NoBom        = New-Object System.Text.UTF8Encoding($false)
$pyExe            = $null

# [1/7] Check Python 3 (auto-install user-scope Python 3.12 if missing, no admin needed)
if (-not $SkipPythonCheck) {
    $pyExe = Find-RealPython
    if ($pyExe) {
        Write-Host "[1/7] Python OK: $pyExe" -ForegroundColor Green
    } else {
        Write-Host "[1/7] Python not found. Installing Python 3.12 (user scope, no admin required)..." -ForegroundColor Yellow
        $winget = Get-Command winget -ErrorAction SilentlyContinue
        if ($winget) {
            try {
                & winget install -e --id Python.Python.3.12 --source winget --scope user --accept-source-agreements --accept-package-agreements
                $pyExe = Find-RealPython
                if ($pyExe) {
                    $pyDir = Split-Path $pyExe -Parent
                    $env:Path = "$pyDir;$pyDir\Scripts;$env:Path"
                    Write-Host "      Python 3.12 installed: $pyExe" -ForegroundColor Green
                } else {
                    Write-Host "      [INFO] Python installed. Please open a new PowerShell window if needed." -ForegroundColor Yellow
                }
            } catch {
                Write-Host "      [INFO] Auto-install skipped. Download Python at: https://www.python.org/downloads/" -ForegroundColor Yellow
            }
        } else {
            Write-Host "      [INFO] winget not found. Download Python at: https://www.python.org/downloads/" -ForegroundColor Yellow
        }
    }
} else {
    Write-Host "[1/7] Python check skipped (-SkipPythonCheck)" -ForegroundColor DarkGray
}

# [2/7] Locate source (local ZIP/clone vs remote irm | iex)
$TmpDir = $null
$LocalSource = ""
if ($SkipFileSync) {
    $LocalSource = $InstallOS
    Write-Host "[2/7] Source download skipped (-SkipFileSync): $LocalSource" -ForegroundColor DarkGray
} elseif ($PSScriptRoot -and (Test-Path -LiteralPath (Join-Path $PSScriptRoot "tigeros\zzos"))) {
    $LocalSource = Join-Path $PSScriptRoot "tigeros"
    Write-Host "[2/7] Local package detected: $LocalSource" -ForegroundColor Green
} else {
    Write-Host "[2/7] Downloading latest TigerSYSTEM ZZ-OS from GitHub..." -ForegroundColor Yellow
    $TmpDir = Join-Path ([System.IO.Path]::GetTempPath()) ("tigersystem_install_" + [Guid]::NewGuid().ToString("N").Substring(0,8))
    New-Item -ItemType Directory -Path $TmpDir -Force | Out-Null
    $ZipUrl  = "$RepoUrl/archive/refs/heads/$Branch.zip"
    $ZipFile = Join-Path $TmpDir "tigersystem.zip"
    try {
        [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
        Invoke-WebRequest -Uri $ZipUrl -OutFile $ZipFile -UseBasicParsing
        Expand-Archive -Path $ZipFile -DestinationPath $TmpDir -Force
        $Extracted = Get-ChildItem -LiteralPath $TmpDir -Directory | Select-Object -First 1
        $LocalSource = Join-Path $Extracted.FullName "tigeros"
        if (-not (Test-Path -LiteralPath (Join-Path $LocalSource "zzos"))) {
            throw "tigeros\zzos folder not found inside downloaded archive."
        }
        Write-Host "      Download & extract complete!" -ForegroundColor Green
    } catch {
        Write-Host "[ERROR] GitHub download failed: $_" -ForegroundColor Red
        return
    }
}

# [3/7] Mirror sync ONLY public zzos to %USERPROFILE%\tigersystem\tigeros (never touch private local zzskills)
if (-not $SkipFileSync) {
    Write-Host "[3/7] Syncing public ZZ-OS directory: $InstallOS\zzos" -ForegroundColor Yellow
    New-Item -ItemType Directory -Path $InstallOS -Force | Out-Null

    $SrcResolved = (Resolve-Path -LiteralPath $LocalSource).Path.TrimEnd('\')
    $DstResolved = (Resolve-Path -LiteralPath $InstallOS).Path.TrimEnd('\')
    if ($SrcResolved -ine $DstResolved) {
        $srcZzos = Join-Path $LocalSource "zzos"
        $dstZzos = Join-Path $InstallOS "zzos"
        if (Test-Path -LiteralPath $srcZzos) {
            if (Test-Path -LiteralPath $dstZzos) {
                Remove-Item -LiteralPath $dstZzos -Recurse -Force
            }
            Copy-Item -LiteralPath $srcZzos -Destination $InstallOS -Recurse -Force
        }
        Get-ChildItem -LiteralPath $LocalSource -File | ForEach-Object {
            Copy-Item -LiteralPath $_.FullName -Destination $InstallOS -Force
        }
    }

    # Normalize any residual author paths in copied files to this user's actual home directory
    if ($TargetHome -ine "C:\Users\note") {
        $targetSlash  = $TargetHome.Replace('\', '/')
        $targetDouble = $TargetHome.Replace('\', '\\')
        $zzosRoot     = Join-Path $InstallOS "zzos"
        $normCnt      = 0
        Get-ChildItem -LiteralPath $zzosRoot -Recurse -File -Include "*.md","*.json","*.ps1","*.py" -ErrorAction SilentlyContinue | ForEach-Object {
            try {
                $raw = [System.IO.File]::ReadAllText($_.FullName, [System.Text.Encoding]::UTF8)
                if ($raw -match 'C:\\\\Users\\\\note|C:\\Users\\note|C:/Users/note') {
                    $fixed = [System.Text.RegularExpressions.Regex]::Replace($raw,   'C:\\\\Users\\\\note', [System.Text.RegularExpressions.MatchEvaluator]{ param($m) $targetDouble }, [System.Text.RegularExpressions.RegexOptions]::IgnoreCase)
                    $fixed = [System.Text.RegularExpressions.Regex]::Replace($fixed, 'C:\\Users\\note',     [System.Text.RegularExpressions.MatchEvaluator]{ param($m) $TargetHome },   [System.Text.RegularExpressions.RegexOptions]::IgnoreCase)
                    $fixed = [System.Text.RegularExpressions.Regex]::Replace($fixed, 'C:/Users/note',       [System.Text.RegularExpressions.MatchEvaluator]{ param($m) $targetSlash },  [System.Text.RegularExpressions.RegexOptions]::IgnoreCase)
                    [System.IO.File]::WriteAllText($_.FullName, $fixed, $Utf8NoBom)
                    $normCnt++
                }
            } catch {}
        }
        if ($normCnt -gt 0) {
            Write-Host "      Normalized local user paths in $normCnt files for: $TargetHome" -ForegroundColor Green
        }
    }
} else {
    Write-Host "[3/7] File sync skipped (-SkipFileSync)" -ForegroundColor DarkGray
}

# Load ZZ-OS registry metadata once (shared across all 4 CLIs)
$ZzosDir    = Join-Path $InstallOS "zzos"
$RegPath    = Join-Path $ZzosDir "zzos_4set_registry.json"
$regData    = $null
$zzosActive = New-Object System.Collections.Generic.List[string]
$zzosAll    = New-Object System.Collections.Generic.List[string]
$moduleCnt  = 0

if (Test-Path -LiteralPath $ZzosDir) {
    Get-ChildItem -LiteralPath $ZzosDir -Directory | Sort-Object Name | ForEach-Object {
        if (Test-Path -LiteralPath (Join-Path $_.FullName "SKILL.md")) {
            $zzosAll.Add($_.Name)
        }
    }
    if (Test-Path -LiteralPath $RegPath) {
        $regData = Get-Content -LiteralPath $RegPath -Raw -Encoding UTF8 | ConvertFrom-Json
        $moduleCnt = $regData.modules.Count
        foreach ($m in $regData.modules) {
            foreach ($k in @($m.primary, $m.en, $m.ko, $m.tech)) {
                if ($k -and (Test-Path -LiteralPath (Join-Path $ZzosDir "$k\SKILL.md"))) {
                    $zzosActive.Add([string]$k)
                }
            }
        }
    } else {
        foreach ($name in $zzosAll) {
            if ($name -match "^zz\d{2}") { $zzosActive.Add($name); $moduleCnt++ }
        }
    }
}

# [4/7] Register Antigravity skills via skills.json (4-set commands from zzos_4set_registry.json)
if (-not $SkipSkillsRegister) {
    Write-Host "[4/7] Configuring Antigravity skills.json (ZZ-OS 01~$('{0:D2}' -f $moduleCnt) 4-Set)..." -ForegroundColor Yellow
    New-Item -ItemType Directory -Path $GeminiCfgDir -Force | Out-Null
    New-Item -ItemType Directory -Path (Split-Path $WsAgentsJson -Parent) -Force | Out-Null

    $newEntries = New-Object System.Collections.Generic.List[object]
    $newEntries.Add(@{
        path         = "~/tigersystem/tigeros/zzos"
        include_only = $zzosActive.ToArray()
    })

    # If user already has a private local zzskills folder, keep it wired locally without touching its files
    if (Test-Path -LiteralPath (Join-Path $InstallOS "zzskills")) {
        $newEntries.Add(@{
            path = "~/tigersystem/tigeros/zzskills"
        })
    }

    $wsObj  = @{ entries = $newEntries.ToArray() }
    $wsJson = $wsObj | ConvertTo-Json -Depth 5
    [System.IO.File]::WriteAllText($WsAgentsJson, $wsJson + "`n", $Utf8NoBom)

    $globalEntries = New-Object System.Collections.Generic.List[object]
    foreach ($e in $newEntries) { $globalEntries.Add($e) }
    if (Test-Path -LiteralPath $GlobalJson) {
        try {
            $existing = Get-Content -LiteralPath $GlobalJson -Raw -Encoding UTF8 | ConvertFrom-Json
            if ($existing.entries) {
                foreach ($ent in $existing.entries) {
                    $ep = [string]$ent.path
                    if ($ep -and ($ep -notlike "*tigersystem/tigeros/zzos*") -and ($ep -notlike "*tigersystem/tigeros/zzskills*")) {
                        $globalEntries.Add($ent)
                    }
                }
            }
        } catch {}
    }
    $gObj  = @{ entries = $globalEntries.ToArray() }
    $gJson = $gObj | ConvertTo-Json -Depth 5
    [System.IO.File]::WriteAllText($GlobalJson, $gJson + "`n", $Utf8NoBom)

    if ($LegacyCopyToGlobalSkills) {
        New-Item -ItemType Directory -Path $SkillsDest -Force | Out-Null
        foreach ($name in $zzosActive) {
            $dst = Join-Path $SkillsDest $name
            if (Test-Path -LiteralPath $dst) { Remove-Item -LiteralPath $dst -Recurse -Force }
            Copy-Item -LiteralPath (Join-Path $ZzosDir $name) -Destination $SkillsDest -Recurse -Force
        }
    }

    Write-Host "      Antigravity registered: $moduleCnt modules ($($zzosActive.Count) 4-set entries)" -ForegroundColor Green
} else {
    Write-Host "[4/7] Antigravity skill registration skipped (-SkipSkillsRegister)" -ForegroundColor DarkGray
}

# [5/7] Register Native Skills & Slash Commands for Gemini CLI + Claude Code CLI + OpenAI Codex CLI
$geminiSkillList  = New-Object System.Collections.Generic.List[string]
$geminiCmdList    = New-Object System.Collections.Generic.List[string]
$agentsSkillList  = New-Object System.Collections.Generic.List[string]
$claudeSkillList  = New-Object System.Collections.Generic.List[string]
$claudeCmdList    = New-Object System.Collections.Generic.List[string]
$codexSkillList   = New-Object System.Collections.Generic.List[string]
$codexPromptList  = New-Object System.Collections.Generic.List[string]

if (-not $SkipSkillsRegister) {
    Write-Host "[5/7] Configuring Claude Code + Codex CLI + Gemini CLI skills & slash commands..." -ForegroundColor Yellow

    if (-not $SkipGeminiCli) {
        New-Item -ItemType Directory -Path $GeminiSkillsDir -Force | Out-Null
        New-Item -ItemType Directory -Path $GeminiCmdsDir   -Force | Out-Null
    }
    if (-not $SkipClaudeCli) {
        New-Item -ItemType Directory -Path $ClaudeSkillsDir -Force | Out-Null
        New-Item -ItemType Directory -Path $ClaudeCmdsDir   -Force | Out-Null
    }
    if (-not $SkipCodexCli) {
        New-Item -ItemType Directory -Path $AgentsSkillsDir -Force | Out-Null
        New-Item -ItemType Directory -Path $CodexSkillsDir  -Force | Out-Null
        New-Item -ItemType Directory -Path $CodexPromptsDir -Force | Out-Null
    }

    # Clean previously installed TigerSYSTEM CLI links/commands recorded in manifest before re-registering
    if (Test-Path -LiteralPath $ManifestPath) {
        try {
            $prevMf = Get-Content -LiteralPath $ManifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
            if (-not $SkipGeminiCli) {
                foreach ($s in $prevMf.gemini_skills)   { if ($s) { Remove-PathSafe -Path (Join-Path $GeminiSkillsDir ([string]$s)) } }
                foreach ($c in $prevMf.gemini_commands) { if ($c) { $f = Join-Path $GeminiCmdsDir (([string]$c) + ".toml"); if (Test-Path -LiteralPath $f) { Remove-Item -LiteralPath $f -Force } } }
            }
            if (-not $SkipClaudeCli) {
                foreach ($s in $prevMf.claude_skills)   { if ($s) { Remove-PathSafe -Path (Join-Path $ClaudeSkillsDir ([string]$s)) } }
                foreach ($c in $prevMf.claude_commands) { if ($c) { $f = Join-Path $ClaudeCmdsDir (([string]$c) + ".md"); if (Test-Path -LiteralPath $f) { Remove-Item -LiteralPath $f -Force } } }
            }
            if (-not $SkipCodexCli) {
                foreach ($s in $prevMf.agents_skills)   { if ($s) { Remove-PathSafe -Path (Join-Path $AgentsSkillsDir ([string]$s)) } }
                foreach ($s in $prevMf.codex_skills)    { if ($s) { Remove-PathSafe -Path (Join-Path $CodexSkillsDir ([string]$s)) } }
                foreach ($c in $prevMf.codex_prompts)   { if ($c) { $f = Join-Path $CodexPromptsDir (([string]$c) + ".md"); if (Test-Path -LiteralPath $f) { Remove-Item -LiteralPath $f -Force } } }
            }
        } catch {}
    }

    if ($regData -and $regData.modules) {
        foreach ($m in $regData.modules) {
            $primary = [string]$m.primary
            if (-not $primary) { continue }
            $modDir = Join-Path $ZzosDir $primary
            $skMd   = Join-Path $modDir "SKILL.md"
            if (-not (Test-Path -LiteralPath $skMd)) { continue }

            $modNo      = [string]$m.no
            $modDirUnix = $modDir.Replace('\', '/')
            $skMdUnix   = $skMd.Replace('\', '/')
            $sbomUnix   = (Join-Path $modDir "APPLIED_TECH_SBOM.md").Replace('\', '/')
            $rawDesc    = Get-SkillFrontmatterField -SkillMdPath $skMd -FieldName "description" -Fallback "TigerSYSTEM ZZ-OS module $primary"
            $safeDesc   = Escape-QuotedString -Text ("[ZZ-OS $modNo] " + $rawDesc)
            $techDesc   = Escape-QuotedString -Text ("[ZZ-OS $modNo SBOM] $primary applied open-source tech & Clean-Room evidence")

            $execAliases = @($m.primary, $m.en, $m.ko) | Where-Object { $_ } | Select-Object -Unique

            # --- 5A) Gemini CLI: ~/.gemini/skills/<primary> + ~/.gemini/commands/<alias>.toml ---
            if (-not $SkipGeminiCli) {
                New-DirLinkOrCopy -LinkPath (Join-Path $GeminiSkillsDir $primary) -TargetPath $modDir
                $geminiSkillList.Add($primary)

                # Create .toml slash commands for en/ko aliases (primary is already exposed as /<primary> natively by Gemini CLI skills)
                foreach ($alias in @($m.en, $m.ko) | Where-Object { $_ -and ([string]$_ -ine $primary) } | Select-Object -Unique) {
                    $aliasStr = [string]$alias
                    $tomlPath = Join-Path $GeminiCmdsDir ($aliasStr + ".toml")
                    $tomlBody = @"
description = "$safeDesc"
prompt = '''
Execute TigerSYSTEM ZZ-OS module ``$primary`` (invoked via ``/$aliasStr``).

1. Immediately activate the Agent Skill ``$primary`` using the ``activate_skill`` tool so its full ``SKILL.md`` and ``scripts/`` directory become available.
2. If ``activate_skill`` is unavailable or already active, read ``$skMdUnix`` directly.
3. Follow the ``SKILL.md`` protocol strictly. Resolve any bundled scripts relative to ``$modDirUnix``.

User request / arguments: {{args}}
'''
"@
                    [System.IO.File]::WriteAllText($tomlPath, $tomlBody + "`n", $Utf8NoBom)
                    $geminiCmdList.Add($aliasStr)
                }

                if ($m.tech) {
                    $techStr  = [string]$m.tech
                    $tomlPath = Join-Path $GeminiCmdsDir ($techStr + ".toml")
                    $tomlBody = @"
description = "$techDesc"
prompt = '''
Display the applied open-source technology stack (SBOM) and Clean-Room compliance evidence for TigerSYSTEM ZZ-OS module ``$primary`` (invoked via ``/$techStr``).

1. Activate the Agent Skill ``$primary`` using ``activate_skill`` (to gain read access to the skill directory) and read ``$sbomUnix``.
2. Summarize the open-source stack, licenses, zero-cost policy, and verification status clearly in Korean.

Additional question / arguments: {{args}}
'''
"@
                    [System.IO.File]::WriteAllText($tomlPath, $tomlBody + "`n", $Utf8NoBom)
                    $geminiCmdList.Add($techStr)
                }
            }

            # --- 5B) Claude Code CLI: ~/.claude/skills/<primary> + ~/.claude/commands/<alias>.md ---
            if (-not $SkipClaudeCli) {
                New-DirLinkOrCopy -LinkPath (Join-Path $ClaudeSkillsDir $primary) -TargetPath $modDir
                $claudeSkillList.Add($primary)

                # Create slash commands for en/ko aliases (primary is already exposed as /<primary> via ~/.claude/skills)
                foreach ($alias in @($m.en, $m.ko) | Where-Object { $_ -and ([string]$_ -ine $primary) } | Select-Object -Unique) {
                    $aliasStr = [string]$alias
                    $mdPath   = Join-Path $ClaudeCmdsDir ($aliasStr + ".md")
                    $mdBody   = @"
---
description: "$safeDesc"
---

Execute TigerSYSTEM ZZ-OS module ``$primary`` (invoked via ``/$aliasStr``).

1. Read and strictly follow the complete skill instructions in ``$skMdUnix``.
2. Resolve any bundled scripts or references relative to ``$modDirUnix``.

User request / arguments: `$ARGUMENTS
"@
                    [System.IO.File]::WriteAllText($mdPath, $mdBody + "`n", $Utf8NoBom)
                    $claudeCmdList.Add($aliasStr)
                }

                if ($m.tech) {
                    $techStr = [string]$m.tech
                    $mdPath  = Join-Path $ClaudeCmdsDir ($techStr + ".md")
                    $mdBody  = @"
---
description: "$techDesc"
---

Read ``$sbomUnix`` and summarize the applied open-source technology stack (SBOM), licenses, zero-cost policy, and Clean-Room compliance evidence for TigerSYSTEM ZZ-OS module ``$primary`` clearly in Korean.

Additional question / arguments: `$ARGUMENTS
"@
                    [System.IO.File]::WriteAllText($mdPath, $mdBody + "`n", $Utf8NoBom)
                    $claudeCmdList.Add($techStr)
                }
            }

            # --- 5C) OpenAI Codex CLI & Universal ~/.agents/skills ---
            if (-not $SkipCodexCli) {
                # Universal ~/.agents/skills/<primary> (cross-agent standard)
                New-DirLinkOrCopy -LinkPath (Join-Path $AgentsSkillsDir $primary) -TargetPath $modDir
                $agentsSkillList.Add($primary)

                # Native ~/.codex/skills/<primary> (for $zz07copy etc.)
                New-DirLinkOrCopy -LinkPath (Join-Path $CodexSkillsDir $primary) -TargetPath $modDir
                $codexSkillList.Add($primary)

                # Native ~/.codex/skills/<en> (so Codex users can directly invoke $zzcopy, $zzstart, $zzsow, $zzdod!)
                if ($m.en -and ([string]$m.en -ine $primary)) {
                    $enDir = Join-Path $ZzosDir ([string]$m.en)
                    if (Test-Path -LiteralPath (Join-Path $enDir "SKILL.md")) {
                        New-DirLinkOrCopy -LinkPath (Join-Path $CodexSkillsDir ([string]$m.en)) -TargetPath $enDir
                        $codexSkillList.Add([string]$m.en)
                    }
                }

                # Custom prompts ~/.codex/prompts/<alias>.md (for /prompts:zzcopy, /prompts:zzstart, etc.)
                foreach ($alias in $execAliases) {
                    $aliasStr = [string]$alias
                    $prPath   = Join-Path $CodexPromptsDir ($aliasStr + ".md")
                    $prBody   = @"
---
description: "$safeDesc"
---

Execute TigerSYSTEM ZZ-OS module ``$primary`` (invoked via ``/prompts:$aliasStr``).

1. Read and strictly follow the complete skill instructions in ``$skMdUnix``.
2. Resolve any bundled scripts or references relative to ``$modDirUnix``.

User request / arguments: `$ARGUMENTS
"@
                    [System.IO.File]::WriteAllText($prPath, $prBody + "`n", $Utf8NoBom)
                    $codexPromptList.Add($aliasStr)
                }

                if ($m.tech) {
                    $techStr = [string]$m.tech
                    $prPath  = Join-Path $CodexPromptsDir ($techStr + ".md")
                    $prBody  = @"
---
description: "$techDesc"
---

Read ``$sbomUnix`` and summarize the applied open-source technology stack (SBOM), licenses, zero-cost policy, and Clean-Room compliance evidence for TigerSYSTEM ZZ-OS module ``$primary`` clearly in Korean.

Additional question / arguments: `$ARGUMENTS
"@
                    [System.IO.File]::WriteAllText($prPath, $prBody + "`n", $Utf8NoBom)
                    $codexPromptList.Add($techStr)
                }
            }
        }
    } else {
        # Fallback if registry JSON is absent
        foreach ($name in $zzosAll) {
            if ($name -match "^zz\d{2}") {
                $modDir = Join-Path $ZzosDir $name
                if (-not $SkipGeminiCli) { New-DirLinkOrCopy -LinkPath (Join-Path $GeminiSkillsDir $name) -TargetPath $modDir; $geminiSkillList.Add($name) }
                if (-not $SkipClaudeCli) { New-DirLinkOrCopy -LinkPath (Join-Path $ClaudeSkillsDir $name) -TargetPath $modDir; $claudeSkillList.Add($name) }
                if (-not $SkipCodexCli)  {
                    New-DirLinkOrCopy -LinkPath (Join-Path $AgentsSkillsDir $name) -TargetPath $modDir; $agentsSkillList.Add($name)
                    New-DirLinkOrCopy -LinkPath (Join-Path $CodexSkillsDir $name)  -TargetPath $modDir; $codexSkillList.Add($name)
                }
            }
        }
    }

    # 5D) If user has a private local tigeros\zzskills folder, link valid skills into enabled CLIs too
    $localVaultDir = Join-Path $InstallOS "zzskills"
    $vaultLinked   = 0
    if (Test-Path -LiteralPath $localVaultDir) {
        Get-ChildItem -LiteralPath $localVaultDir -Directory -ErrorAction SilentlyContinue | Sort-Object Name | ForEach-Object {
            $vSkMd = Join-Path $_.FullName "SKILL.md"
            if (Test-Path -LiteralPath $vSkMd) {
                $vName = Get-SkillFrontmatterField -SkillMdPath $vSkMd -FieldName "name" -Fallback $_.Name
                $vSafeName = ($vName -replace '[\\/:*?"<>|]', '_')
                if ($vSafeName) {
                    if (-not $SkipGeminiCli) { New-DirLinkOrCopy -LinkPath (Join-Path $GeminiSkillsDir $vSafeName) -TargetPath $_.FullName; $geminiSkillList.Add($vSafeName) }
                    if (-not $SkipClaudeCli) { New-DirLinkOrCopy -LinkPath (Join-Path $ClaudeSkillsDir $vSafeName) -TargetPath $_.FullName; $claudeSkillList.Add($vSafeName) }
                    if (-not $SkipCodexCli)  {
                        New-DirLinkOrCopy -LinkPath (Join-Path $AgentsSkillsDir $vSafeName) -TargetPath $_.FullName; $agentsSkillList.Add($vSafeName)
                        New-DirLinkOrCopy -LinkPath (Join-Path $CodexSkillsDir $vSafeName)  -TargetPath $_.FullName; $codexSkillList.Add($vSafeName)
                    }
                    $vaultLinked++
                }
            }
        }
    }

    if (-not $SkipClaudeCli) {
        Write-Host "      Claude Code CLI : $($claudeSkillList.Count) skills (~/.claude/skills) + $($claudeCmdList.Count) alias commands (~/.claude/commands)" -ForegroundColor Green
    }
    if (-not $SkipCodexCli) {
        Write-Host "      OpenAI Codex CLI: $($codexSkillList.Count) skills (~/.codex/skills) + $($agentsSkillList.Count) standard (~/.agents/skills) + $($codexPromptList.Count) prompts" -ForegroundColor Green
    }
    if (-not $SkipGeminiCli) {
        Write-Host "      Gemini CLI      : $($geminiSkillList.Count) skills (~/.gemini/skills) + $($geminiCmdList.Count) slash commands (~/.gemini/commands)" -ForegroundColor Green
    }
    if ($vaultLinked -gt 0) {
        Write-Host "      Local private zzskills also linked into CLIs: $vaultLinked skills" -ForegroundColor Green
    }
} else {
    Write-Host "[5/7] Multi-CLI skill registration skipped (-SkipSkillsRegister)" -ForegroundColor DarkGray
}

# Write unified installation manifest (used by uninstall.ps1 and future updates)
if (-not $SkipSkillsRegister) {
    $manifestObj = @{
        updated_at      = (Get-Date -Format "yyyy-MM-dd HH:mm:ss")
        repo            = $RepoUrl
        zzos_modules    = $moduleCnt
        zzos_active     = $zzosActive.Count
        zzos_total      = $zzosAll.Count
        public_only     = $true
        skills          = $zzosActive.ToArray()
        gemini_skills   = $geminiSkillList.ToArray()
        gemini_commands = $geminiCmdList.ToArray()
        agents_skills   = $agentsSkillList.ToArray()
        claude_skills   = $claudeSkillList.ToArray()
        claude_commands = $claudeCmdList.ToArray()
        codex_skills    = $codexSkillList.ToArray()
        codex_prompts   = $codexPromptList.ToArray()
    }
    $manifestJson = $manifestObj | ConvertTo-Json -Depth 4
    [System.IO.File]::WriteAllText($ManifestPath, $manifestJson + "`n", $Utf8NoBom)
}

# [6/7] Apply /zz17wthangeul CLI Hangul anti-garble guard (IDE & Windows Terminal)
if (-not $SkipHangeulGuard) {
    $HgScript = Join-Path $InstallOS "zzos\zz17wthangeul\scripts\zzwthangeul_engine.py"
    if (-not $pyExe) { $pyExe = Find-RealPython }
    if ($pyExe -and (Test-Path -LiteralPath $HgScript)) {
        Write-Host "[6/7] Applying /zz17wthangeul Hangul anti-garble guard..." -ForegroundColor Yellow
        try {
            & $pyExe $HgScript apply --quiet
        } catch {
            Write-Host "      [INFO] Hangul guard skipped: $_" -ForegroundColor DarkYellow
        }
    } else {
        Write-Host "[6/7] Hangul guard skipped (python or script unavailable)" -ForegroundColor DarkGray
    }
} else {
    Write-Host "[6/7] Hangul guard skipped (-SkipHangeulGuard)" -ForegroundColor DarkGray
}

# [7/7] Register zz18mdreader Windows Explorer .md double-click & right-click menu
if (-not $SkipExplorer) {
    $MdInstaller = Join-Path $InstallOS "zzos\zz18mdreader\install_zzmdreader.ps1"
    if (Test-Path -LiteralPath $MdInstaller) {
        Write-Host "[7/7] Registering ZZ MD Reader Explorer (.md double-click/right-click)..." -ForegroundColor Yellow
        & powershell -NoProfile -ExecutionPolicy Bypass -File $MdInstaller
    }
} else {
    Write-Host "[7/7] Explorer association skipped (-SkipExplorer)" -ForegroundColor DarkGray
}

if ($TmpDir -and (Test-Path -LiteralPath $TmpDir)) {
    Remove-Item -LiteralPath $TmpDir -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Host ""
Write-Host "=========================================================================" -ForegroundColor Green
Write-Host "  [PASS] TigerSYSTEM ZZ-OS Ready for ALL 4 AI CLIs!" -ForegroundColor Green
Write-Host "=========================================================================" -ForegroundColor Green
Write-Host "  - Installed      : $InstallOS\zzos ($moduleCnt modules)"
Write-Host "  - Claude Code    : Run 'claude' -> /zzstart, /zzcopy, /zzsow, /zzdod"
Write-Host "  - Codex CLI      : Run 'codex'  -> `$zzstart, `$zzcopy, `$zzsow, `$zzdod (or /prompts:zzcopy)"
Write-Host "  - Gemini CLI     : Run 'gemini' -> /zzstart, /zzcopy, /zzsow, /zzdod (or /skills list)"
Write-Host "  - Antigravity    : Run 'agy'    -> /zzstart, /zzcopy, /zzsow, /zzdod"
Write-Host "  - Hangul Guard   : /zz17wthangeul (/zzwthangeul) anti-garble applied"
Write-Host "  - Explorer       : Double-click any .md file -> ZZ MD Reader"
Write-Host "  - Update anytime : Re-run the exact same 1-line command"
Write-Host ""
