[CmdletBinding()] param([string]$Destination=(Join-Path $env:LOCALAPPDATA 'arab-lang'))
$ErrorActionPreference='Stop'
if (!(Test-Path (Join-Path $Destination '.arab-installed'))) { throw 'علامة تثبيت عرب غير موجودة؛ لا حذف' }
$Marker=Join-Path $Destination '.path-added'
if(Test-Path $Marker){
    $Bin=(Get-Content -LiteralPath $Marker -Raw).Trim()
    $Entries=@([Environment]::GetEnvironmentVariable('Path','User') -split ';' | Where-Object { $_ -and $_.TrimEnd('\') -ine $Bin.TrimEnd('\') })
    [Environment]::SetEnvironmentVariable('Path',($Entries -join ';'),'User')
}
Remove-Item -LiteralPath $Destination -Recurse -Force
Write-Host 'أزيل المحرك ومساره المضاف فقط؛ حُفظت المكتبات والنسخ السابقة. أزل الإضافة من VS Code يدوياً إذا رغبت.'
