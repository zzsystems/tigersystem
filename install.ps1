# TigerSYSTEM (ZZ-OS + ZZ-Skills) 1-Line Installer
<#
.SYNOPSIS
    TigerSYSTEM (ZZ-OS + ZZ-Skills) 1줄 원클릭 설치기
.DESCRIPTION
    1) GitHub (https://github.com/zzsystems/tigersystem)에서 최신 tigeros 패키지를 내려받거나
       이미 다운로드(ZIP/git clone)된 현재 폴더에서 설치합니다.
    2) tigeros/zzos (15개 공식 모듈) 및 tigeros/zzskills (25개 스킬)를
       %USERPROFILE%\tigersystem\tigeros 및 %USERPROFILE%\.gemini\config\skills 에 자동 등록합니다.
    3) zzmdreader의 Windows 탐색기 .md 더블클릭·우클릭 연결을 자동 설정합니다 (-SkipExplorer 로 생략 가능).
.EXAMPLE
    # 원격 1줄 설치 (PowerShell)
    irm https://raw.githubusercontent.com/zzsystems/tigersystem/main/install.ps1 | iex

    # ZIP 다운로드 또는 git clone 후 로컬 설치
    .\install.ps1
#>
param(
    [string]$RepoUrl    = "https://github.com/zzsystems/tigersystem",
    [string]$Branch     = "main",
    [string]$TargetHome = $env:USERPROFILE,
    [switch]$SkipExplorer,
    [switch]$SkipSkillsRegister
)

$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "  🐯 TigerSYSTEM (ZZ-OS 15 + ZZ-Skills 25) 원클릭 설치기" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan

$InstallBase = Join-Path $TargetHome "tigersystem"
$InstallOS   = Join-Path $InstallBase "tigeros"
$SkillsDest  = Join-Path $TargetHome ".gemini\config\skills"

# 1. 소스 위치 판별 (로컬 ZIP/clone 실행 vs 원격 irm | iex 실행)
$LocalSource = ""
if ($PSScriptRoot -and (Test-Path (Join-Path $PSScriptRoot "tigeros\zzos"))) {
    $LocalSource = Join-Path $PSScriptRoot "tigeros"
    Write-Host "[1/4] 로컬 패키지 감지: $LocalSource" -ForegroundColor Green
} else {
    Write-Host "[1/4] GitHub에서 최신 TigerSYSTEM 패키지 다운로드 중..." -ForegroundColor Yellow
    $TmpDir = Join-Path ([System.IO.Path]::GetTempPath()) ("tigersystem_install_" + [Guid]::NewGuid().ToString("N").Substring(0,8))
    New-Item -ItemType Directory -Path $TmpDir -Force | Out-Null
    $ZipUrl  = "$RepoUrl/archive/refs/heads/$Branch.zip"
    $ZipFile = Join-Path $TmpDir "tigersystem.zip"
    try {
        Invoke-WebRequest -Uri $ZipUrl -OutFile $ZipFile -UseBasicParsing
        Expand-Archive -Path $ZipFile -DestinationPath $TmpDir -Force
        $Extracted = Get-ChildItem -Path $TmpDir -Directory | Select-Object -First 1
        $LocalSource = Join-Path $Extracted.FullName "tigeros"
        if (-not (Test-Path (Join-Path $LocalSource "zzos"))) {
            throw "다운로드한 패키지에서 tigeros\zzos 폴더를 찾을 수 없습니다."
        }
        Write-Host "      다운로드 및 압축 해제 완료!" -ForegroundColor Green
    } catch {
        Write-Host "[ERROR] GitHub 다운로드 실패: $_" -ForegroundColor Red
        Write-Host "        저장소($RepoUrl)가 Public 상태인지 확인하거나 ZIP을 직접 받아 .\install.ps1 을 실행하세요." -ForegroundColor Yellow
        exit 1
    }
}

