<#
.SYNOPSIS
    /zz우리팀 정기 반복업무(RPA-001) Windows 작업 스케줄러 자동 등록 스크립트 (무충돌 분리판 v2.1)
.DESCRIPTION
    PC 가동 시 정해진 시각에 zz_team_engine.py를 자동 실행하여 reports/ 폴더에
    주간 보고서(LATEST_WEEKLY.md)와 일일 보고서(LATEST_DAILY.md)를 충돌 없이 별도 생성한다.
    전원 OFF 상태였다면 -StartWhenAvailable 옵션에 따라 다음 부팅 직후 자동 보충 실행된다.
    ※ 반드시 본부장님 승인 후 수동 실행한다.
#>
param(
    [ValidateSet("WeeklyMonday", "DailyMorning", "Both", "Uninstall")]
    [string]$Mode = "Both",
    [string]$WeeklyTime = "06:30",
    [string]$DailyTime = "06:40"
)

$ErrorActionPreference = "Stop"
$EnginePath = Join-Path $PSScriptRoot "zz_team_engine.py"
$PythonExe = (Get-Command python -ErrorAction Stop).Source

$WeeklyTaskName = "ZZOS_우리팀_RPA001_주간자산화결산"
$DailyTaskName  = "ZZOS_우리팀_RPA001_일일어제결산"

if ($Mode -eq "Uninstall") {
    foreach ($t in @($WeeklyTaskName, $DailyTaskName)) {
        if (Get-ScheduledTask -TaskName $t -ErrorAction SilentlyContinue) {
            Unregister-ScheduledTask -TaskName $t -Confirm:$false
            Write-Host "[제거 완료] $t" -ForegroundColor Yellow
        }
    }
    exit 0
}

$Settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -ExecutionTimeLimit (New-TimeSpan -Minutes 5)

if ($Mode -in @("WeeklyMonday", "Both")) {
    $Action = New-ScheduledTaskAction -Execute $PythonExe -Argument "`"$EnginePath`" --days 7 --save --tag WEEKLY"
    $Trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday -At $WeeklyTime
    Register-ScheduledTask -TaskName $WeeklyTaskName -Action $Action -Trigger $Trigger -Settings $Settings -Description "/zz우리팀 RPA-001 매주 월요일 7일 작업 결산 및 미자산화 역제안 자동 보고" -Force | Out-Null
    Write-Host "[등록 완료] $WeeklyTaskName (매주 월요일 $WeeklyTime -> LATEST_WEEKLY.md)" -ForegroundColor Green
}

if ($Mode -in @("DailyMorning", "Both")) {
    $Action = New-ScheduledTaskAction -Execute $PythonExe -Argument "`"$EnginePath`" --days 1 --save --tag DAILY"
    $Trigger = New-ScheduledTaskTrigger -Daily -At $DailyTime
    Register-ScheduledTask -TaskName $DailyTaskName -Action $Action -Trigger $Trigger -Settings $Settings -Description "/zz우리팀 RPA-001 매일 아침 어제 작업 결산 및 미자산화 점검 자동 보고" -Force | Out-Null
    Write-Host "[등록 완료] $DailyTaskName (매일 $DailyTime -> LATEST_DAILY.md)" -ForegroundColor Green
}

Write-Host "`n보고서 저장 위치: $(Join-Path (Split-Path $PSScriptRoot -Parent) 'reports')" -ForegroundColor Cyan
