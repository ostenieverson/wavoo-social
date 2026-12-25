# reiniciar.ps1 : para o render em andamento e recomeca de onde parou, com os scripts novos. Nao apaga nada.
$ErrorActionPreference="Stop"; $R=$PSScriptRoot
Stop-ScheduledTask -TaskName "Reels 3D Wavoo"
# encerra so os processos de render desta pasta
Get-CimInstance Win32_Process | Where-Object { $_.ProcessId -ne $PID -and $_.CommandLine -and (($_.Name -like "python*.exe" -and $_.CommandLine -match "renderiza_historia\.py|cena3\.py|compoe\.py|monta\.py") -or ($_.Name -eq "powershell.exe" -and $_.CommandLine -like "*$R\vigia.ps1*")) } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
Start-Sleep 3
Start-ScheduledTask -TaskName "Reels 3D Wavoo"
Write-Host "Pronto. O render voltou de onde parou. Pode fechar esta janela." -ForegroundColor Green
