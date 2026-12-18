<#
.SYNOPSIS
    ZZ MD Reader Windows Explorer .md/.markdown Double-Click + Right-Click Context Menu Installer (HKCU, No Admin Required)
#>
$ErrorActionPreference = "Stop"
$VbsPath = Join-Path $PSScriptRoot "zzmdreader_launch.vbs"
$CmdStr  = "wscript.exe `"$VbsPath`" `"%1`""

# 1. Register ProgID (ZZMDReader.Document) under HKCU\Software\Classes
$ProgId = "HKCU:\Software\Classes\ZZMDReader.Document"
New-Item -Path "$ProgId\shell\open\command" -Force | Out-Null
Set-ItemProperty -Path $ProgId -Name "(Default)" -Value "Markdown Document (ZZ MD Reader)"
Set-ItemProperty -Path "$ProgId\shell\open" -Name "(Default)" -Value "ZZ MD Reader로 열기"
Set-ItemProperty -Path "$ProgId\shell\open" -Name "FriendlyAppName" -Value "ZZ MD Reader"
Set-ItemProperty -Path "$ProgId\shell\open\command" -Name "(Default)" -Value $CmdStr

# 2. Associate .md and .markdown double-click + OpenWithProgids
foreach ($ext in @(".md", ".markdown")) {
    $ExtKey = "HKCU:\Software\Classes\$ext"
    New-Item -Path "$ExtKey\OpenWithProgids" -Force | Out-Null
    Set-ItemProperty -Path $ExtKey -Name "(Default)" -Value "ZZMDReader.Document"
    New-ItemProperty -Path "$ExtKey\OpenWithProgids" -Name "ZZMDReader.Document" -PropertyType Binary -Value ([byte[]]@()) -Force | Out-Null

    # Explicit Right-Click menu on .md files
    $CtxKey = "HKCU:\Software\Classes\SystemFileAssociations\$ext\shell\ZZMDReader"
    New-Item -Path "$CtxKey\command" -Force | Out-Null
    Set-ItemProperty -Path $CtxKey -Name "(Default)" -Value "📖 ZZ MD Reader로 열기 (StackEdit+Marp)"
    Set-ItemProperty -Path "$CtxKey\command" -Name "(Default)" -Value $CmdStr
}

# 3. Right-Click menu on Folders (Open entire folder in Left Sidebar Tree!)
$DirCtx = "HKCU:\Software\Classes\Directory\shell\ZZMDReaderFolder"
New-Item -Path "$DirCtx\command" -Force | Out-Null
Set-ItemProperty -Path $DirCtx -Name "(Default)" -Value "📖 이 폴더를 ZZ MD Reader로 열기"
Set-ItemProperty -Path "$DirCtx\command" -Name "(Default)" -Value "wscript.exe `"$VbsPath`" `"%V`""

# 4. Notify Windows Shell to refresh file associations immediately
Add-Type -TypeDefinition @"
using System;
using System.Runtime.InteropServices;
public class ShellNotify {
    [DllImport("shell32.dll")]
    public static extern void SHChangeNotify(uint wEventId, uint uFlags, IntPtr dwItem1, IntPtr dwItem2);
}
"@
[ShellNotify]::SHChangeNotify(0x08000000, 0x0000, [IntPtr]::Zero, [IntPtr]::Zero)

Write-Host "[PASS] Windows 탐색기 .md/.markdown 더블클릭 + 우클릭(파일·폴더) 연결 완료!" -ForegroundColor Green
