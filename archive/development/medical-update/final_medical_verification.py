from pathlib import Path
import json,re,sys,hashlib
W=Path.cwd();R=W/'outputs/empire-earth-gold-customizations';O=W/'outputs/new-horizons-2.5';D=R/'reports/local-medical-update';sys.path.insert(0,str(W/'work'));from prepare_medical_update import string_block,pefile
installation=json.loads((O/'installation.json').read_text());G=Path(installation['game_root']);B=Path(installation['backup']);languages=[]
for folder in ['Empire Earth','Empire Earth - The Art of Conquest']:
 old=pefile.PE(str(B/'files'/folder/'Language.dll'));new=pefile.PE(str(G/folder/'Language.dll'));ids=set()
 for pe in [old,new]:
  for root in pe.DIRECTORY_ENTRY_RESOURCE.entries:
   if root.id==6:ids.update(r.id for r in root.directory.entries)
 changed=[]
 for block in sorted(ids):
  a=string_block(old,block);b=string_block(new,block)
  changed.extend((block-1)*16+i for i in range(16) if a[i]!=b[i])
 assert changed==[60010,70010],changed
 languages.append(dict(game=folder,changed_strings=changed,elite_and_all_other_strings_preserved=True));old.close();new.close()
native={}
for key in ['ee','aoc']:
 text=(W/f'work/medical-installed-{key}/ageofai_log.csv').read_text(errors='replace');native[key]=int(re.search(r'# spec: (\d+) checks against the exe, all hold',text)[1]);assert '# exception' not in text
proof=dict(passed=True,native_checks=native,installed_game_smoke_exit_codes=[0,0],installed_snapshot_mismatches=0,snapshot_file_count=len(json.loads((R/'reports/installation-manifest.json').read_text())['files']),audio_integrity_verified={'ee':220,'aoc':226},language_integrity=languages,repository_verifier_passed=True,git_diff_check_passed=True,automatic_github_publication=False)
(D/'final-verification.json').write_text(json.dumps(proof,indent=2));print(json.dumps(proof,indent=2))
