from pathlib import Path
import json,hashlib,shutil,subprocess,difflib,zipfile,io
W=Path(__file__).resolve().parents[1];R=W/'outputs/empire-earth-gold-customizations';O=W/'outputs/new-horizons-2.5';G=Path('C:/Games/GOG/Empire Earth Gold');S=W/'work/ageofai-update-7e6164b';D=R/'reports/local-medical-update';D.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
installation=json.loads((O/'installation.json').read_text());before=Path(installation['backup'])/'installation-manifest-before.json';shutil.copy2(before,D/'installation-manifest-before.json')
manifest=json.loads(before.read_text());files={r['path']:r for r in manifest['files']}
for entry in installation['files']:
 p=G/entry['path'];files[entry['path']]=dict(path=entry['path'],bytes=p.stat().st_size,sha256=sha(p))
manifest.update(customization_version='2.4.0+local.medical',local_development='ambulance-nuclear-robot-voices',files=sorted(files.values(),key=lambda r:r['path']),sound_records={'Empire Earth':1185,'Empire Earth - The Art of Conquest':1313},extra_audio_manifests={'Empire Earth - The Art of Conquest':['audio/robot-citizens-manifest.json']})
(R/'reports/installation-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
for name in ['installation.json','ambulance-smoke.json','medical-behavior.json','medical-reload-radius.json','medical-overlap.json','robot-native-aoc.json','robot-voice-patch.json','nuclear-native.json','nuclear-baseline.json','nuclear-cp-validation.json','staging-audit.json','healing-vtables.json']:
 shutil.copy2(O/name,D/name)
shutil.copy2(O/'audio/verification.json',D/'robot-audio-verification.json')
for name in ['classic-native.png','future-native.png','hospital-native.png']:shutil.copy2(O/name,R/'assets/ambulance'/name)
source_dest=R/'archive/source/new-horizons-medical-7e6164b';source_dest.mkdir(exist_ok=True);patch=[];source_records=[]
names=subprocess.check_output(['git','diff','--name-only','HEAD'],cwd=S,text=True).splitlines()+['dll/engine/ambulance.c']
for name in sorted(set(names)):
 path=S/name;target=source_dest/name;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(path,target)
 result=subprocess.run(['git','show','HEAD:'+name],cwd=S,capture_output=True);old=result.stdout.decode('utf-8').replace('\r\n','\n') if result.returncode==0 else ''
 new=path.read_text().replace('\r\n','\n');patch.extend(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='a/'+name if old else '/dev/null',tofile='b/'+name,n=3));source_records.append(dict(path=name,sha256=sha(path)))
patchfile=source_dest/'new-horizons.patch';patchfile.write_text(''.join(patch),encoding='utf-8',newline='\n')
validation=W/'work/new-horizons-2.5/source-validation';validation.mkdir(exist_ok=True)
z=subprocess.check_output(['git','archive','--format=zip','HEAD'],cwd=S);zipfile.ZipFile(io.BytesIO(z)).extractall(validation)
subprocess.run(['git','apply','--check',str(patchfile)],cwd=validation,check=True)
subprocess.run(['git','apply',str(patchfile)],cwd=validation,check=True)
assert all((validation/r['path']).read_text().replace('\r\n','\n')==(S/r['path']).read_text().replace('\r\n','\n') for r in source_records)
(source_dest/'manifest.json').write_text(json.dumps(dict(upstream_commit='7e6164b6742c54399492eba0bfa12d35f53ae24a',dll_sha256=sha(S/'dll/ageofai.dll'),patch_applied_to_clean_upstream=True,files=source_records),indent=2))
print('Updated local snapshot and reports; source patch reproduces',len(source_records),'files')
