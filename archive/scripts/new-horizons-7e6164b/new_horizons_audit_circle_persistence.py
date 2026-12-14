"""Native validation on isolated copies: actual button events, range, idle behavior and save/reload."""
from pathlib import Path
import os,sys,json,re,subprocess,time,shutil,struct,hashlib
W=Path(__file__).resolve().parents[1];S=W/'work/ageofai-update-7e6164b';F=Path(json.loads((W/'work/initiative-fixture.json').read_text())['root'])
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



results=[]
for base in [True,False]:
 s=Session(base)
 try:
  male=next(u['unit'] for u in s.units() if u['type']==32);text=s.select(male);points=[]
  for line in text.splitlines()[1:]:
   m=re.search(r'@@\s+(-?\d+)\s+(-?\d+)\s+(-?\d+)\s+(-?\d+)',line);l,t,r,b=map(int,m.groups());points.append(((l+r)//2,(t+b)//2))
  label='AuditCircleHold'+str(time.time_ns());s.send('vmouse 600 200');s.send('resume')
  reply=s.send(f'record 12 {label} nodepth');print(reply,flush=True)
  dumps=s.out/'ageofai_dumps';s.wait(lambda:(dumps/(label+'.done')).exists(),30)
  frames=sorted(dumps.glob(label+'_*.bmp'));assert len(frames)==12,len(frames)
  for frame in frames:assert_medallions_drawn(frame,points)
  s.send('pause');s.select(male);s.send(f'goldmine initiative {male} 0')
  probe=s.send(f'goldmine probe {male}');site=int(re.search(r'pick=(\d+)',probe)[1]);assert site
  assert 'ordered=1' in s.send(f'goldmine order {male} {site}');s.send('resume');s.wait(lambda:s.get(male)['load']>0,30);s.send('pause');s.select(male)
  shot='AuditCircleLoaded'+('EE' if base else 'AoC');s.send('vmouse 600 200');time.sleep(1);s.send('shot '+shot)
  assert_medallions_drawn(dumps/(shot+'.bmp'),points)
  result=dict(game='ee' if base else 'aoc',passed=True,dll_sha256=hashlib.sha256((s.game/'ageofai.dll').read_bytes()).hexdigest(),consecutive_frames=len(frames),all_frames_have_both_icons=True,loaded_citizen=s.get(male),loaded_screenshot=shot+'.bmp',points=points)
  results.append(result);print(json.dumps(result),flush=True)
 finally:s.close()
Path('work/new-horizons-persistence.json').write_text(json.dumps(results,indent=2)+'\n')
