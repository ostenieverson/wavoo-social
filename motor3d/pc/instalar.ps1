# instalar.ps1 : liga o render automatico. Rode uma vez so. Nao precisa de administrador.
# Para desligar: Unregister-ScheduledTask -TaskName "Reels 3D Wavoo"
$ErrorActionPreference="Stop"; $R=$PSScriptRoot
if(!(Test-Path "$R\.venv\Scripts\python.exe")){ throw "Falta a pasta .venv em $R" }
# abre o vigia sem janela
Set-Content "$R\vigia.vbs" "WScript.Quit CreateObject(""WScript.Shell"").Run(""powershell.exe -NoProfile -ExecutionPolicy Bypass -File """"$R\vigia.ps1"""""",0,True)" -Encoding ASCII
$a=New-ScheduledTaskAction -Execute "wscript.exe" -Argument "`"$R\vigia.vbs`"" -WorkingDirectory $R
$g=New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes 5)
$s=New-ScheduledTaskSettingsSet -Priority 5 -MultipleInstances IgnoreNew -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Hours 6)
Register-ScheduledTask -TaskName "Reels 3D Wavoo" -Action $a -Trigger $g -Settings $s -Description "Renderiza os reels 3D da pasta $R\fila" -Force | Out-Null
Start-ScheduledTask -TaskName "Reels 3D Wavoo"
Write-Host "Pronto. O render automatico esta ligado e ja comecou. Pode fechar esta janela." -ForegroundColor Green
