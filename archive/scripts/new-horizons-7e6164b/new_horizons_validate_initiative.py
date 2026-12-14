"""Native validation on isolated copies: actual button events, range, idle behavior and save/reload."""
from pathlib import Path
import os,sys,json,re,subprocess,time,shutil,struct,hashlib
W=Path(__file__).resolve().parents[1];S=W/'work/ageofai-update-7e6164b';F=Path(json.loads((W/'work/initiative-fixture.json').read_text())['root'])
sys.path.insert(0,str(S/'scripts/test'));import eectl
for folder in ['Empire Earth','Empire Earth - The Art of Conquest']:
 for name in ['ageofai.dll','ageofai_config.exe','ageofai_check.exe']:shutil.copy2(S/'dll'/name,F/folder/name)

def rows(text, key='unit'):
 return [dict((k,int(v) if re.fullmatch(r'-?\d+',v) else v) for k,v in re.findall(r'(\w+)=([^\s]+)',line)) for line in text.splitlines() if line.startswith(key+'=')]

class Session:
 def __init__(self,base,name=None):
  self.base=base;self.game=F/('Empire Earth' if base else 'Empire Earth - The Art of Conquest');self.out=W/'work'/('new-horizons-validation-ee' if base else 'new-horizons-validation-aoc');self.out.mkdir(exist_ok=True);self.events=[]
  self.slot=22 if base else 23;eectl.PIPE=rf'\\.\pipe\eeaimod{self.slot}'
  ini='[autotest]\nheadless=1\nskip_intro=1\nspeed=3\nquit_minutes=30\nturbo=0\ncontrol_pipe=1\n'
  if name is None:ini+='random_map=Continental\nmap_scale=small\ngame_mode=standard\nai_count=1\nstart_epoch=0\nend_epoch='+('13' if base else '14')+'\ncitizens=4\nunit_limit=4000\nseed=42\ngame_seed=42\n'
  (self.out/'ageofai_autotest.ini').write_text(ini,encoding='ascii')
  log=self.out/'ageofai_log.csv'
  if log.exists():log.replace(self.out/f'previous-{time.time_ns()}.csv')
  if name is None:name=next((self.game/'Data/Saved Games').glob('*.ees')).name
  exe=self.game/('Empire Earth.exe' if base else 'EE-AOC.exe');env=dict(os.environ,EEAIMOD_SLOT=str(self.slot),EEAIMOD_SLOT_DIR=str(self.out),EEAIMOD_HEADLESS='1')
  self.proc=subprocess.Popen(f'"{exe}" -loadgame "{name}"',cwd=self.game,env=env)
  try:
   self.wait(lambda:'time_ms=' in self.send('status') and int(re.search(r'time_ms=(\d+)',self.send('status'))[1])>2000,60)
   self.wait(lambda:'P1 cap=' in self.send('goldmine status 1') and len(self.units())>0,30)
   self.wait(lambda:'EEUIFMainGame@@' in self.send('controls'),40)
  except BaseException:
   self.proc.terminate();self.proc.wait(timeout=10);raise
  if 'paused=0' in self.send('status'):self.send('pause')
 def send(self,cmd):
  reply=eectl.send(cmd,connect_timeout=.3,reply_timeout=6);self.events.append([cmd,reply]);return reply
 def wait(self,condition,seconds=10):
  end=time.time()+seconds
  while time.time()<end and self.proc.poll() is None:
   if condition():return
   time.sleep(.15)
  raise AssertionError(dict(exit=self.proc.poll(),recent=self.events[-3:]))
 def units(self):return rows(self.send('goldmine status 1'))
 def get(self,id):return next(v for v in self.units() if v['unit']==id)
 def select(self,id):
  assert 'selected=1' in self.send(f'goldmine select {id}');time.sleep(.4)
  text=self.send('controls');self.n=int(re.search(r': (\d+) controls',text)[1]);return self.send(f'controls {self.n-2}')
 def click(self,index):
  assert 'ok:' in self.send(f'uifire {self.n-2+index} click');time.sleep(.25)
 def close(self):
  try:
   self.send('quit');self.proc.wait(timeout=20);assert self.proc.returncode==0
  finally:
   if self.proc.poll() is None:self.proc.terminate();self.proc.wait(timeout=10)
   (self.out/f'events-{time.time_ns()}.json').write_text(json.dumps(self.events,indent=2))

