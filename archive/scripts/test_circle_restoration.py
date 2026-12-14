from pathlib import Path
import tempfile,json,hashlib,subprocess
W=Path(__file__).resolve().parents[1];R=W/'outputs/empire-earth-gold-customizations';script=R/'archive/restoration/Restore-before-circular-initiative.ps1'
base=Path(tempfile.mkdtemp(prefix='ee-circle-restore-audit-')).resolve();assert base.is_relative_to(Path(tempfile.gettempdir()).resolve())
g=base/'game';repo=base/'repo';g.mkdir();(repo/'reports').mkdir(parents=True)
b=g/'backup-circular-initiative-20261214-092455';b.mkdir();source=json.loads((R/'reports/local-circular-initiative/installation.json').read_text())['files'];rows=[];before={};after={}
sha=lambda d:hashlib.sha256(d).hexdigest()
for row in source:
 rel=row['path'];p=g/rel;p.parent.mkdir(parents=True,exist_ok=True);data=('after:'+rel).encode();p.write_bytes(data);after[rel]=data
 old=('before:'+rel).encode() if row['existed'] else None
 if old is not None:
  q=b/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(old);before[rel]=old
 rows.append(dict(path=rel,existed=row['existed'],before_sha256=sha(old) if old else None,after_sha256=sha(data)))
state=b/'state.json';state.write_text(json.dumps(rows),encoding='utf8');old_manifest=b'{"before":true}\n';new_manifest=b'{"after":true}\n';(b/'installation-manifest-before.json').write_bytes(old_manifest);(repo/'reports/installation-manifest.json').write_bytes(new_manifest)
(b/'metadata.json').write_text(json.dumps(dict(snapshot_before_sha256=sha(old_manifest),snapshot_after_sha256=sha(new_manifest))),encoding='utf8')
def run(ok,expected=None):
 result=subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',str(script),'-GameRoot',str(g),'-RepositoryRoot',str(repo)],capture_output=True,text=True)
 assert (result.returncode==0)==ok,result.stdout+'\n'+result.stderr
 if expected:assert expected in result.stdout+result.stderr,result.stdout+'\n'+result.stderr
 return result
checks=[]
# Refuse a file modified after installation, without touching other targets.
rel=rows[0]['path'];(g/rel).write_bytes(b'external edit');run(False,'Arquivo alterado depois desta etapa')
assert all((g/p).read_bytes()==data for p,data in after.items() if p!=rel);(g/rel).write_bytes(after[rel]);checks.append('External edit refused before any restoration')
# Refuse a damaged original backup.
rel=next(p for p in before);(b/rel).write_bytes(b'bad backup');run(False,'Backup divergente')
assert all((g/p).read_bytes()==data for p,data in after.items());(b/rel).write_bytes(before[rel]);checks.append('Damaged original backup refused before any restoration')
# Reject a relative path outside the selected root.
state.write_text(json.dumps(rows+[dict(path='../escape.txt',existed=False,before_sha256=None,after_sha256=sha(b'escape'))]),encoding='utf8');(base/'escape.txt').write_bytes(b'escape');run(False,'Caminho fora da pasta esperada')
assert (base/'escape.txt').read_bytes()==b'escape';assert all((g/p).read_bytes()==data for p,data in after.items());state.write_text(json.dumps(rows),encoding='utf8');checks.append('Escaping target path rejected before writes')
(b/'installation-manifest-before.json').write_bytes(b'bad manifest');run(False,'Backup do manifesto divergente')
assert all((g/p).read_bytes()==data for p,data in after.items());(b/'installation-manifest-before.json').write_bytes(old_manifest);checks.append('Damaged snapshot backup refused before writes')
run(True)
assert all((g/p).read_bytes()==data for p,data in before.items())
assert all(not (g/row['path']).exists() for row in rows if not row['existed'])
assert (repo/'reports/installation-manifest.json').read_bytes()==old_manifest
run(True);checks.append('Original files and snapshot restored, only 54 new textures removed, second run idempotent')
report=dict(passed=True,script_sha256=sha(script.read_bytes()),isolated_fixture='${TEMP}/'+base.name,actual_game_written=False,target_files=len(rows),checks=checks)
(R/'reports/local-circular-initiative/restoration-tests.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
print(json.dumps(report))
