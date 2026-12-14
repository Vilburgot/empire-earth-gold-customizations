param([string]$GameRoot='C:\Games\GOG\Empire Earth Gold')
$ErrorActionPreference='Stop'
if(Get-Process 'Empire Earth','EE-AOC' -ErrorAction SilentlyContinue){throw 'Close both games.'}
$backup=Join-Path $GameRoot 'backup-initiative-20261214-000835'
$entries=Get-Content -Raw -LiteralPath (Join-Path $backup 'state.json') | ConvertFrom-Json
foreach($entry in $entries){Copy-Item -LiteralPath (Join-Path $backup $entry.path) -Destination (Join-Path $GameRoot $entry.path) -Force}
