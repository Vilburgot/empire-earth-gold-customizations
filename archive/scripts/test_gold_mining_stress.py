from pathlib import Path
import sys,os,time,subprocess,json,re,hashlib
sys.path.insert(0,str(Path('work/ageofai-update-772db66/scripts/test').resolve()))
import eectl
ROOT=Path(r'${GAME_ROOT}')
def run(base):
 game=ROOT/('Empire Earth' if base else 'Empire Earth - The Art of Conquest')
 exe=game/('Empire Earth.exe' if base else 'EE-AOC.exe')
 folder=Path('work')/('stress-gold-mining-ee' if base else 'stress-gold-mining-aoc');folder.mkdir(exist_ok=True)
 log=folder/'ageofai_log.csv'
 if log.exists():log.replace(folder/f'previous-{time.time_ns()}.csv')
 ini='[autotest]\nheadless=1\nskip_intro=1\nrandom_map=Continental\nmap_scale=small\ngame_mode=standard\nai_count=1\nstart_epoch=1\nend_epoch=3\ncitizens=250\nunit_limit=4000\nseed=42\ngame_seed=42\nspeed=7.5\nquit_minutes=30\nturbo=0\ncontrol_pipe=1\n'
 (folder/'ageofai_autotest.ini').write_text(ini,encoding='ascii')
 save=sorted((game/'Data/Saved Games').glob('*.ees'))[0];before=hashlib.sha256(save.read_bytes()).hexdigest()
 slot=26 if base else 27;eectl.PIPE=rf'\\.\pipe\eeaimod{slot}'
 env=dict(os.environ,EEAIMOD_SLOT=str(slot),EEAIMOD_SLOT_DIR=str(folder.resolve()),EEAIMOD_HEADLESS='1')
 p=subprocess.Popen(f'"{exe}" -loadgame "{save.name}"',cwd=str(game),env=env)
 replies=[];snapshots=[]
 def send(cmd):
  reply=eectl.send(cmd,connect_timeout=.3,reply_timeout=5);replies.append([cmd,reply]);return reply
 def units():return send('goldmine status 1')
 def parse(text,key):
  return [dict((a,int(b) if re.fullmatch(r'-?\d+',b) else b) for a,b in re.findall(r'(\w+)=([^\s]+)',line)) for line in text.splitlines() if line.startswith(key+'=')]
 try:
  deadline=time.time()+60
  while time.time()<deadline and p.poll() is None:
   status=send('status')
   if 'time_ms=' in status and int(re.search(r'time_ms=(\d+)',status)[1])>2000:break
   time.sleep(.5)
  assert p.poll() is None and 'time_ms=' in status,('startup',p.poll(),status)
  print('START',game.name,flush=True)
  count=send('count 1');assert '32:125' in count and '480:125' in count,count
  send('speed 7.5')
  end=time.time()+9
  while time.time()<end:time.sleep(.3)
  state=units();print(state.splitlines()[:2],flush=True)
  automatic=int(re.search(r'auto=(\d+)',state)[1]);assert automatic>0,state[:400]
  mines=parse(send('goldmine sites'),'site');assert all(s['workers']<=12 for s in mines),mines
  send('quit');p.wait(timeout=20);assert p.returncode==0
  report=dict(game=game.name,passed=True,citizens=250,men=125,women=125,automatic_assignments=automatic,max_native_mine_workers=max(s['workers'] for s in mines),dll_sha256=hashlib.sha256((game/'ageofai.dll').read_bytes()).hexdigest(),exit_code=p.returncode,save_unchanged=hashlib.sha256(save.read_bytes()).hexdigest()==before)
  Path('outputs/Gold-mining-stress-'+('ee' if base else 'aoc')+'.json').write_text(json.dumps(report,indent=2),encoding='utf8');print(json.dumps(report),flush=True)
 finally:
  (folder/'last-replies.json').write_text(json.dumps(replies,indent=2),encoding='utf8')
  if p.poll() is None:p.terminate();p.wait(timeout=10)
if __name__=='__main__':
 run(True);run(False)
