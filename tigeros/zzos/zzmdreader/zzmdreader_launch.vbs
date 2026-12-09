Set fso = CreateObject("Scripting.FileSystemObject")
Set sh = CreateObject("WScript.Shell")
Dim scriptDir, pyScript, pyw, arg, cmd, localApp, candidates, c
scriptDir = fso.GetParentFolderName(WScript.ScriptFullName)
pyScript = scriptDir & "\zzmdreader.py"
localApp = sh.ExpandEnvironmentStrings("%LOCALAPPDATA%")

pyw = "pythonw.exe"
candidates = Array( _
    "C:\Python314\pythonw.exe", _
    "C:\Python313\pythonw.exe", _
    "C:\Python312\pythonw.exe", _
    "C:\Python311\pythonw.exe", _
    localApp & "\Programs\Python\Python314\pythonw.exe", _
    localApp & "\Programs\Python\Python313\pythonw.exe", _
    localApp & "\Programs\Python\Python312\pythonw.exe", _
    localApp & "\Programs\Python\Python311\pythonw.exe", _
    localApp & "\Programs\Python\Python310\pythonw.exe" _
)
For Each c In candidates
    If fso.FileExists(c) Then
        pyw = """" & c & """"
        Exit For
    End If
Next

arg = ""
If WScript.Arguments.Count > 0 Then
    arg = " """ & WScript.Arguments(0) & """"
End If
cmd = pyw & " """ & pyScript & """" & arg
sh.Run cmd, 0, False
