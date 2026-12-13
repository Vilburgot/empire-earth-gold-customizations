$ErrorActionPreference = 'Stop'
$root = '${GAME_ROOT}'
if (Get-Process | Where-Object { $_.ProcessName -in @('Empire Earth','EE-AOC','ageofai_config') }) {
 throw 'Feche Empire Earth, a expansao e o configurador antes de restaurar.'
}
$backup = '${GAME_ROOT}\ageofai-backup-20261211-231224'
$manifest = Get-Content -LiteralPath (Join-Path $backup 'manifest.json') -Raw | ConvertFrom-Json
$original = Join-Path $backup 'ageofai.ini.original'
# Keep the corrected installation; undo only the performance configuration.
foreach ($relative in @('ageofai\ageofai.ini','Empire Earth\ageofai\ageofai.ini','Empire Earth - The Art of Conquest\ageofai\ageofai.ini')) {
 $destination = Join-Path $root $relative
 Copy-Item -LiteralPath $original -Destination $destination -Force
}
$regPath='HKCU:\Software\Microsoft\DirectX\UserGpuPreferences'
foreach ($entry in $manifest.GpuBefore) {
 if ($entry.Existed) {
  New-ItemProperty -LiteralPath $regPath -Name $entry.Path -Value $entry.Value -PropertyType String -Force | Out-Null
 } else {
  Remove-ItemProperty -LiteralPath $regPath -Name $entry.Path -ErrorAction SilentlyContinue
 }
}
Write-Output 'Configuracao original restaurada nas tres pastas; preferencias de GPU restauradas. O mod continua instalado nos dois jogos.'
