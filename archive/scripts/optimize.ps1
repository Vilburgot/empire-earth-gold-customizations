$ErrorActionPreference = 'Stop'
$root = 'C:\Games\GOG\Empire Earth Gold'
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$backup = Join-Path $root "ageofai-backup-$stamp"
New-Item -ItemType Directory -Path $backup | Out-Null
$targets = @('Empire Earth', 'Empire Earth - The Art of Conquest')
$processes = Get-Process | Where-Object { $_.ProcessName -in @('Empire Earth','EE-AOC','ageofai_config') }
if ($processes) { throw 'Feche o jogo e o configurador antes de continuar.' }
$source = Join-Path $root 'ageofai\ageofai.ini'
Copy-Item -LiteralPath $source -Destination (Join-Path $backup 'ageofai.ini.original')
$changes = [ordered]@{
 'general.skip_intro'='1'
 'display.vsync'='0'
 'display.shadows'='game'
 'display.antialias'='0'
 'display.antialias_depth'='0'
 'display.ambient_occlusion'='0'
 'display.anisotropy'='off'
 'display.water_look'='0'
 'display.water_reflections'='0'
 'display.water_caustics'='0%'
 'display.water_caustics_objects'='0%'
 'display.water_refraction'='0%'
 'display.unit_soft_edges'='0'
 'display.unit_transparency'='0'
 'display.unit_silhouettes'='0'
 'display.remains_physics'='0'
 'display.remains_lie_seconds'='5'
 'display.remains_sink_seconds'='15'
 'display.ground_blend'='0'
 'display.ground_margin'='25%'
 'display.object_margin'='5%'
}
$section = ''
$seen = @{}
$lines = [IO.File]::ReadAllLines($source)
for ($i=0; $i -lt $lines.Length; $i++) {
 if ($lines[$i] -match '^\[([^\]]+)\]') { $section=$Matches[1] }
 elseif ($lines[$i] -match '^([a-zA-Z_]+)=(.*)$') {
  $key="$section.$($Matches[1])"
  if ($changes.Contains($key)) { $lines[$i]="$($Matches[1])=$($changes[$key])"; $seen[$key]=$true }
 }
}
foreach ($key in $changes.Keys) { if (-not $seen[$key]) { throw "Chave ausente: $key" } }
# Replace the directory entry so the extracted archive's hardlink is not edited.
$temp = Join-Path $root 'ageofai\ageofai.performance.tmp'
[IO.File]::WriteAllLines($temp,$lines,[Text.UTF8Encoding]::new($false))
Move-Item -LiteralPath $temp -Destination $source -Force
$installed = @()
foreach ($target in $targets) {
 $dest = Join-Path $root $target
 foreach ($name in @('ageofai.dll','ageofai_config.exe','ageofai')) {
  if (Test-Path -LiteralPath (Join-Path $dest $name)) { throw "Destino ja existe: $dest\$name" }
 }
 foreach ($name in @('ageofai.dll','ageofai_config.exe','ageofai')) {
  Copy-Item -LiteralPath (Join-Path $root $name) -Destination $dest -Recurse
  $installed += "$target\$name"
 }
}
$regPath='HKCU:\Software\Microsoft\DirectX\UserGpuPreferences'
New-Item -Path $regPath -Force | Out-Null
$gpuBefore=@()
foreach ($rel in @('Empire Earth\Empire Earth.exe','Empire Earth - The Art of Conquest\EE-AOC.exe')) {
 $exe=Join-Path $root $rel
 $item=Get-ItemProperty -LiteralPath $regPath
 $prop=$item.PSObject.Properties[$exe]
 $gpuBefore += [pscustomobject]@{Path=$exe;Existed=($null -ne $prop);Value=$(if($prop){$prop.Value}else{$null})}
 $value=if($prop){[string]$prop.Value}else{''}
 $value=$value -replace 'GpuPreference=[^;]*;?',''
 New-ItemProperty -LiteralPath $regPath -Name $exe -Value ("GpuPreference=2;"+$value) -PropertyType String -Force | Out-Null
}
$manifest=[ordered]@{Root=$root;Backup=$backup;Installed=$installed;GpuBefore=$gpuBefore;Changes=$changes;Created=(Get-Date).ToString('o')}
$manifest | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $backup 'manifest.json') -Encoding utf8
$manifest | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath 'work\optimization-manifest.json' -Encoding utf8
Write-Output "Backup: $backup"
Write-Output "Configuracoes alteradas: $($changes.Count)"
foreach($target in $targets) {
 $path=Join-Path $root "$target\ageofai\ageofai.ini"
 if((Get-FileHash -LiteralPath $path).Hash -ne (Get-FileHash -LiteralPath $source).Hash){throw 'Configuracoes divergentes'}
 Write-Output "Instalacao verificada: $target"
}
