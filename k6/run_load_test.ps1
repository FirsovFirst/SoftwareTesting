# Запуск нагрузочного теста k6 без добавления k6 в PATH.
# k6 часто устанавливается в "C:\Program Files\k6\k6.exe" (winget).
$k6Exe = "C:\Program Files\k6\k6.exe"
if (-not (Test-Path $k6Exe)) {
    Write-Error "k6 не найден по пути: $k6Exe. Установите: winget install --id GrafanaLabs.k6"
    exit 1
}
$vus = if ($env:VUS) { $env:VUS } else { "10" }
$duration = if ($env:DURATION) { $env:DURATION } else { "30s" }
& $k6Exe run "$PSScriptRoot\load_test.js" -e "VUS=$vus" -e "DURATION=$duration" @args
