$ErrorActionPreference='Stop'
if(Get-Process EE-AOC,'Empire Earth' -ErrorAction SilentlyContinue){throw 'Feche o Art of Conquest antes de restaurar as vozes.'}
$root='${GAME_ROOT}'
$items=@()
foreach($record in @('Registro-instalacao-vozes.json','Registro-instalacao-vozes-base.json')){
 $recordPath=Join-Path $PSScriptRoot $record
 if(Test-Path -LiteralPath $recordPath){$items+=Get-Content -LiteralPath $recordPath -Raw | ConvertFrom-Json}
}
foreach($entry in $items){
 $target=[IO.Path]::GetFullPath($entry.path)
 if(-not $target.StartsWith($root+'\',[StringComparison]::OrdinalIgnoreCase)){throw 'Arquivo fora da instalacao esperada'}
 if($entry.existed){Copy-Item -LiteralPath $entry.backup -Destination $target -Force}
 elseif(Test-Path -LiteralPath $target){
  $disabled=$entry.backup+'.desativado'
  New-Item -ItemType Directory -Path (Split-Path -Parent $disabled) -Force | Out-Null
  Move-Item -LiteralPath $target -Destination $disabled -Force
 }
}
Write-Output 'Pacote de falas adicionais retirado. Configuracao anterior restaurada.'
