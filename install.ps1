# TigerSYSTEM (Public ZZ-OS 01~47 · 4-Set 188 Commands + Living Wiki) 1-Line Installer & Updater
# 100% Pure ASCII for universal Windows PowerShell 5.1 & PowerShell 7 compatibility (irm | iex & -File)
# Note: Only public tigeros/zzos is distributed. Any local private tigeros/zzskills folder is preserved untouched.
param(
    [string]$RepoUrl    = "https://github.com/zzsystems/tigersystem",
    [string]$Branch     = "main",
    [string]$TargetHome = $env:USERPROFILE,
    [switch]$SkipExplorer,
    [switch]$SkipSkillsRegister,
    [switch]$SkipPythonCheck,
    [switch]$SkipHangeulGuard,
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

Write-Host ""
Write-Host "================================================================" -ForegroundColor Cyan
Write-Host "  TigerSYSTEM (Public ZZ-OS 01~47 · 4-Set) 1-Line Installer" -ForegroundColor Cyan
Write-Host "================================================================" -ForegroundColor Cyan

$InstallBase   = Join-Path $TargetHome "tigersystem"
$InstallOS     = Join-Path $InstallBase "tigeros"
$GeminiCfgDir  = Join-Path $TargetHome ".gemini\config"
$SkillsDest    = Join-Path $GeminiCfgDir "skills"
$GlobalJson    = Join-Path $GeminiCfgDir "skills.json"
$WsAgentsJson  = Join-Path $InstallBase ".agents\skills.json"
$ManifestPath  = Join-Path $InstallOS "installed_manifest.json"
$pyExe         = $null

# [1/6] Check Python 3 (auto-install user-scope Python 3.12 if missing, no admin needed)
if (-not $SkipPythonCheck) {
    $pyExe = Find-RealPython
    if ($pyExe) {
        Write-Host "[1/6] Python OK: $pyExe" -ForegroundColor Green
    } else {
        Write-Host "[1/6] Python not found. Installing Python 3.12 (user scope, no admin required)..." -ForegroundColor Yellow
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
    Write-Host "[1/6] Python check skipped (-SkipPythonCheck)" -ForegroundColor DarkGray
}

# [2/6] Locate source (local ZIP/clone vs remote irm | iex)
$TmpDir = $null
$LocalSource = ""
if ($PSScriptRoot -and (Test-Path -LiteralPath (Join-Path $PSScriptRoot "tigeros\zzos"))) {
    $LocalSource = Join-Path $PSScriptRoot "tigeros"
    Write-Host "[2/6] Local package detected: $LocalSource" -ForegroundColor Green
} else {
    Write-Host "[2/6] Downloading latest TigerSYSTEM ZZ-OS (01~47) from GitHub..." -ForegroundColor Yellow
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

# [3/6] Mirror sync ONLY public zzos to %USERPROFILE%\tigersystem\tigeros (never touch private local zzskills)
Write-Host "[3/6] Syncing public ZZ-OS directory: $InstallOS\zzos" -ForegroundColor Yellow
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

# [4/6] Register Antigravity skills via skills.json (4-set 180 commands from zzos_4set_registry.json)
$zzosActive = New-Object System.Collections.Generic.List[string]
$zzosAll    = New-Object System.Collections.Generic.List[string]
$moduleCnt  = 0

if (-not $SkipSkillsRegister) {
    Write-Host "[4/6] Configuring Antigravity skills.json (ZZ-OS 01~47 4-Set)..." -ForegroundColor Yellow
    New-Item -ItemType Directory -Path $GeminiCfgDir -Force | Out-Null
    New-Item -ItemType Directory -Path (Split-Path $WsAgentsJson -Parent) -Force | Out-Null

    $ZzosDir = Join-Path $InstallOS "zzos"
    $RegPath = Join-Path $ZzosDir "zzos_4set_registry.json"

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

    $newEntries = New-Object System.Collections.Generic.List[object]
    $newEntries.Add(@{
        path         = "~/tigersystem/tigeros/zzos"
        include_only = @($zzosActive)
    })

    # If user already has a private local zzskills folder, keep it wired locally without touching its files
    if (Test-Path -LiteralPath (Join-Path $InstallOS "zzskills")) {
        $newEntries.Add(@{
            path = "~/tigersystem/tigeros/zzskills"
        })
    }

    $wsObj  = @{ entries = @($newEntries) }
    $wsJson = $wsObj | ConvertTo-Json -Depth 5
    [System.IO.File]::WriteAllText($WsAgentsJson, $wsJson + "`n", (New-Object System.Text.UTF8Encoding($false)))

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
    $gObj  = @{ entries = @($globalEntries) }
    $gJson = $gObj | ConvertTo-Json -Depth 5
    [System.IO.File]::WriteAllText($GlobalJson, $gJson + "`n", (New-Object System.Text.UTF8Encoding($false)))

    if ($LegacyCopyToGlobalSkills) {
        New-Item -ItemType Directory -Path $SkillsDest -Force | Out-Null
        foreach ($name in $zzosActive) {
            $dst = Join-Path $SkillsDest $name
            if (Test-Path -LiteralPath $dst) { Remove-Item -LiteralPath $dst -Recurse -Force }
            Copy-Item -LiteralPath (Join-Path $ZzosDir $name) -Destination $SkillsDest -Recurse -Force
        }
    }

    $manifestObj = @{
        updated_at    = (Get-Date -Format "yyyy-MM-dd HH:mm:ss")
        repo          = $RepoUrl
        zzos_modules  = $moduleCnt
        zzos_active   = $zzosActive.Count
        zzos_total    = $zzosAll.Count
        public_only   = $true
        skills        = @($zzosActive)
    }
    $manifestJson = $manifestObj | ConvertTo-Json -Depth 4
    [System.IO.File]::WriteAllText($ManifestPath, $manifestJson + "`n", (New-Object System.Text.UTF8Encoding($false)))

    Write-Host "      Registered ZZ-OS: $moduleCnt modules ($($zzosActive.Count) active 4-set commands)" -ForegroundColor Green
} else {
    Write-Host "[4/6] Skill registration skipped (-SkipSkillsRegister)" -ForegroundColor DarkGray
}

# [5/6] Apply /zz17wthangeul CLI Hangul anti-garble guard (IDE & Windows Terminal)
if (-not $SkipHangeulGuard) {
    $HgScript = Join-Path $InstallOS "zzos\zz17wthangeul\scripts\zzwthangeul_engine.py"
    if (-not $pyExe) { $pyExe = Find-RealPython }
    if ($pyExe -and (Test-Path -LiteralPath $HgScript)) {
        Write-Host "[5/6] Applying /zz17wthangeul Hangul anti-garble guard..." -ForegroundColor Yellow
        try {
            & $pyExe $HgScript apply --quiet
        } catch {
            Write-Host "      [INFO] Hangul guard skipped: $_" -ForegroundColor DarkYellow
        }
    } else {
        Write-Host "[5/6] Hangul guard skipped (python or script unavailable)" -ForegroundColor DarkGray
    }
} else {
    Write-Host "[5/6] Hangul guard skipped (-SkipHangeulGuard)" -ForegroundColor DarkGray
}

# [6/6] Register zz18mdreader Windows Explorer .md double-click & right-click menu
if (-not $SkipExplorer) {
    $MdInstaller = Join-Path $InstallOS "zzos\zz18mdreader\install_zzmdreader.ps1"
    if (Test-Path -LiteralPath $MdInstaller) {
        Write-Host "[6/6] Registering ZZ MD Reader Explorer (.md double-click/right-click)..." -ForegroundColor Yellow
        & powershell -NoProfile -ExecutionPolicy Bypass -File $MdInstaller
    }
} else {
    Write-Host "[6/6] Explorer association skipped (-SkipExplorer)" -ForegroundColor DarkGray
}

if ($TmpDir -and (Test-Path -LiteralPath $TmpDir)) {
    Remove-Item -LiteralPath $TmpDir -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Host ""
Write-Host "================================================================" -ForegroundColor Green
Write-Host "  [PASS] TigerSYSTEM Public ZZ-OS (01~47) Ready!" -ForegroundColor Green
Write-Host "================================================================" -ForegroundColor Green
Write-Host "  - Installed : $InstallOS\zzos"
Write-Host "  - Config    : $GlobalJson & $WsAgentsJson"
Write-Host "  - Active OS : $moduleCnt ZZ-OS modules ($($zzosActive.Count) 4-set commands)"
Write-Host "  - Hangul    : /zz17wthangeul (/zzwthangeul) anti-garble applied"
Write-Host "  - Explorer  : Double-click any .md file -> ZZ MD Reader"
Write-Host "  - Update    : Re-run the exact same 1-line command anytime"
Write-Host ""
