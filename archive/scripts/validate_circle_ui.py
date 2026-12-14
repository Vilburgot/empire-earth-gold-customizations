"""Native validation on isolated copies: actual button events, range, idle behavior and save/reload."""
from pathlib import Path
import os,sys,json,re,subprocess,time,shutil,struct,hashlib
W=Path(__file__).resolve().parents[1];S=W/'work/ageofai-update-772db66';F=Path(json.loads((W/'work/initiative-fixture.json').read_text())['root'])
sys.path.insert(0,str(S/'scripts/test'));import eectl
for folder in ['Empire Earth','Empire Earth - The Art of Conquest']:
 for name in ['ageofai.dll','ageofai_config.exe','ageofai_check.exe']:shutil.copy2(S/'dll'/name,F/folder/name)

def rows(text, key='unit'):
 return [dict((k,int(v) if re.fullmatch(r'-?\d+',v) else v) for k,v in re.findall(r'(\w+)=([^\s]+)',line)) for line in text.splitlines() if line.startswith(key+'=')]

def assert_medallions_drawn(bmp_path, points):
 data=bmp_path.read_bytes()
 offset,dib,w,h,planes,bpp=struct.unpack_from('<IIiiHH',data,10)
 stride=((w*(bpp//8)+3)//4)*4;step=bpp//8
 for idx,(cx,cy) in enumerate(points):
  gold=0
  for dy in range(-10,11,2):
   for dx in range(-10,11,2):
    px,py=cx+dx,cy+dy
    row=(h-1-py) if h>0 else py
    pos=offset+row*stride+px*step
    b,g,r=data[pos],data[pos+1],data[pos+2]
    if r>=120 and r>=g+18 and g>=b+25:gold+=1
  assert gold>=8,f'Medallion {idx} not visually rendered in {bmp_path.name} (gold_samples={gold})'

class Session:
 def __init__(self,base,name=None):
  self.base=base;self.game=F/('Empire Earth' if base else 'Empire Earth - The Art of Conquest');self.out=W/'work'/('initiative-validation-ee' if base else 'initiative-validation-aoc');self.out.mkdir(exist_ok=True);self.events=[]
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
 s=Session(base)
 try:
  checks=[];a,b=[u['unit'] for u in s.units() if u['type']==32][:2];female=next(u['unit'] for u in s.units() if u['type']==480)
  text=s.select(a);points=[]
  for line in text.splitlines()[1:]:
   nums=re.search(r'@@\s+(-?\d+)\s+(-?\d+)\s+(-?\d+)\s+(-?\d+)',line);assert nums,line
   l,t,r,bt=map(int,nums.groups());points.append(((l+r)//2,(t+bt)//2));assert l>=140 and abs((r-l)-(bt-t))<30
  assert 'Initiative ON:' in s.send(f'controls help {s.n-2}')
  assert 'Search Range 20%' in s.send(f'controls help {s.n-1}');checks.append('Native help strings report current ON and 20% states')
  s.send('vmouse 600 200');time.sleep(.6);s.send('shot CircleIdleFinal')
  assert_medallions_drawn(s.out/'ageofai_dumps/CircleIdleFinal.bmp',points);checks.append('Both medallions remain visually rendered across continuous idle frames')
  for idx,(x,y) in enumerate(points):
   s.send(f'vmouse {x-2} {y-2}');time.sleep(.25);s.send(f'vmouse {x} {y}');time.sleep(1)
   s.send('shot '+('CircleInitiativeHelpFinal' if not idx else 'CircleRangeHelpFinal'))
  # A real virtual mouse click, then the native queued events used in the previous regression.
  x,y=points[0];s.send(f'vmouse {x} {y}');time.sleep(.3);s.send(f'vclick {x} {y}');time.sleep(.6)
  assert s.get(a)['initiative']==0,s.get(a);checks.append('Mouse click on the Initiative medallion changes the selected citizen policy')
  assert 'Initiative OFF:' in s.send(f'controls help {s.n-2}')
  s.click(0);assert s.get(a)['initiative']==1
  for expected in [30,40,10,15,20]:
   s.click(1);assert s.get(a)['range']==expected;assert f'Search Range {expected}%' in s.send(f'controls help {s.n-1}')
  checks.append('Five range icons and dynamic descriptions follow all choices')
  # Create a genuine foundation beside the citizen, then issue the native build/repair goal.
  s.send('vmouse 600 200');origin=s.get(a);x,y=origin['x'],origin['y']
  count=s.send('count 1');center=next(int(t) for t,n in re.findall(r'(\d+):(\d+)',count) if int(t) not in [32,480])
  buildings=[]
  for dx,dy in [(5,0),(-5,0),(0,5),(0,-5),(8,2)]:
   q=s.send(f'found 1 {center} {x+dx} {y+dy}')
   if 'ok:' in q and '00000000' not in q and "couldn't" not in q:buildings.append((x+dx,y+dy));break
  assert buildings,q
  bx,by=buildings[0];assert 'ok:' in s.send(f'build 1 {bx} {by} {x} {y} 1')
  assert 'BuildRepair' in s.get(a)['goal'],s.get(a)
  s.select(a);s.send('resume')
  def construction_progress():
   text=s.send(f'objs 1 {center}')
   m=re.search(rf'\[{bx},{by} hp (\d+)/',text)
   return m and int(m[1])>1 and 'BuildRepair' in s.get(a)['goal']
  s.wait(construction_progress,30);s.send('pause');s.select(a)
  work_state=s.get(a);building_state=s.send(f'objs 1 {center}')
  time.sleep(.6);s.send('shot CircleBuildingFinal');now=s.send('controls '+str(s.n-2));assert 'mode 1' in now and '47000' in now
  assert_medallions_drawn(s.out/'ageofai_dumps/CircleBuildingFinal.bmp',points)
  assert 'Initiative ON:' in s.send(f'controls help {s.n-2}');checks.append('Both medallions remain in command slots during a real native BuildRepair order')
  s.send(f'goldmine initiative {b} 0');s.send(f'goldmine pair {a} {b}');time.sleep(.6)
  assert 'Mixed' in s.send(f'controls help {s.n-2}');s.send('shot CircleMixedFinal')
  assert_medallions_drawn(s.out/'ageofai_dumps/CircleMixedFinal.bmp',points);checks.append('Mixed selection has an explicit icon and description')
  s.select(female);assert s.send('controls '+str(s.n-2)).count('mode 0')==2;checks.append('Women still hide both controls')
  reports.append(dict(game='ee' if base else 'aoc',passed=True,dll_sha256=hashlib.sha256((s.game/'ageofai.dll').read_bytes()).hexdigest(),controls=text,points=points,checks=checks,build_goal='EEUGBuildRepair',foundation=(bx,by),working_citizen=work_state,building_progress=building_state))
  print(json.dumps(reports[-1]),flush=True)
 finally:s.close()
Path('work/circle-ui-native-validation.json').write_text(json.dumps(reports,indent=2))
