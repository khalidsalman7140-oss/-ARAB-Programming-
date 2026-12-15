# Session-local only; no profile or registry editing. Does not fix bidi/shaping.
$Utf8=New-Object System.Text.UTF8Encoding($false)
[Console]::InputEncoding=$Utf8
[Console]::OutputEncoding=$Utf8
$global:OutputEncoding=$Utf8
Write-Host 'UTF-8 للجلسة الحالية. العربية English 123 ١٢٣ ۱۲۳ ؟ ، !'
