$ErrorActionPreference='Stop'
if(Get-Process EE-AOC,'Empire Earth' -ErrorAction SilentlyContinue){throw 'Feche os jogos antes de restaurar.'}
$root='${GAME_ROOT}'
$state=Get-Content -LiteralPath '${GAME_ROOT}\backup-update-0.3-dev-20261213-132651\update-state.json' -Raw | ConvertFrom-Json
foreach($file in $state.files){
 $target=[IO.Path]::GetFullPath($file.path)
 if(-not $target.StartsWith($root+'\',[StringComparison]::OrdinalIgnoreCase)){throw 'Destino fora da instalacao'}
 Copy-Item -LiteralPath $file.backup -Destination $target -Force
}
foreach($file in $state.created_files){
 $target=[IO.Path]::GetFullPath($file)
 if(-not $target.StartsWith($root+'\',[StringComparison]::OrdinalIgnoreCase)){throw 'Destino fora da instalacao'}
 if(Test-Path -LiteralPath $target){
  $relative=$target.Substring($root.Length+1)
  $disabled=Join-Path $state.backup ('arquivos-da-atualizacao\'+$relative)
  New-Item -ItemType Directory -Path (Split-Path -Parent $disabled) -Force | Out-Null
  Move-Item -LiteralPath $target -Destination $disabled -Force
 }
}
Write-Output 'Estado anterior a atualizacao 0.3-dev restaurado: Age of AI 0.2, personalizacoes anteriores e Staff Car na velocidade anterior.'
