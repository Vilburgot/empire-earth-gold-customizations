from pathlib import Path
import subprocess, hashlib, json, tempfile, zipfile, io, shutil
W=Path(__file__).resolve().parents[1];S=W/'work/ageofai-update-7e6164b';R=W/'outputs/empire-earth-gold-customizations'
A=R/'archive/source/new-horizons-7e6164b';A.mkdir(exist_ok=True)
patch=A/'new-horizons.patch'
old=R/'archive/source/new-horizons-integration.patch'
if old.exists():old.replace(patch)
changed=subprocess.check_output(['git','diff','--name-only','HEAD'],cwd=S,text=True).splitlines()
source_zip=subprocess.check_output(['git','archive','--format=zip','HEAD'],cwd=S)
with tempfile.TemporaryDirectory(prefix='nh-source-check-') as temp:
    temp=Path(temp)
    with zipfile.ZipFile(io.BytesIO(source_zip)) as z:
        assert all(not Path(n).is_absolute() and '..' not in Path(n).parts for n in z.namelist())
        z.extractall(temp)
    subprocess.run(['git','apply','--check',str(patch)],cwd=temp,check=True,capture_output=True)
    subprocess.run(['git','apply',str(patch)],cwd=temp,check=True,capture_output=True)
    for rel in changed:assert (temp/rel).read_bytes().replace(b'\r\n',b'\n')==(S/rel).read_bytes().replace(b'\r\n',b'\n'),rel
files=[]
for rel in changed:
    target=A/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(S/rel,target)
    files.append(dict(path=rel,sha256=hashlib.sha256(target.read_bytes()).hexdigest()))
result=dict(upstream_commit='7e6164b6742c54399492eba0bfa12d35f53ae24a',patch_applies_to_clean_upstream=True,all_modified_sources_match_after_line_ending_normalization=True,patch_sha256=hashlib.sha256(patch.read_bytes()).hexdigest(),files=files)
(A/'manifest.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS: patch recreates all',len(files),'modified sources on clean 7e6164b')