reports=[]
for base in [True,False]:
 s=None
 try:
  s=Session(base);units=s.units();men=[u for u in units if u['type']==32];women=[u for u in units if u['type']==480];a,b=men[:2];female=women[0]['unit'];a=a['unit'];b=b['unit'];checks=[]
  assert all(u['initiative']==1 and u['range']==20 for u in men);checks.append('Default ON / 20% for both original men')
  controls=s.select(a);assert controls.count('mode 1')==2,controls
  s.click(0);assert s.get(a)['initiative']==0 and s.get(b)['initiative']==1;checks.append('Native Initiative button toggles only the selected male')
  cycle=[]
  for expected in [30,40,10,15,20]:
   s.click(1);u=s.get(a);assert u['range']==expected,u
   probe=s.send(f'goldmine probe {a}');numbers=dict((k,int(v)) for k,v in re.findall(r'(\w+)=(\d+)',probe));assert numbers['radius']==numbers['map']*expected//100,probe;cycle.append(numbers)
  checks.append('Five Search Range choices cycle correctly and drive the native search radius')
  assert s.select(female).count('mode 0')==2
  assert 'policy=0' in s.send(f'goldmine initiative {female} 0');checks.append('Women hide both buttons and reject policy writes')
  # Multi-selection uses the same native message as control-click cards, then real button events.
  assert 'selected=1' in s.send(f'goldmine pair {a} {b}');time.sleep(.5)
  s.click(0);assert s.get(a)['initiative']==s.get(b)['initiative']==1
  s.click(0);assert s.get(a)['initiative']==s.get(b)['initiative']==0
  assert 'policy=1' in s.send(f'goldmine initiative {b} 1');checks.append('Mixed selection enables all selected men; a second click disables all')
  s.select(a);s.click(0);assert s.get(a)['initiative']==1;s.click(0);assert s.get(a)['initiative']==0
  assert 'ok:' in s.send('shot InitiativeControls')
  # Original idle automation: the disabled citizen stays idle, while the enabled peer seeks a mine.
  s.send('resume');s.wait(lambda:s.get(b)['goal']!='none',25)
  s.wait(lambda:int(re.search(r'time_ms=(\d+)',s.send('status'))[1])>45000,20)
  assert s.get(a)['goal']=='none' and all(s.get(u['unit'])['goal']=='none' for u in women)
  s.send('pause');checks.append('OFF citizen remains idle beyond 30 seconds; ON peer auto-mines; women remain idle')
  sites=rows(s.send('goldmine sites'),'site');busy=s.get(b)['site'];near=next(q for q in sites if q['site']==busy)
  assert 'ordered=1' in s.send(f"goldmine order {a} {near['site']}")
  s.send('resume');s.wait(lambda:s.get(a)['load']>0,25);assert s.get(a)['initiative']==0;s.send('pause');checks.append('Manual mining still works while Initiative is OFF')
  # Find a real, reachable candidate between the 10% and 20% radii, using the native finder itself.
  size=cycle[0]['map'];small=size*10//100;normal=size*20//100;origin=s.get(a)
  candidates=[]
  for y in range(4,size-4,2):
   for x in range(4,size-4,2):
    closest=min((q['x']-x)**2+(q['y']-y)**2 for q in sites)
    if small*small<closest<=normal*normal:candidates.append(((x-origin['x'])**2+(y-origin['y'])**2,x,y))
  boundary=None
  for _,x,y in sorted(candidates)[:24]:
   ids={u['unit'] for u in s.units()};s.send(f'spawn 1 32 {x} {y} 1');s.send('resume')
   s.wait(lambda:any(u['unit'] not in ids and u['type']==32 for u in s.units()),5);s.send('pause');time.sleep(.1)
   fresh=[u for u in s.units() if u['unit'] not in ids and u['type']==32]
   if not fresh:continue
   test=fresh[0]['unit'];s.send(f'goldmine initiative {test} 0');s.send(f'goldmine range {test} 10');lo=s.send(f'goldmine probe {test}')
   s.send(f'goldmine range {test} 20');hi=s.send(f'goldmine probe {test}')
   if 'pick=0' in lo and re.search(r'pick=([1-9]\d*)',hi):boundary=dict(unit=test,small=lo.strip(),normal=hi.strip());break
  assert boundary,dict(message='No native radius-boundary case found',candidates=len(candidates))
  checks.append('A reachable mine outside 10% is rejected at 10% and accepted at the default 20%')
  # Persist two distinct policies; verify both the serialized block and actual reload.
  assert 'policy=1' in s.send(f'goldmine initiative {a} 0')
  assert 'policy=1' in s.send(f'goldmine range {a} 15')
  assert 'policy=1' in s.send(f'goldmine range {b} 40')
  stem='EEGCIni'+str(time.time_ns());name=stem+'.ees';assert 'ok:' in s.send('save '+stem)
  saved=s.game/'Data/Saved Games'/name;side=saved.with_suffix('.ageofai');s.wait(lambda:saved.exists() and side.exists(),15)
  time.sleep(.5);raw=side.read_bytes();assert raw[:7]==b'EEAIMOD';pos=32;block=None
  while pos+40<=len(raw):
   tag=raw[pos:pos+32].split(b'\0')[0];size,layout=struct.unpack_from('<II',raw,pos+32);pos+=40
   if tag==b'g_gold_policy':block=raw[pos:pos+size]
   pos+=size
  assert block is not None and len(block)==65536*8
  assert struct.unpack_from('<II',block,(a&65535)*8)==(a,3)
  assert struct.unpack_from('<II',block,(b&65535)*8)==(b,8)
  legacy=saved.with_name(stem+'Legacy.ees');shutil.copy2(saved,legacy)
  s.close();s=None
  s=Session(base,name);assert s.get(a)['initiative']==0 and s.get(a)['range']==15 and s.get(b)['initiative']==1 and s.get(b)['range']==40;checks.append('Actual save/reload restores independent per-citizen policies')
  # Epoch upgrades keep policies and native controls; latest AoC epoch included.
  s.select(a)
  for epoch in range(14 if base else 15):
   assert s.get(a)['initiative']==0 and s.get(a)['range']==15
   assert s.send(f'controls {s.n-2}').count('mode 1')==2
   if epoch<(13 if base else 14):assert '->' in s.send('epochup 1')
  checks.append('Both buttons and policies persist through all epochs')
  s.close();s=None
  s=Session(base,legacy.name);assert all(u['initiative']==1 and u['range']==20 for u in s.units() if u['type']==32);checks.append('Save without the new sidecar block defaults to ON / 20%')
  log=(s.out/'ageofai_log.csv').read_text(errors='replace');native=int(re.search(r'# spec: (\d+) checks against the exe, all hold',log)[1]);s.close();s=None
  report=dict(game='Empire Earth' if base else 'Art of Conquest',passed=True,checks=checks,range_cycle=cycle,radius_boundary=boundary,native_checks=native,dll_sha256=hashlib.sha256((S/'dll/ageofai.dll').read_bytes()).hexdigest(),actual_game_written=False)
  reports.append(report);(W/'outputs'/('new-horizons-validation-ee.json' if base else 'new-horizons-validation-aoc.json')).write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
 finally:
  if s is not None:s.close()
print('ALL INITIATIVE VALIDATIONS PASSED')
