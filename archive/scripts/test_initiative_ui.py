from pathlib import Path
import os,sys,json,re,subprocess,time,tempfile,shutil,hashlib
W=Path(__file__).resolve().parents[1];G=Path(r'C:\Games\GOG\Empire Earth Gold');S=W/'work/ageofai-update-772db66';sys.path.insert(0,str(S/'scripts/test'));import eectl
F=Path(tempfile.mkdtemp(prefix='ee-initiative-'));report=[]
for base in [True,False]:
 name='Empire Earth' if base else 'Empire Earth - The Art of Conquest';src=G/name;game=F/name;game.mkdir()
 for p in src.rglob('*'):
  if not p.is_file():continue
  rel=p.relative_to(src)
  if 'Saved Games' in rel.parts or 'ageofai_dumps' in rel.parts or p.suffix in ['.log','.csv']:continue
  dest=game/rel;dest.parent.mkdir(parents=True,exist_ok=True)
  if p.suffix.lower() in ['.ssa','.bik','.dls','.sgt','.sty']:os.link(p,dest)
  else:shutil.copy2(p,dest)
 for name1 in ['ageofai.dll','ageofai_check.exe','ageofai_config.exe']:
  if (S/'dll'/name1).exists():shutil.copy2(S/'dll'/name1,game/name1)
 save=next((src/'Data/Saved Games').glob('*.ees'));dest=game/'Data/Saved Games'/save.name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(save,dest)
exe_names=['Empire Earth.exe','EE-AOC.exe']
(W/'work/initiative-fixture.json').write_text(json.dumps(dict(root=str(F)),indent=2))
def run(base):
 game=F/('Empire Earth' if base else 'Empire Earth - The Art of Conquest');out=W/'work'/('initiative-native-ee' if base else 'initiative-native-aoc');out.mkdir(exist_ok=True);slot=26 if base else 27
 ini='[autotest]\nheadless=1\nskip_intro=1\nrandom_map=Continental\nmap_scale=small\ngame_mode=standard\nai_count=1\nstart_epoch=0\nend_epoch=13\ncitizens=4\nunit_limit=4000\nseed=42\ngame_seed=42\nspeed=1\nquit_minutes=30\nturbo=0\ncontrol_pipe=1\n'
 (out/'ageofai_autotest.ini').write_text(ini,encoding='ascii');eectl.PIPE=rf'\\.\pipe\eeaimod{slot}';env=dict(os.environ,EEAIMOD_SLOT=str(slot),EEAIMOD_SLOT_DIR=str(out),EEAIMOD_HEADLESS='1')
 save=next((game/'Data/Saved Games').glob('*.ees'));p=subprocess.Popen(f'"{game/exe_names[not base]}" -loadgame "{save.name}"',cwd=game,env=env);events=[]
 def send(c):
  v=eectl.send(c,connect_timeout=.3,reply_timeout=6);events.append([c,v]);return v
 try:
  end=time.time()+60
  while time.time()<end and p.poll() is None:
   v=send('status')
   if 'time_ms=' in v and int(re.search(r'time_ms=(\d+)',v)[1])>2000:break
   time.sleep(.3)
  assert p.poll() is None and 'time_ms=' in v and int(re.search(r'time_ms=(\d+)',v)[1])>2000,(p.poll(),v)
  send('pause');v=send('goldmine status 1');print('UNITS',v,flush=True)
  male=int(re.search(r'unit=(\d+) type=32',v)[1]);female=int(re.search(r'unit=(\d+) type=480',v)[1])
  print('SELECT',send(f'goldmine select {male}'),flush=True);time.sleep(1)
  v=send('controls');print('CONTROLS',v,flush=True)
  n=int(re.search(r': (\d+) controls',v)[1]);v=send(f'controls {max(0,n-4)}');print('TAIL',v,flush=True)
  assert 'native buttons created' in (out/'ageofai_log.csv').read_text(errors='replace')
  for command in [f'uifire {n-2} click','goldmine status 1',f'uifire {n-1} click','goldmine status 1']:
   print(command,send(command),flush=True);time.sleep(.3)
  print('SHOT',send('shot Initiative'),flush=True)
  send(f'goldmine select {female}');time.sleep(.5);print('FEMALE',send(f'controls {n-2}'),flush=True)
  send('quit');p.wait(timeout=20);assert p.returncode==0
  report.append(dict(game=game.name,passed=True,events=events))
 finally:
  (out/'events.json').write_text(json.dumps(events,indent=2))
  if p.poll() is None:p.terminate();p.wait(timeout=10)
for base in [True,False]:run(base)
(W/'outputs/initiative-ui-initial.json').write_text(json.dumps(report,indent=2));print('PASSED')
