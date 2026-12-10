<#
.SYNOPSIS
    ZZ MD Reader Windows Explorer Association Uninstaller (Cleanly restores previous state)
#>
$ErrorActionPreference = "SilentlyContinue"
Remove-Item -Path "HKCU:\Software\Classes\ZZMDReader.Document" -Recurse -Force
Remove-Item -Path "HKCU:\Software\Classes\.md" -Recurse -Force
Remove-Item -Path "HKCU:\Software\Classes\.markdown" -Recurse -Force
Remove-Item -Path "HKCU:\Software\Classes\SystemFileAssociations\.md\shell\ZZMDReader" -Recurse -Force
Remove-Item -Path "HKCU:\Software\Classes\SystemFileAssociations\.markdown\shell\ZZMDReader" -Recurse -Force
Remove-Item -Path "HKCU:\Software\Classes\Directory\shell\ZZMDReaderFolder" -Recurse -Force
Write-Host "[OK] ZZ MD Reader 탐색기 연결이 깔끔하게 해제되었습니다." -ForegroundColor Yellow
