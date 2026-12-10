# TigerSYSTEM (ZZ-OS 01~18 3-Set + ZZ-Skills 25) 1-Line Installer & Mirror Updater
# 100% Pure ASCII for universal Windows PowerShell 5.1 & PowerShell 7 compatibility (irm | iex & -File)
param(
    [string]$RepoUrl    = "https://github.com/zzsystems/tigersystem",
    [string]$Branch     = "main",
    [string]$TargetHome = $env:USERPROFILE,
    [switch]$SkipExplorer,
    [switch]$SkipSkillsRegister,
    [switch]$SkipPythonCheck,
    [switch]$SkipHangeulGuard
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
Write-Host "  TigerSYSTEM (ZZ-OS 01~18 3-Set + ZZ-Skills 25) Installer" -ForegroundColor Cyan
Write-Host "================================================================" -ForegroundColor Cyan

$InstallBase  = Join-Path $TargetHome "tigersystem"
$InstallOS    = Join-Path $InstallBase "tigeros"
$SkillsDest   = Join-Path $TargetHome ".gemini\config\skills"
$ManifestPath = Join-Path $InstallOS "installed_manifest.json"
$pyExe        = $null

# [1/6] Check Python 3 (and auto-install user-scope Python 3.12 if missing, no admin needed)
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
if ($PSScriptRoot -and (Test-Path -LiteralPath (Join-Path $PSScriptRoot "tigeros\zzoss"))) {
    $LocalSource = Join-Path $PSScriptRoot "tigeros"
    Write-Host "[2/6] Local package detected: $LocalSource" -ForegroundColor Green
} elseif ($PSScriptRoot -and (Test-Path -LiteralPath (Join-Path $PSScriptRoot "tigeros\zzos"))) {
    $LocalSource = Join-Path $PSScriptRoot "tigeros"
    Write-Host "[2/6] Local legacy package detected: $LocalSource" -ForegroundColor Green
} else {
    Write-Host "[2/6] Downloading latest TigerSYSTEM package from GitHub..." -ForegroundColor Yellow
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
        if (-not (Test-Path -LiteralPath (Join-Path $LocalSource "zzoss")) -and -not (Test-Path -LiteralPath (Join-Path $LocalSource "zzos"))) {
            throw "tigeros\zzoss folder not found inside downloaded archive."
        }
        Write-Host "      Download & extract complete!" -ForegroundColor Green
    } catch {
        Write-Host "[ERROR] GitHub download failed: $_" -ForegroundColor Red
        return
    }
}

# Load previous manifest (for auto-removing obsolete TigerSYSTEM skills on update)
$PrevSkills = @()
if (Test-Path -LiteralPath $ManifestPath) {
    try {
        $prevObj = Get-Content -LiteralPath $ManifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
        if ($prevObj.skills) { $PrevSkills = @($prevObj.skills) }
    } catch {}
}

# [3/6] Mirror sync to %USERPROFILE%\tigersystem\tigeros
Write-Host "[3/6] Syncing standard directory: $InstallOS" -ForegroundColor Yellow
New-Item -ItemType Directory -Path $InstallOS -Force | Out-Null

