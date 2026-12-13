$ErrorActionPreference='Stop'
if(Get-Process | Where-Object ProcessName -In @('Empire Earth','EE-AOC')){throw 'Feche os jogos antes de restaurar.'}
$manifest=Get-Content -LiteralPath (Join-Path $PSScriptRoot 'Registro-250-aldeoes.json') -Raw | ConvertFrom-Json
foreach($entry in $manifest){Copy-Item -LiteralPath $entry.backup -Destination $entry.path -Force}
Write-Output 'Limite e scripts anteriores de 100 aldeoes restaurados.'
