$ErrorActionPreference='Stop'
if(Get-Process 'Empire Earth','EE-AOC' -ErrorAction SilentlyContinue){throw 'Feche o jogo antes de restaurar.'}
$root='${GAME_ROOT}'
$backup='${GAME_ROOT}\backup-mining-animation-recovery-20261213-172130'
Copy-Item -LiteralPath (Join-Path $backup 'ageofai.dll') -Destination (Join-Path $root 'ageofai.dll') -Force
Copy-Item -LiteralPath (Join-Path $backup 'Empire Earth\ageofai.dll') -Destination (Join-Path $root 'Empire Earth\ageofai.dll') -Force
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth\Data\db\dbgraphics.dat')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth\Data\db\dbgraphics.dat')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth\Data\db\dbcivpowers.dat')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth\Data\db\dbcivpowers.dat')}
Copy-Item -LiteralPath (Join-Path $backup 'Empire Earth - The Art of Conquest\ageofai.dll') -Destination (Join-Path $root 'Empire Earth - The Art of Conquest\ageofai.dll') -Force
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest\Data\db\dbgraphics.dat')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest\Data\db\dbgraphics.dat')}
Copy-Item -LiteralPath (Join-Path $backup 'Empire Earth - The Art of Conquest\Data\db\dbcivpowers.dat') -Destination (Join-Path $root 'Empire Earth - The Art of Conquest\Data\db\dbcivpowers.dat') -Force
Copy-Item -LiteralPath (Join-Path $backup 'Empire Earth - The Art of Conquest/Data/db/dbobjects.dat') -Destination (Join-Path $root 'Empire Earth - The Art of Conquest/Data/db/dbobjects.dat') -Force
