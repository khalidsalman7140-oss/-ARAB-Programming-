# Windows source installation; not tested on Windows in this review.
[CmdletBinding()] param([string]$Destination=(Join-Path $env:LOCALAPPDATA 'arab-lang'),[switch]$WithVSCode)
$ErrorActionPreference='Stop'
$Source=(Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$Destination=[IO.Path]::GetFullPath($Destination)
if ($Destination.StartsWith($Source+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase) -or $Destination -eq $Source) { throw 'وجهة داخل المصدر غير مسموحة' }
$Exe=Join-Path $Source 'runtime\win32-x64\arab.exe'
if (!(Test-Path $Exe)) {
    & python -c "import sys, packaging; assert sys.version_info >= (3,10)"
    if ($LASTEXITCODE -ne 0) { throw 'يلزم Python 3.10+ وpackaging. نفذ python -m pip install -r requirements.txt' }
    Write-Warning 'لا محرك Windows مستقل في هذا المرشح؛ سيستخدم Python من النظام.'
}
if (Test-Path "$Destination.previous") { throw 'انقل النسخة .previous المحفوظة قبل التحديث' }
$Stage="$Destination.stage-$([guid]::NewGuid())"
New-Item -ItemType Directory -Force $Stage | Out-Null
try {
    foreach($Item in @('arab','arab.py','bin','runtime','docs','examples','LICENSE','requirements.txt','release')) {
        $Path=Join-Path $Source $Item
        if(Test-Path $Path){ Copy-Item -LiteralPath $Path -Destination $Stage -Recurse -Force }
    }
    & (Join-Path $Stage 'bin\arab.bat') اعرض الإصدار
    if ($LASTEXITCODE -ne 0) { throw 'فشل فحص التثبيت المرحلي' }
    if (Test-Path $Destination) { Move-Item -LiteralPath $Destination -Destination "$Destination.previous" }
    Move-Item -LiteralPath $Stage -Destination $Destination
    Set-Content -LiteralPath (Join-Path $Destination '.arab-installed') -Value '1.1.7-preview' -Encoding utf8
    if (Test-Path (Join-Path "$Destination.previous" '.path-added')) {
        Copy-Item -LiteralPath (Join-Path "$Destination.previous" '.path-added') -Destination (Join-Path $Destination '.path-added')
    }
    $Bin=Join-Path $Destination 'bin'
    $UserPath=[Environment]::GetEnvironmentVariable('Path','User')
    Set-Content -LiteralPath (Join-Path $Destination '.path-before-install.txt') -Value $UserPath -Encoding utf8
    $Entries=@($UserPath -split ';' | Where-Object { $_ })
    if (!($Entries | Where-Object { $_.TrimEnd('\') -ieq $Bin.TrimEnd('\') })) {
        [Environment]::SetEnvironmentVariable('Path',(($Entries + $Bin) -join ';'),'User')
        Set-Content -LiteralPath (Join-Path $Destination '.path-added') -Value $Bin -Encoding utf8
    }
    if ($WithVSCode) {
        & code --install-extension (Join-Path $Destination 'release\ARAB-Language-Latest.vsix')
        if($LASTEXITCODE -ne 0){throw 'تم تثبيت المحرك لكن فشل تثبيت VSIX'}
    }
    Write-Host "تم التثبيت في $Destination. أعد فتح الطرفية. Windows غير مختبر في هذه المراجعة."
} finally { if(Test-Path $Stage){ Remove-Item -LiteralPath $Stage -Recurse -Force } }
