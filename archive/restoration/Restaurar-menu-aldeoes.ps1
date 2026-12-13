$ErrorActionPreference='Stop'
if(Get-Process | Where-Object ProcessName -In @('Empire Earth','EE-AOC')){throw 'Feche os jogos antes de restaurar.'}
$root='${GAME_ROOT}'
foreach($folder in @('backup-menu-100-aldeoes-20261212-113348','backup-start-units-100-20261212-113538')){
 $path=Join-Path $root "$folder\manifest.json"
 $entries=Get-Content -LiteralPath $path -Raw | ConvertFrom-Json
 foreach($entry in $entries){Copy-Item -LiteralPath $entry.backup -Destination $entry.path -Force}
}
Write-Output 'Lista original e scripts anteriores restaurados. As otimizacoes de desempenho foram preservadas.'
