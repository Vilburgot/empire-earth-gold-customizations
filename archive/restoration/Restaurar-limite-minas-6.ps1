$ErrorActionPreference='Stop'
if(Get-Process EE-AOC,'Empire Earth' -ErrorAction SilentlyContinue){throw 'Feche os jogos antes de restaurar.'}
$root='${GAME_ROOT}'
$state=Get-Content -LiteralPath '${GAME_ROOT}\backup-limite-minas-12-20261213-153414\mine-limit-backup-state.json' -Raw | ConvertFrom-Json
foreach($file in $state.files){
 $target=[IO.Path]::GetFullPath($file.path)
 if(-not $target.StartsWith($root+'\',[StringComparison]::OrdinalIgnoreCase)){throw 'Destino fora da instalacao'}
 Copy-Item -LiteralPath $file.backup -Destination $target -Force
 $hash=(Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant()
 if($hash -ne $file.sha256_before){throw "Hash divergente apos restaurar: $target"}
}
Write-Output 'Limite anterior de 6 aldeoes por mina (e Advanced Mining = 7 no AoC) restaurado com sucesso.'
