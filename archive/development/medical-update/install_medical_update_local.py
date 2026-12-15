"""Apply the validated local draft with an integrity guard and an exact rollback snapshot."""
from pathlib import Path
import json,hashlib,datetime,subprocess,os,shutil
W=Path(__file__).resolve().parents[1];O=W/'outputs/new-horizons-2.5';R=W/'outputs/empire-earth-gold-customizations';G=Path('C:/Games/GOG/Empire Earth Gold');S=W/'work/ageofai-update-7e6164b'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert subprocess.check_output(['powershell','-NoProfile','-Command',"@(Get-Process 'Empire Earth','EE-AOC' -ErrorAction SilentlyContinue).Count"],text=True).strip()=='0','Game must be closed'
for name in ['medical-behavior.json','medical-reload-radius.json','medical-overlap.json','robot-native-aoc.json','nuclear-native.json','nuclear-baseline.json','nuclear-cp-validation.json','staging-audit.json']:
 assert (O/name).is_file(),f'Missing native evidence: {name}'
for row in json.loads((O/'nuclear-native.json').read_text()):
 assert row['targets'][1]['after'] is None or row['targets'][1]['after']['hp']<row['targets'][1]['before']['hp']
 assert row['targets'][2]['after']['hp']==row['targets'][2]['before']['hp']
for row in json.loads((O/'nuclear-baseline.json').read_text()):assert row['targets'][1]['after']['hp']==row['targets'][1]['before']['hp']
previous=json.loads((R/'reports/installation-manifest.json').read_text())
for row in previous['files']:
 p=G/row['path'];assert p.is_file() and sha(p)==row['sha256'],f'Installation changed outside this task: {p}'
writes=[]
for key,folder in [('ee','Empire Earth'),('aoc','Empire Earth - The Art of Conquest')]:
 stage=O/f'prepared-{key}'
 for src in stage.rglob('*'):
  if src.is_file() and src.name!='plan.json':writes.append((src,G/folder/src.relative_to(stage)))
 for name in ['ageofai.dll','ageofai_config.exe','ageofai_check.exe']:writes.append((S/'dll'/name,G/folder/name))
for name in ['ageofai.dll','ageofai_config.exe','ageofai_check.exe']:writes.append((S/'dll'/name,G/name))
stamp=datetime.datetime.now().strftime('%Y%m%d-%H%M%S');backup=G/f'backup-new-horizons-medical-{stamp}';backup.mkdir();entries=[]
for src,dest in writes:
 assert dest.resolve().is_relative_to(G.resolve())
 rel=dest.relative_to(G);old=backup/'files'/rel;existed=dest.exists()
 if existed:old.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(dest,old)
 entries.append(dict(path=rel.as_posix(),existed=existed,before_sha256=sha(dest) if existed else None,after_sha256=sha(src)))
manifest=dict(date='2026-12-14',status='local-development-not-published',game_root=str(G),backup=str(backup),files=entries)
(backup/'manifest.json').write_text(json.dumps(manifest,indent=2))
shutil.copy2(R/'reports/installation-manifest.json',backup/'installation-manifest-before.json')
restore='''$ErrorActionPreference='Stop'
$data=Get-Content -LiteralPath (Join-Path $PSScriptRoot 'manifest.json') -Raw | ConvertFrom-Json
if (@(Get-Process 'Empire Earth','EE-AOC' -ErrorAction SilentlyContinue).Count) { throw 'Close the game first.' }
$root=[IO.Path]::GetFullPath($data.game_root).TrimEnd('\\')+'\\'
function Hash([string]$p) { $h=[Security.Cryptography.SHA256]::Create();try { return ([BitConverter]::ToString($h.ComputeHash([IO.File]::ReadAllBytes($p)))).Replace('-','').ToLowerInvariant() } finally {$h.Dispose()} }
foreach($item in $data.files) {
 $target=[IO.Path]::GetFullPath((Join-Path $root $item.path))
 if (!$target.StartsWith($root,[StringComparison]::OrdinalIgnoreCase)) {throw 'Path outside game root.'}
 if (Test-Path -LiteralPath $target) {
  $hash=Hash $target
  if($hash -ne $item.after_sha256 -and $hash -ne $item.before_sha256) {throw "File changed after update: $target"}
 } elseif($item.existed) {throw "Missing installed file: $target"}
 if($item.existed) { $source=Join-Path (Join-Path $PSScriptRoot 'files') $item.path;if((Hash $source) -ne $item.before_sha256) {throw "Backup checksum mismatch: $source"} }
}
foreach($item in $data.files) {
 $target=Join-Path $root $item.path
 if($item.existed) { [IO.File]::Copy((Join-Path (Join-Path $PSScriptRoot 'files') $item.path),$target,$true) }
 elseif(Test-Path -LiteralPath $target) {Remove-Item -LiteralPath $target}
}
Write-Output 'Previous game files restored. The development reports remain as historical evidence.'
'''
(backup/'Restore-Previous.ps1').write_text(restore,encoding='utf-8-sig')
written=[]
try:
 for src,dest in writes:
  dest.parent.mkdir(parents=True,exist_ok=True);temp=dest.with_name(dest.name+'.nh-update-temp');temp.write_bytes(src.read_bytes());os.replace(temp,dest);written.append(dest)
 for entry in entries:assert sha(G/entry['path'])==entry['after_sha256']
except BaseException:
 for entry in entries:
  dest=G/entry['path']
  if entry['existed']:shutil.copy2(backup/'files'/entry['path'],dest)
  elif dest in written:dest.unlink(missing_ok=True)
 raise
report=O/'installation.json';report.write_text(json.dumps(manifest,indent=2));print(json.dumps(dict(installed=True,files=len(entries),backup=str(backup),dll_sha256=sha(G/'ageofai.dll')),indent=2))
