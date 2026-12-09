<#
.SYNOPSIS
    TigerSYSTEM (ZZ-OS + ZZ-Skills) 깔끔한 제거 및 탐색기 연결 원복기
.DESCRIPTION
    사용자 개인 문서/프로젝트는 절대 삭제하지 않고,
    1) ZZ MD Reader 탐색기 .md 연결 해제
    2) ~/.gemini/config/skills 에 설치된 TigerSYSTEM 스킬 폴더만 선택 제거
#>
param(
    [string]$TargetHome = $env:USERPROFILE,
    [switch]$RemoveTigerOSFolder,
    [switch]$SkipExplorer
)

$ErrorActionPreference = "SilentlyContinue"
Write-Host "=== TigerSYSTEM 제거 시작 ===" -ForegroundColor Yellow

$InstallOS  = Join-Path $TargetHome "tigersystem\tigeros"
$SkillsDest = Join-Path $TargetHome ".gemini\config\skills"

# 1. zzmdreader 탐색기 연결 해제
if (-not $SkipExplorer) {
    $MdUninstaller = Join-Path $InstallOS "zzos\zzmdreader\uninstall_zzmdreader.ps1"
    if (Test-Path -LiteralPath $MdUninstaller) {
        & powershell -NoProfile -ExecutionPolicy Bypass -File $MdUninstaller
    }
}

# 2. 등록된 zzos / zzskills 스킬만 제거 (-LiteralPath로 [0001] 대괄호 폴더명 완벽 지원)
foreach ($sub in @("zzos", "zzskills")) {
    $srcDir = Join-Path $InstallOS $sub
    if (Test-Path -LiteralPath $srcDir) {
        Get-ChildItem -LiteralPath $srcDir -Directory | ForEach-Object {
            $dst = Join-Path $SkillsDest $_.Name
            if (Test-Path -LiteralPath $dst) {
                Remove-Item -LiteralPath $dst -Recurse -Force
                Write-Host "  [제거] $dst" -ForegroundColor DarkGray
            }
        }
    }
}

if ($RemoveTigerOSFolder -and (Test-Path -LiteralPath $InstallOS)) {
    Remove-Item -LiteralPath $InstallOS -Recurse -Force
    Write-Host "  [제거] $InstallOS" -ForegroundColor DarkGray
}

Write-Host "[OK] TigerSYSTEM 스킬 및 탐색기 연결이 깔끔하게 원복되었습니다." -ForegroundColor Green
