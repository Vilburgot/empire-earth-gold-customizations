$ErrorActionPreference='Stop'
if(Get-Process | Where-Object ProcessName -In @('Empire Earth','EE-AOC')){throw 'Feche os jogos antes de restaurar.'}
$root='${GAME_ROOT}'
$entries=Get-Content -LiteralPath (Join-Path $PSScriptRoot 'Registro-Elite-Units-Department.json') -Raw | ConvertFrom-Json
foreach($entry in $entries){
 $target=[IO.Path]::GetFullPath($entry.path)
 if(-not $target.StartsWith($root+'\',[StringComparison]::OrdinalIgnoreCase)){throw 'Destino fora da instalacao'}
 if($entry.existed){Copy-Item -LiteralPath $entry.backup -Destination $target -Force}
 elseif(Test-Path -LiteralPath $target){
  $saved=$entry.backup+'.desativado'
  New-Item -ItemType Directory -Path (Split-Path -Parent $saved) -Force | Out-Null
  Move-Item -LiteralPath $target -Destination $saved -Force
 }
}
Write-Output 'Elite Units Department retirado; configuracao anterior restaurada, incluindo Cargo Truck com capacidade 12, os 250 aldeoes e os 1000 pontos.'
