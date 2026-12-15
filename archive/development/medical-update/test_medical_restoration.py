from pathlib import Path
import json,shutil,subprocess,hashlib,time
W=Path(__file__).resolve().parents[1];O=W/'outputs/new-horizons-2.5';installation=json.loads((O/'installation.json').read_text());G=Path(installation['game_root']);B=Path(installation['backup'])
T=W/'work/new-horizons-2.5'/('restore-test-'+str(time.time_ns()));target=T/'game';backup=T/'backup';backup.mkdir(parents=True)
assert target.resolve().is_relative_to((W/'work/new-horizons-2.5').resolve())
for row in installation['files']:
 p=target/row['path'];p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(G/row['path'],p)
 if row['existed']:
  q=backup/'files'/row['path'];q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(B/'files'/row['path'],q)
data=dict(installation,game_root=str(target),backup=str(backup));(backup/'manifest.json').write_text(json.dumps(data));shutil.copy2(B/'Restore-Previous.ps1',backup/'Restore-Previous.ps1')
def run():return subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',str(backup/'Restore-Previous.ps1')],capture_output=True,text=True)
first=target/installation['files'][0]['path'];original=first.read_bytes();first.write_bytes(original+b'edited-after-update')
bad=run();assert bad.returncode!=0 and 'File changed after update' in bad.stderr,(bad.returncode,bad.stderr)
first.write_bytes(original)
for trial in range(2):
 result=run();assert result.returncode==0,result.stderr
 for row in installation['files']:
  p=target/row['path']
  if row['existed']:assert hashlib.sha256(p.read_bytes()).hexdigest()==row['before_sha256']
  else:assert not p.exists()
report=dict(passed=True,files=len(installation['files']),changed_files_protected=True,exact_original_files_restored=True,new_files_removed=True,repeated_restore_idempotent=True,installed_game_modified_by_test=False,fixture=str(T))
(O/'restoration-test.json').write_text(json.dumps(report,indent=2));print(json.dumps(report))
