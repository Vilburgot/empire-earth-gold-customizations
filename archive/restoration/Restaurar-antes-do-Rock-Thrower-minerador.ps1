$ErrorActionPreference='Stop'
if(Get-Process EE-AOC,'Empire Earth' -ErrorAction SilentlyContinue){throw 'Feche os jogos antes de restaurar.'}
$root='${GAME_ROOT}'
$state=Get-Content -LiteralPath '${GAME_ROOT}\backup-rock-thrower-miner-20261213-155510\rock-thrower-backup-state.json' -Raw | ConvertFrom-Json
foreach($file in $state.files){
 $target=[IO.Path]::GetFullPath($file.path)
 if(-not $target.StartsWith($root+'\',[StringComparison]::OrdinalIgnoreCase)){throw 'Destino fora da instalacao'}
 Copy-Item -LiteralPath $file.backup -Destination $target -Force
 $hash=(Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant()
 if($hash -ne $file.sha256_before){throw "Hash divergente apos restaurar: $target"}
}
foreach($created in $state.created_files){
 $target=[IO.Path]::GetFullPath($created)
 if(-not $target.StartsWith($root+'\',[StringComparison]::OrdinalIgnoreCase)){throw 'Destino fora da instalacao'}
 if(Test-Path -LiteralPath $target){
  $relative=$target.Substring($root.Length+1)
  $disabled=Join-Path $state.backup_folder ('arquivos-removidos\'+$relative)
  New-Item -ItemType Directory -Path (Split-Path -Parent $disabled) -Force | Out-Null
  Move-Item -LiteralPath $target -Destination $disabled -Force
 }
}
Write-Output 'Estado anterior ao Rock Thrower minerador restaurado com sucesso.'
