<#
.SYNOPSIS
    /zzos 단축키 통합 CLI 진입점 (%USERPROFILE%\TigerSYSTEM\tigerzzos)
.DESCRIPTION
    - /zzos 단축키 실행: team(우리팀), feedback(통합피드백), list(단축키 목록)
    - /zzassetization 및 /zzrecall 호출은 자동으로 zzassetization_zzrecall 금고 엔진으로 중계
.EXAMPLE
    .\zzos.ps1 team --days 7 --save
    .\zzos.ps1 feedback 일일 --save
    .\zzos.ps1 list
    .\zzos.ps1 assetization
    .\zzos.ps1 callup 0024
    .\zzos.ps1 recall 0001
#>
$ErrorActionPreference = "Stop"
$Root = $PSScriptRoot
$VaultRoot = Join-Path (Split-Path $Root -Parent) "zzassetization_zzrecall"
[string[]]$ArgList = @($args)

if ($ArgList.Count -eq 0 -or $ArgList[0].ToLower() -in @("list", "help", "목록")) {
    Write-Host "=== /zzos 나만의 단축키 목록 ($Root) ===" -ForegroundColor Cyan
    Write-Host "  /zz우리팀       -> .\zzos.ps1 team --days 7 --save"
    Write-Host "  /zz통합피드백   -> .\zzos.ps1 feedback 일일 --save"
    Get-ChildItem (Join-Path $Root "zz_commands") -Filter "*.md" -ErrorAction SilentlyContinue | Sort-Object Name | ForEach-Object {
        $cmd = "/" + $_.BaseName
        Write-Host ("  {0,-18} -> zz_commands\{1}" -f $cmd, $_.Name)
    }
    Write-Host ""
    Write-Host "=== 검증 기법·스킬 금고 (유일한 입구/출구 · 한글 병행) ===" -ForegroundColor Yellow
    Write-Host "  /zzassetization (= /zz자산등록)                     -> $VaultRoot\zzassetization.ps1"
    Write-Host "  /zzcallup[0001] (= /zz우렁각시[0001] · 구 /zzrecall) -> $VaultRoot\zzcallup.ps1 0001"
    Write-Host "  /zzskills[0001] (= /zz우렁금고[0001])               -> 자동으로 /zzcallup[0001] 전환 실행"
    exit 0
}

$cmdKey = $ArgList[0].ToLower()
if ($cmdKey -in @("team", "우리팀", "zz우리팀")) {
    [string[]]$rest = if ($ArgList.Count -gt 1) { $ArgList[1..($ArgList.Count - 1)] } else { @() }
    python (Join-Path $Root "zz_우리팀\scripts\zz_team_engine.py") @rest
    exit $LASTEXITCODE
}

if ($cmdKey -in @("feedback", "통합피드백", "zz통합피드백")) {
    $period = if ($ArgList.Count -ge 2 -and -not $ArgList[1].StartsWith("-")) { $ArgList[1] } else { "daily" }
    [string[]]$rest = @()
    if ($ArgList.Count -gt 2) {
        $rest = $ArgList[2..($ArgList.Count - 1)]
    } elseif ($ArgList.Count -eq 2 -and $ArgList[1].StartsWith("-")) {
        $rest = @($ArgList[1])
    }
    python (Join-Path $Root "zz_통합피드백\scripts\zz_unified_feedback_engine.py") --period $period @rest
    exit $LASTEXITCODE
}

if ($cmdKey -in @("assetization", "zzassetization", "자산화", "자산등록", "zz자산등록")) {
    [string[]]$rest = if ($ArgList.Count -gt 1) { $ArgList[1..($ArgList.Count - 1)] } else { @("list") }
    python (Join-Path $VaultRoot "engine\zz_vault.py") @rest
    exit $LASTEXITCODE
}

if ($cmdKey -in @("callup", "zzcallup", "콜업", "recall", "zzrecall", "리콜", "호출", "우렁각시", "zz우렁각시")) {
    [string[]]$rest = if ($ArgList.Count -gt 1) { $ArgList[1..($ArgList.Count - 1)] } else { @("list") }
    python (Join-Path $VaultRoot "engine\zz_vault.py") callup @rest
    exit $LASTEXITCODE
}

if ($cmdKey -in @("skills", "zzskills", "우렁금고", "zz우렁금고", "vault")) {
    [string[]]$rest = if ($ArgList.Count -gt 1) { $ArgList[1..($ArgList.Count - 1)] } else { @("list") }
    python (Join-Path $VaultRoot "engine\zz_vault.py") 우렁금고 @rest
    exit $LASTEXITCODE
}

python (Join-Path $VaultRoot "engine\zz_vault.py") @ArgList
exit $LASTEXITCODE
