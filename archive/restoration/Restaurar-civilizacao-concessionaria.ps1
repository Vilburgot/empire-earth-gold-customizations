$ErrorActionPreference='Stop'
if(Get-Process | Where-Object ProcessName -In @('Empire Earth','EE-AOC')){throw 'Feche os jogos antes de restaurar.'}
$root='${GAME_ROOT}'
$manifest=Get-Content -LiteralPath (Join-Path $PSScriptRoot 'Registro-concessionaria.json') -Raw | ConvertFrom-Json
foreach($entry in $manifest){
 $target=[IO.Path]::GetFullPath($entry.path)
 if(-not $target.StartsWith($root+'\',[StringComparison]::OrdinalIgnoreCase)){throw 'Destino fora da instalacao'}
 if($entry.existed){Copy-Item -LiteralPath $entry.backup -Destination $target -Force}
 elseif(Test-Path -LiteralPath $target){
  $saved=$entry.backup+'.desativado'
  New-Item -ItemType Directory -Path (Split-Path -Parent $saved) -Force | Out-Null
  Move-Item -LiteralPath $target -Destination $saved -Force
 }
}
Write-Output 'Pontos e dados anteriores restaurados. Os ajustes de 250 aldeoes e desempenho permanecem.'
