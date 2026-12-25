# vigia.ps1 : renderiza os pacotes novos da pasta fila\ (um .zip por historia). Chamado pelo Agendador de Tarefas.
# So usa o que esta dentro desta pasta. Nao baixa nada da internet.
$ErrorActionPreference="Stop"; $env:PYTHONUTF8="1"; $ProgressPreference="SilentlyContinue"
$R=$PSScriptRoot; Set-Location $R; $env:PATH="$R\bin;$env:PATH"; $py="$R\.venv\Scripts\python.exe"
New-Item -ItemType Directory -Force "$R\fila","$R\historias","$R\saida" | Out-Null
Set-Content "$R\saida\vigia.txt" ("ultima ronda: " + (Get-Date -Format "yyyy-MM-dd HH:mm:ss"))
foreach($z in Get-ChildItem "$R\fila\*.zip" | Sort-Object Name){
  $n=$z.BaseName; $d="$R\historias\$n"; $v="$R\saida\$n.versao"
  try{
    $h=(Get-FileHash $z.FullName).Hash
    $t=@(if(Test-Path $v){ Get-Content $v }); $tent=if($t.Count -ge 2 -and $t[0] -eq $h){ [int]$t[1] }else{ 0 }
    if($tent -ge 4){ continue }                       # ja terminou (9) ou falhou 4 vezes
    Set-Content $v @($h,$tent); Expand-Archive $z.FullName $d -Force
    & $py "$R\renderiza_historia.py" $d $n
    if($LASTEXITCODE -eq 0){ Set-Content $v @($h,9) }else{ Set-Content $v @($h,($tent+1)) }
  }catch{ Add-Content "$R\saida\$n.txt" ("ERRO no vigia: " + $_) }
}
