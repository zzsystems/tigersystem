<#
.SYNOPSIS
    /zz통합피드백 정기 자동 실행(일일·주간·월간) Windows 작업 스케줄러 등록기 (v1.1 — CIM 통일·무충돌)
.DESCRIPTION
    PC 가동 시 정해진 시각에 zz_unified_feedback_engine.py를 실행해
    일일(전일 기준)·주간(최근 7일)·월간(직전 달 전체: --period last-month) 통합 AI 피드백 보고서를 충돌 없이 생성한다.
    전원 OFF 상태였다면 모든 작업이 -StartWhenAvailable에 따라 다음 부팅 직후 자동 보충 실행된다.
    ※ 반드시 본부장님 승인 후 수동 실행한다.
#>
param(
    [ValidateSet("Daily", "Weekly", "Monthly", "All", "Uninstall")]
    [string]$Mode = "All",
    [string]$DailyTime = "06:00",
    [string]$WeeklyTime = "06:35",
    [string]$MonthlyTime = "06:50"
)

$ErrorActionPreference = "Stop"
$EnginePath = Join-Path $PSScriptRoot "zz_unified_feedback_engine.py"
$PythonExe = (Get-Command python -ErrorAction Stop).Source

$TaskDaily   = "ZZOS_통합피드백_일일_전일실적"
$TaskWeekly  = "ZZOS_통합피드백_주간_7일실적"
$TaskMonthly = "ZZOS_통합피드백_월간_전월실적"

if ($Mode -eq "Uninstall") {
    foreach ($t in @($TaskDaily, $TaskWeekly, $TaskMonthly)) {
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

if ($Mode -in @("Daily", "All")) {
    $Action = New-ScheduledTaskAction -Execute $PythonExe -Argument "`"$EnginePath`" --period daily --save"
    $Trigger = New-ScheduledTaskTrigger -Daily -At $DailyTime
    Register-ScheduledTask -TaskName $TaskDaily -Action $Action -Trigger $Trigger -Settings $Settings -Description "/zz통합피드백_일일: 매일 아침 06시 전일 기준 전 AI 실적 및 미자산화 특별 건의 -> tigerzzos/tz04_result/zz통합피드백/일일/[YYYYMMDD]-일일-통합피드백.md" -Force | Out-Null
    Write-Host "[등록 완료] $TaskDaily (매일 $DailyTime -> tz04_result\zz통합피드백\일일\[YYYYMMDD]-일일-통합피드백.md)" -ForegroundColor Green
}

if ($Mode -in @("Weekly", "All")) {
    $Action = New-ScheduledTaskAction -Execute $PythonExe -Argument "`"$EnginePath`" --period weekly --save"
    $Trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday -At $WeeklyTime
    Register-ScheduledTask -TaskName $TaskWeekly -Action $Action -Trigger $Trigger -Settings $Settings -Description "/zz통합피드백-주간: 전일 기준 최근 7일 전 AI 실적 및 미자산화 특별 건의" -Force | Out-Null
    Write-Host "[등록 완료] $TaskWeekly (매주 월요일 $WeeklyTime -> LATEST_WEEKLY.md)" -ForegroundColor Green
}

if ($Mode -in @("Monthly", "All")) {
    $Action = New-ScheduledTaskAction -Execute $PythonExe -Argument "`"$EnginePath`" --period last-month --save"
    # CIM MSFT_TaskMonthlyTrigger로 -StartWhenAvailable·배터리 설정 100% 통일 적용
    $CimTriggerClass = Get-CimClass -ClassName MSFT_TaskMonthlyTrigger -Namespace Root/Microsoft/Windows/TaskScheduler
    $StartDt = (Get-Date -Day 1 -Hour ([int]$MonthlyTime.Split(':')[0]) -Minute ([int]$MonthlyTime.Split(':')[1]) -Second 0).ToString("yyyy-MM-ddTHH:mm:ss")
    $MonthlyTrigger = New-CimInstance -CimClass $CimTriggerClass -ClientOnly
    $MonthlyTrigger.StartBoundary = $StartDt
    $MonthlyTrigger.DaysOfMonth = @(1)
    $MonthlyTrigger.MonthsOfYear = 4095  # 1~12월 전체 비트마스크
    $MonthlyTrigger.Enabled = $true
    Register-ScheduledTask -TaskName $TaskMonthly -Action $Action -Trigger $MonthlyTrigger -Settings $Settings -Description "/zz통합피드백-전월: 매월 1일 직전 달 전체 AI 실적 및 미자산화 특별 건의" -Force | Out-Null
    Write-Host "[등록 완료] $TaskMonthly (매월 1일 $MonthlyTime -> LATEST_LAST_MONTH.md)" -ForegroundColor Green
}

Write-Host "`n공식 결과 저장 위치: $(Join-Path (Split-Path (Split-Path (Split-Path $PSScriptRoot -Parent) -Parent) -Parent) 'tz04_result\zz통합피드백')" -ForegroundColor Cyan
Write-Host "내부 이력 저장 위치: $(Join-Path (Split-Path $PSScriptRoot -Parent) 'reports')" -ForegroundColor DarkCyan
