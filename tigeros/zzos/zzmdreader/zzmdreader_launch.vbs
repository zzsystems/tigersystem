Set fso = CreateObject("Scripting.FileSystemObject")
Set sh = CreateObject("WScript.Shell")
Dim scriptDir, pyScript, pyw, arg, cmd
scriptDir = fso.GetParentFolderName(WScript.ScriptFullName)
pyScript = scriptDir & "\zzmdreader.py"
pyw = "pythonw.exe"
If fso.FileExists("C:\Python314\pythonw.exe") Then
    pyw = """C:\Python314\pythonw.exe"""
ElseIf fso.FileExists("C:\Python313\pythonw.exe") Then
    pyw = """C:\Python313\pythonw.exe"""
ElseIf fso.FileExists("C:\Python312\pythonw.exe") Then
    pyw = """C:\Python312\pythonw.exe"""
End If
arg = ""
If WScript.Arguments.Count > 0 Then
    arg = " """ & WScript.Arguments(0) & """"
End If
cmd = pyw & " """ & pyScript & """" & arg
sh.Run cmd, 0, False
