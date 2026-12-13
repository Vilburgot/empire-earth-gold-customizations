from pathlib import Path
import json,re,shutil,hashlib,subprocess,datetime
root=Path(r'C:\Games\GOG\Empire Earth Gold');src=Path('work/ageofai-update-772db66');state=json.loads(Path('work/update-baseline-20261213.json').read_text());back=Path(state['backup']);known={r['path'] for r in state['files']};created=[];updates=[]
assert subprocess.check_output(['powershell','-NoProfile','-Command',"@(Get-Process EE-AOC,'Empire Earth' -ErrorAction SilentlyContinue).Count"],text=True).strip()=='0'
def parse(text):
 s='';out={}
 for line in text.splitlines():
  m=re.match(r'\s*\[([^]]+)\]',line)
  if m:s=m[1]
  m=re.match(r'\s*([A-Za-z0-9_]+)\s*=\s*(.*?)\s*$',line)
  if m:out[(s,m[1])]=m[2]
 return out
def merged(old,new):
 prev=parse(old);out=[];s=''
 for line in new.splitlines():
  m=re.match(r'\s*\[([^]]+)\]',line)
  if m:s=m[1]
  m=re.match(r'(\s*)([A-Za-z0-9_]+)(\s*=\s*)(.*?)\s*$',line)
  if m and (s,m[2]) in prev:line=m[1]+m[2]+m[3]+prev[(s,m[2])]
  out.append(line)
 result='\n'.join(out)+'\n';after=parse(result);assert all(after[k]==v for k,v in prev.items() if k in after);return result

def put(p,d):
 if str(p) not in known:created.append(str(p))
 p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(d);updates.append(dict(path=str(p),sha256=hashlib.sha256(d).hexdigest(),bytes=len(d)))
new_ini=(src/'config/ageofai.ini').read_text(encoding='utf-8-sig')
for folder in ['', 'Empire Earth','Empire Earth - The Art of Conquest']:
 game=root/folder
 if not (game/'ageofai.dll').exists():continue
 for n in ['ageofai.dll','ageofai_config.exe','ageofai_check.exe']:put(game/n,(src/'dll'/n).read_bytes())
 ini=game/'ageofai/ageofai.ini';text=merged(ini.read_text(encoding='utf-8-sig'),new_ini);put(ini,text.encode('utf8'))
 for n in ['language.eeai','README.txt']:
  put(game/'ageofai'/n,(src/'config'/n).read_bytes())
 for n in ['setup.eeai','texfix.eeai']:
  p=game/'ageofai'/n
  # These were unchanged from the release in the compared game; preserve existing user files nonetheless.
  if not p.exists():put(p,(src/'config'/n).read_bytes())
 for p in (src/'config/personalities').rglob('*'):
  if p.is_file():put(game/'ageofai/personalities'/p.relative_to(src/'config/personalities'),p.read_bytes())
 put(game/'ageofai/changelog.md',(src/'docs/changelog.md').read_bytes());put(game/'ageofai/LICENSE.txt',(src/'LICENSE').read_bytes());put(game/'ageofai/LICENSE-EXCEPTION.txt',(src/'LICENSE-EXCEPTION').read_bytes())
for folder in ['Empire Earth','Empire Earth - The Art of Conquest']:
 path=root/folder/'Data/db/dbupgrade.dat'
 if str(path) not in known:created.append(str(path))
for r in state['files']:
 if r['path'].endswith(('Empire Earth.exe','EE-AOC.exe')):assert hashlib.sha256(Path(r['path']).read_bytes()).hexdigest()==r['sha256']
report=dict(date='2026-12-13',upstream_commit='772db66e123b97fc28ab66b9117756e6898ca398',version='0.3-dev (unreleased source build)',compiler='llvm-mingw 20261202',build_exit_code=0,backup=str(back),previous_dll_sha256='a4c83187d9cca2944ab9b3235403f02fbf56eab4010ef286b937640c36a5a63d',new_dll_sha256=hashlib.sha256((src/'dll/ageofai.dll').read_bytes()).hexdigest(),custom_executables_preserved=True,created_files=sorted(set(created)),updated_files=updates)
state['created_files']=report['created_files'];Path('work/update-baseline-20261213.json').write_text(json.dumps(state,indent=2),encoding='utf8');(back/'update-state.json').write_text(json.dumps(state,indent=2),encoding='utf8');Path('outputs/Atualizacao-Age-of-AI-0.3-dev.json').write_text(json.dumps(report,indent=2),encoding='utf8');print('Installed latest source build in root, EE and AoC. New DLL:',report['new_dll_sha256'],'files updated',len(updates),'new files',len(set(created)))
