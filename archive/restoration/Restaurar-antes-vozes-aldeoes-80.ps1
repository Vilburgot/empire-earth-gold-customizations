param([string]$root='C:\Games\GOG\Empire Earth Gold', [string]$backup='C:\Games\GOG\Empire Earth Gold\backup-citizen-voices-80-20261213-222641')
$ErrorActionPreference='Stop'
if(Get-Process 'Empire Earth','EE-AOC' -ErrorAction SilentlyContinue){throw 'Feche os jogos antes de restaurar.'}
Copy-Item -LiteralPath (Join-Path $backup 'Empire Earth/Empire Earth.exe') -Destination (Join-Path $root 'Empire Earth/Empire Earth.exe') -Force
Copy-Item -LiteralPath (Join-Path $backup 'Empire Earth/Data/db/dbsounds.dat') -Destination (Join-Path $root 'Empire Earth/Data/db/dbsounds.dat') -Force
Copy-Item -LiteralPath (Join-Path $backup 'Empire Earth/Data/db/dbobjects.dat') -Destination (Join-Path $root 'Empire Earth/Data/db/dbobjects.dat') -Force
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/db/dbeffects.dat')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/db/dbeffects.dat')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc0-1.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc0-1.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc0-2.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc0-2.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc0-3.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc0-3.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc0-4.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc0-4.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc0-5.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc0-5.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc0-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc0-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc0-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc0-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc0-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc0-8.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc0-1.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc0-1.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc0-2.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc0-2.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc0-3.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc0-3.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc0-4.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc0-4.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc0-5.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc0-5.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc0-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc0-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc0-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc0-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc0-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc0-8.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc1-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc1-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc1-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc1-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc1-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc1-8.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc1-9.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc1-9.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc1-10.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc1-10.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc1-11.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc1-11.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc1-12.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc1-12.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc1-13.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc1-13.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc1-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc1-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc1-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc1-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc1-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc1-8.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc1-9.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc1-9.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc1-10.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc1-10.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc1-11.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc1-11.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc1-12.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc1-12.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc1-13.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc1-13.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc2-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc2-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc2-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc2-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc2-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc2-8.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc2-9.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc2-9.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc2-10.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc2-10.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc2-11.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc2-11.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc2-12.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc2-12.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc2-13.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc2-13.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc2-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc2-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc2-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc2-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc2-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc2-8.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc2-9.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc2-9.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc2-10.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc2-10.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc2-11.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc2-11.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc2-12.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc2-12.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc2-13.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc2-13.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc3-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc3-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc3-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc3-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc3-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc3-8.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc3-9.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc3-9.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc3-10.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc3-10.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc3-11.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc3-11.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc3-12.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc3-12.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc3-13.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc3-13.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc3-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc3-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc3-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc3-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc3-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc3-8.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc3-9.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc3-9.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc3-10.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc3-10.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc3-11.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc3-11.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc3-12.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc3-12.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc3-13.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc3-13.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc4-1.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc4-1.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc4-2.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc4-2.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc4-3.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc4-3.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc4-4.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc4-4.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc4-5.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc4-5.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc4-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc4-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc4-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc4-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc4-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/dc4-8.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc4-1.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc4-1.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc4-2.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc4-2.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc4-3.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc4-3.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc4-4.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc4-4.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc4-5.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc4-5.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc4-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc4-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc4-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc4-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc4-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth/Data/Sounds/eevox/nc4-8.wav')}
Copy-Item -LiteralPath (Join-Path $backup 'Empire Earth - The Art of Conquest/EE-AOC.exe') -Destination (Join-Path $root 'Empire Earth - The Art of Conquest/EE-AOC.exe') -Force
Copy-Item -LiteralPath (Join-Path $backup 'Empire Earth - The Art of Conquest/Data/db/dbsounds.dat') -Destination (Join-Path $root 'Empire Earth - The Art of Conquest/Data/db/dbsounds.dat') -Force
Copy-Item -LiteralPath (Join-Path $backup 'Empire Earth - The Art of Conquest/Data/db/dbobjects.dat') -Destination (Join-Path $root 'Empire Earth - The Art of Conquest/Data/db/dbobjects.dat') -Force
Copy-Item -LiteralPath (Join-Path $backup 'Empire Earth - The Art of Conquest/Data/db/dbeffects.dat') -Destination (Join-Path $root 'Empire Earth - The Art of Conquest/Data/db/dbeffects.dat') -Force
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc0-1.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc0-1.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc0-2.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc0-2.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc0-3.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc0-3.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc0-4.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc0-4.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc0-5.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc0-5.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc0-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc0-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc0-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc0-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc0-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc0-8.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc0-1.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc0-1.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc0-2.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc0-2.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc0-3.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc0-3.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc0-4.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc0-4.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc0-5.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc0-5.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc0-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc0-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc0-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc0-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc0-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc0-8.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc1-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc1-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc1-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc1-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc1-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc1-8.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc1-9.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc1-9.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc1-10.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc1-10.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc1-11.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc1-11.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc1-12.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc1-12.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc1-13.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc1-13.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc1-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc1-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc1-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc1-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc1-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc1-8.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc1-9.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc1-9.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc1-10.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc1-10.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc1-11.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc1-11.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc1-12.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc1-12.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc1-13.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc1-13.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc2-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc2-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc2-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc2-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc2-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc2-8.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc2-9.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc2-9.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc2-10.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc2-10.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc2-11.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc2-11.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc2-12.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc2-12.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc2-13.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc2-13.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc2-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc2-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc2-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc2-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc2-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc2-8.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc2-9.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc2-9.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc2-10.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc2-10.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc2-11.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc2-11.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc2-12.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc2-12.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc2-13.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc2-13.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc3-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc3-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc3-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc3-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc3-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc3-8.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc3-9.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc3-9.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc3-10.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc3-10.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc3-11.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc3-11.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc3-12.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc3-12.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc3-13.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc3-13.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc3-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc3-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc3-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc3-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc3-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc3-8.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc3-9.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc3-9.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc3-10.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc3-10.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc3-11.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc3-11.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc3-12.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc3-12.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc3-13.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc3-13.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc4-1.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc4-1.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc4-2.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc4-2.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc4-3.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc4-3.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc4-4.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc4-4.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc4-5.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc4-5.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc4-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc4-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc4-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc4-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc4-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/dc4-8.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc4-1.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc4-1.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc4-2.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc4-2.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc4-3.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc4-3.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc4-4.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc4-4.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc4-5.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc4-5.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc4-6.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc4-6.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc4-7.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc4-7.wav')}
if(Test-Path -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc4-8.wav')){Remove-Item -LiteralPath (Join-Path $root 'Empire Earth - The Art of Conquest/Data/Sounds/eevox/nc4-8.wav')}