$SrcResolved = (Resolve-Path -LiteralPath $LocalSource).Path.TrimEnd('\')
$DstResolved = (Resolve-Path -LiteralPath $InstallOS).Path.TrimEnd('\')
if ($SrcResolved -ine $DstResolved) {
    foreach ($sub in @("zzoss", "zzos", "zzskills")) {
        $srcSub = Join-Path $LocalSource $sub
        $dstSub = Join-Path $InstallOS $sub
        if (Test-Path -LiteralPath $srcSub) {
            if (Test-Path -LiteralPath $dstSub) {
                Remove-Item -LiteralPath $dstSub -Recurse -Force
            }
            Copy-Item -LiteralPath $srcSub -Destination $InstallOS -Recurse -Force
        }
    }
    Get-ChildItem -LiteralPath $LocalSource -File | ForEach-Object {
        Copy-Item -LiteralPath $_.FullName -Destination $InstallOS -Force
    }
}

# [4/6] Register Antigravity global skills + clean up deleted TigerSYSTEM skills only
$zzossCount = 0
$zzskillCount = 0
$removedCount = 0
$CurrentSkills = New-Object System.Collections.Generic.List[string]

if (-not $SkipSkillsRegister) {
    Write-Host "[4/6] Syncing Antigravity global skills: $SkillsDest" -ForegroundColor Yellow
    New-Item -ItemType Directory -Path $SkillsDest -Force | Out-Null

    $PrimaryOsDir = Join-Path $InstallOS "zzoss"
    if (-not (Test-Path -LiteralPath $PrimaryOsDir)) {
        $PrimaryOsDir = Join-Path $InstallOS "zzos"
    }

    Get-ChildItem -LiteralPath $PrimaryOsDir -Directory | ForEach-Object {
        $skillMd = Join-Path $_.FullName "SKILL.md"
        if (Test-Path -LiteralPath $skillMd) {
            $dstSkill = Join-Path $SkillsDest $_.Name
            if (Test-Path -LiteralPath $dstSkill) { Remove-Item -LiteralPath $dstSkill -Recurse -Force }
            Copy-Item -LiteralPath $_.FullName -Destination $SkillsDest -Recurse -Force
            $CurrentSkills.Add($_.Name)
            $zzossCount++
        }
    }

    $ZzskillsDir = Join-Path $InstallOS "zzskills"
    if (Test-Path -LiteralPath $ZzskillsDir) {
        Get-ChildItem -LiteralPath $ZzskillsDir -Directory | ForEach-Object {
            $dstSkill = Join-Path $SkillsDest $_.Name
            if (Test-Path -LiteralPath $dstSkill) { Remove-Item -LiteralPath $dstSkill -Recurse -Force }
            Copy-Item -LiteralPath $_.FullName -Destination $SkillsDest -Recurse -Force
            $CurrentSkills.Add($_.Name)
            $zzskillCount++
        }
    }

    foreach ($oldName in $PrevSkills) {
        if (-not $CurrentSkills.Contains($oldName)) {
            $obsoleteDir = Join-Path $SkillsDest $oldName
            if (Test-Path -LiteralPath $obsoleteDir) {
                Remove-Item -LiteralPath $obsoleteDir -Recurse -Force
                Write-Host "      [CLEANUP] Removed obsolete skill: $oldName" -ForegroundColor DarkYellow
                $removedCount++
            }
        }
    }

    $manifestObj = @{
        updated_at = (Get-Date -Format "yyyy-MM-dd HH:mm:ss")
        repo       = $RepoUrl
        skills     = @($CurrentSkills)
    }
    $manifestJson = $manifestObj | ConvertTo-Json -Depth 4
    [System.IO.File]::WriteAllText($ManifestPath, $manifestJson, (New-Object System.Text.UTF8Encoding($false)))

    Write-Host "      Sync complete: zzoss=$zzossCount (01~18 3-set), zzskills=$zzskillCount, removed=$removedCount" -ForegroundColor Green
} else {
    Write-Host "[4/6] Skill registration skipped (-SkipSkillsRegister)" -ForegroundColor DarkGray
}

# [5/6] Apply /zz17wthangeul CLI Hangul anti-garble guard (IDE & Windows Terminal)
if (-not $SkipHangeulGuard) {
    $HgScript = Join-Path $InstallOS "zzoss\zz17wthangeul\scripts\zzwthangeul_engine.py"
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
    $MdInstaller = Join-Path $InstallOS "zzoss\zz18mdreader\install_zzmdreader.ps1"
    if (-not (Test-Path -LiteralPath $MdInstaller)) {
        $MdInstaller = Join-Path $InstallOS "zzos\zzmdreader\install_zzmdreader.ps1"
    }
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
Write-Host "  [PASS] TigerSYSTEM (ZZ-OS 01~18 + ZZ-Skills 25) Installed!" -ForegroundColor Green
Write-Host "================================================================" -ForegroundColor Green
Write-Host "  - Installed : $InstallOS"
Write-Host "  - Skills    : $SkillsDest (zzoss $zzossCount + zzskills $zzskillCount)"
Write-Host "  - 3-Set OS  : /zz01basecamp../zz18mdreader (EN + KR aliases included)"
Write-Host "  - Hangul    : /zz17wthangeul (/zzwthangeul) anti-garble applied"
Write-Host "  - Explorer  : Double-click any .md file -> ZZ MD Reader"
Write-Host "  - Update    : Re-run the exact same 1-line command anytime"
Write-Host ""
