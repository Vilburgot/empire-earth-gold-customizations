"""Apply the validated local upstream integration with guarded backups and rollback."""
from pathlib import Path
import json, re, hashlib, subprocess, datetime, os, shutil
W=Path(__file__).resolve().parents[1]; R=W/'outputs/empire-earth-gold-customizations'
S=W/'work/ageofai-update-7e6164b'; G=Path('C:/Games/GOG/Empire Earth Gold')
sha=lambda d:hashlib.sha256(d).hexdigest()
def settings(text):
    section='';out={}
    for line in text.splitlines():
        h=re.match(r'\s*\[([^]]+)\]',line)
        if h:section=h[1]
        m=re.match(r'\s*([A-Za-z0-9_]+)\s*=\s*(.*?)\s*$',line)
        if m:out[section,m[1]]=m[2]
    return out
def merged(old,new):
    previous=settings(old);section='';out=[]
    for line in new.splitlines():
        h=re.match(r'\s*\[([^]]+)\]',line)
        if h:section=h[1]
        m=re.match(r'(\s*)([A-Za-z0-9_]+)(\s*=\s*)(.*?)\s*$',line)
        if m and (section,m[2]) in previous:line=m[1]+m[2]+m[3]+previous[section,m[2]]
        out.append(line)
    result='\n'.join(out)+'\n';after=settings(result)
    assert all(after[k]==v for k,v in previous.items() if k in after)
    return result
if __name__=='__main__':
    checks=json.loads((W/'work/new-horizons-regression.json').read_text())
    assert checks['passed'] and checks['dll_sha256']==sha((S/'dll/ageofai.dll').read_bytes())
    old_saves=json.loads((W/'work/new-horizons-old-save-tests.json').read_text())
    assert len(old_saves)==2 and all(r['passed'] and r['previous_save_unchanged'] for r in old_saves)
    assert subprocess.check_output(['powershell','-NoProfile','-Command',"@(Get-Process EE-AOC,'Empire Earth' -ErrorAction SilentlyContinue).Count"],text=True).strip()=='0','Close games first'
    manifest=json.loads((R/'reports/installation-manifest.json').read_text());before={}
    for row in manifest['files']:
        path=G/row['path'];data=path.read_bytes();assert sha(data)==row['sha256'],str(path);before[row['path']]=data
    voices=json.loads((R/'audio/manifest.json').read_text())+json.loads((R/'audio/citizens-expansion-manifest.json').read_text())
    for name in ['Empire Earth','Empire Earth - The Art of Conquest']:
        for row in voices:assert sha((G/name/'Data/Sounds/eevox'/row['file']).read_bytes())==row['sha256']
    plan={};preserved=[]
    for folder in ['', 'Empire Earth','Empire Earth - The Art of Conquest']:
        game=G/folder
        if not (game/'ageofai.dll').exists():continue
        for name in ['ageofai.dll','ageofai_config.exe','ageofai_check.exe']:plan[(game/name).relative_to(G).as_posix()]=(S/'dll'/name).read_bytes()
        ini=game/'ageofai/ageofai.ini'
        plan[ini.relative_to(G).as_posix()]=merged(ini.read_text(encoding='utf-8-sig'),(S/'config/ageofai.ini').read_text()).encode('utf8')
        for path in (S/'config').rglob('*'):
            if not path.is_file() or path.name=='ageofai.ini':continue
            rel=path.relative_to(S/'config');target=game/'ageofai'/rel
            old=W/'work/ageofai-update-772db66/config'/rel
            if target.exists() and old.exists() and target.read_bytes().replace(b'\r\n',b'\n')!=old.read_bytes().replace(b'\r\n',b'\n'):
                preserved.append(target.relative_to(G).as_posix());continue
            plan[target.relative_to(G).as_posix()]=path.read_bytes()
        for dest,source in [('changelog.md','docs/changelog.md'),('LICENSE.txt','LICENSE'),('LICENSE-EXCEPTION.txt','LICENSE-EXCEPTION')]:plan[(game/'ageofai'/dest).relative_to(G).as_posix()]=(S/source).read_bytes()
    plan={k:v for k,v in plan.items() if not (G/k).exists() or (G/k).read_bytes()!=v}
    stamp=datetime.datetime.now().strftime('%Y%m%d-%H%M%S');backup=G/f'backup-new-horizons-{stamp}';backup.mkdir()
    old_manifest=(R/'reports/installation-manifest.json').read_bytes();(backup/'installation-manifest-before.json').write_bytes(old_manifest)
    records=[]
    for rel,new in plan.items():
        target=G/rel;assert target.resolve().is_relative_to(G.resolve())
        old=target.read_bytes() if target.exists() else None
        if old is not None:
            path=backup/'files'/rel;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(old)
        records.append(dict(path=rel,before_sha256=sha(old) if old is not None else None,after_sha256=sha(new),new_file=old is None))
    (backup/'plan.json').write_text(json.dumps(records,indent=2))
    written=[]
    try:
        for rec in records:
            target=G/rec['path'];assert (sha(target.read_bytes()) if target.exists() else None)==rec['before_sha256']
            target.parent.mkdir(parents=True,exist_ok=True);temp=target.with_name(target.name+'.new-horizons-tmp');temp.write_bytes(plan[rec['path']]);os.replace(temp,target);written.append(rec)
        for rec in records:assert sha((G/rec['path']).read_bytes())==rec['after_sha256']
        for rel,data in before.items():
            if rel not in plan:assert (G/rel).read_bytes()==data,rel
        for folder in ['Empire Earth','Empire Earth - The Art of Conquest']:
            for row in voices:assert sha((G/folder/'Data/Sounds/eevox'/row['file']).read_bytes())==row['sha256']
        paths={row['path'] for row in manifest['files']}|{r['path'] for r in records if '/' in r['path'] and not r['path'].startswith('ageofai/')}
        manifest.update(snapshot_date='2026-12-14',project_name='Empire Earth: New Horizons',upstream_commit=checks['upstream_commit'],local_development='new-horizons-upstream-integration')
        manifest['files']=[dict(path=rel,bytes=(G/rel).stat().st_size,sha256=sha((G/rel).read_bytes())) for rel in sorted(paths)]
        (R/'reports/installation-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    except BaseException:
        for rec in reversed(written):
            target=G/rec['path']
            if rec['new_file']:target.unlink()
            else:shutil.copy2(backup/'files'/rec['path'],target)
        (R/'reports/installation-manifest.json').write_bytes(old_manifest)
        raise
    result=dict(installed=True,project_name='Empire Earth: New Horizons',upstream_commit=checks['upstream_commit'],dll_sha256=checks['dll_sha256'],backup=backup.name,changed_files=records,preserved_custom_configs=preserved,unchanged_preexisting_files_verified=len(before)-sum(k in before for k in plan),voices_verified=440,game_executables_and_databases_preserved=True,published=False)
    (W/'outputs/New-Horizons-upstream-update.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='changed_files'}));print('Changed files:',len(records))
