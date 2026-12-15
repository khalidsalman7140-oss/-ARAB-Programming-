# Windows-only acceptance smoke; NOT executed by the Linux authoring environment.
[CmdletBinding()] param([switch]$IncludeInstaller)
$ErrorActionPreference='Stop'
if ([Environment]::OSVersion.Platform -ne [PlatformID]::Win32NT) { throw 'This test must run on Windows, not Wine/Linux.' }
$Root=(Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$Exe=Join-Path $Root 'runtime\win32-x64\arab.exe'
if (!(Test-Path $Exe)) { throw 'Build the Windows bundle on Windows first: python tools/build_runtime.py' }
$Utf8=New-Object System.Text.UTF8Encoding($false)
[Console]::InputEncoding=$Utf8;[Console]::OutputEncoding=$Utf8;$global:OutputEncoding=$Utf8
$Temp=Join-Path ([IO.Path]::GetTempPath()) ('عرب مسار '+[guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory $Temp | Out-Null
$Results=New-Object System.Collections.Generic.List[object]
function Check-Output([string]$Name,[string]$Expected,[scriptblock]$Action) {
    $Actual=(& $Action | Out-String)
    $Code=$LASTEXITCODE
    $Ok=($Code -eq 0 -and $Actual.Contains($Expected))
    $Results.Add([pscustomobject]@{test=$Name;method='Actual Windows executable, pipes/CLI; not glyph/GUI proof';expected=$Expected;actual=$Actual;exit=$Code;status=$(if($Ok){'PASS'}else{'FAIL'})})
    if(!$Ok){throw "Test failed: $Name`n$Actual"}
}
try {
    Check-Output 'Version' '1.1.4-preview' { & $Exe اعرض الإصدار }
    $Program=Join-Path $Temp 'أول برنامج.arab'
    $Source=@'
اجعل الاسم = اسأل("الاسم: ")
اطبع("أهلاً"، الاسم)
اطبع("العربية English 123 ١٢٣ ۱۲۳ ؟ ، !")
استورد بايثون باسم ب
اجعل ر = ب.اربط(ب.استورد("math")، {"جذر": "sqrt"})
اطبع(ر.جذر(٨١))
'@
    [IO.File]::WriteAllText($Program,$Source,$Utf8)
    Check-Output 'Arabic input/output' 'أهلاً خالد ١۲' { 'خالد ١۲' | & $Exe شغل $Program }
    Check-Output 'Mixed Unicode' 'العربية English 123 ١٢٣ ۱۲۳ ؟ ، !' { 'خالد' | & $Exe شغل $Program }
    Check-Output 'Python standard-library bridge in bundle' '9.0' { 'خالد' | & $Exe شغل $Program }
    if($IncludeInstaller){
        $Destination=Join-Path $Temp 'تثبيت عرب'
        & (Join-Path $Root 'install\install.ps1') -Destination $Destination
        if(!(Test-Path (Join-Path $Destination '.arab-installed'))){throw 'Installer marker missing'}
        Check-Output 'Installed launcher' '1.1.4-preview' { & (Join-Path $Destination 'bin\arab.bat') اعرض الإصدار }
        & (Join-Path $Root 'install\uninstall.ps1') -Destination $Destination
        if(Test-Path $Destination){throw 'Uninstall left install directory'}
        $Results.Add([pscustomobject]@{test='Installer and uninstaller';method='Actual Windows PowerShell scripts';expected='install then remove';actual='marker created, launcher ran, directory removed';status='PASS'})
    }
} finally {
    $Report=Join-Path $Root 'reports\windows-smoke.json'
    $Results | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $Report -Encoding UTF8
    if($IncludeInstaller -and $Destination -and (Test-Path (Join-Path $Destination '.arab-installed'))){
        & (Join-Path $Root 'install\uninstall.ps1') -Destination $Destination
    }
    Remove-Item -LiteralPath $Temp -Recurse -Force
}
Write-Host 'Windows CLI smoke complete. Manually verify VS Code Run, Windows Terminal glyph shaping, RTL, clipboard and cursor movement.'