# 2. %USERPROFILE%\tigersystem\tigeros 로 복사 (기존 사용자 작업 폴더는 건드리지 않음)
Write-Host "[2/4] 표준 경로 설치: $InstallOS" -ForegroundColor Yellow
New-Item -ItemType Directory -Path $InstallOS -Force | Out-Null

$SrcResolved = (Resolve-Path $LocalSource).Path.TrimEnd('\')
$DstResolved = (Resolve-Path $InstallOS).Path.TrimEnd('\')
if ($SrcResolved -ine $DstResolved) {
    Copy-Item -Path (Join-Path $LocalSource "*") -Destination $InstallOS -Recurse -Force
}

# 3. Antigravity 전역 스킬 등록 (~/.gemini/config/skills/)
$zzosCount = 0
$zzskillCount = 0
if (-not $SkipSkillsRegister) {
    Write-Host "[3/4] Antigravity 전역 스킬 등록: $SkillsDest" -ForegroundColor Yellow
    New-Item -ItemType Directory -Path $SkillsDest -Force | Out-Null

    # 3-A. tigeros/zzos/* (15개 공식 모듈)
    $ZzosDir = Join-Path $InstallOS "zzos"
    Get-ChildItem -LiteralPath $ZzosDir -Directory | ForEach-Object {
        $skillMd = Join-Path $_.FullName "SKILL.md"
        if (Test-Path -LiteralPath $skillMd) {
            Copy-Item -LiteralPath $_.FullName -Destination $SkillsDest -Recurse -Force
            $zzosCount++
        }
    }

    # 3-B. tigeros/zzskills/* (25개 등록 스킬 — 대괄호 [0001] 안전 복사)
    $ZzskillsDir = Join-Path $InstallOS "zzskills"
    if (Test-Path -LiteralPath $ZzskillsDir) {
        Get-ChildItem -LiteralPath $ZzskillsDir -Directory | ForEach-Object {
            Copy-Item -LiteralPath $_.FullName -Destination $SkillsDest -Recurse -Force
            $zzskillCount++
        }
    }
    Write-Host "      등록 완료: zzos 모듈 ${zzosCount}개 + zzskills 자산 ${zzskillCount}개" -ForegroundColor Green
} else {
    Write-Host "[3/4] 스킬 등록 생략 (-SkipSkillsRegister)" -ForegroundColor DarkGray
}

# 4. zzmdreader Windows 탐색기 .md 더블클릭·우클릭 연결
if (-not $SkipExplorer) {
    $MdInstaller = Join-Path $InstallOS "zzos\zzmdreader\install_zzmdreader.ps1"
    if (Test-Path $MdInstaller) {
        Write-Host "[4/4] ZZ MD Reader 탐색기(.md 더블클릭/우클릭) 연결 설정 중..." -ForegroundColor Yellow
        & powershell -NoProfile -ExecutionPolicy Bypass -File $MdInstaller
    }
} else {
    Write-Host "[4/4] 탐색기 .md 연결 생략 (-SkipExplorer)" -ForegroundColor DarkGray
}

# 임시 다운로드 폴더 정리
if ($TmpDir -and (Test-Path $TmpDir)) {
    Remove-Item -Path $TmpDir -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Host ""
Write-Host "============================================================" -ForegroundColor Green
Write-Host "  ✅ TigerSYSTEM 설치 완료!" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Green
Write-Host "  • 설치 위치 : $InstallOS"
Write-Host "  • 스킬 등록 : $SkillsDest (zzos ${zzosCount}개 + zzskills ${zzskillCount}개)"
Write-Host "  • 바로 사용 : 채팅창에서 /zzmdreader, /zzcopy, /zzcmd, /zzstart 등 호출"
Write-Host "  • 탐색기    : 아무 .md 파일이나 더블클릭 → ZZ MD Reader (StackEdit+Marp) 실행"
Write-Host "  • 제거 방법 : .\uninstall.ps1 실행 시 깔끔하게 원복"
Write-Host ""
