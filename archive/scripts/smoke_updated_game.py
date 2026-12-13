from pathlib import Path
import subprocess,os,time,json,sys,hashlib,re
base='--base' in sys.argv;folder='Empire Earth' if base else 'Empire Earth - The Art of Conquest';exe='Empire Earth.exe' if base else 'EE-AOC.exe';game=Path(r'C:\Games\GOG\Empire Earth Gold')/folder;slot=24 if base else 25;work=Path('work')/('smoke-update-base' if base else 'smoke-update-aoc');work.mkdir(exist_ok=True)
saves=sorted((game/'Data/Saved Games').glob('*.ees'));assert saves;save=saves[0];before=hashlib.sha256(save.read_bytes()).hexdigest()
# The user's two autosave intervals were read as 600000 ms. This fresh-map test ends at 120000 ms.
ini='[autotest]\nheadless=1\nskip_intro=1\nrandom_map=Continental\nmap_scale=small\ngame_mode=standard\nai_count=1\nstart_epoch=9\nend_epoch='+('13' if base else '14')+'\ncitizens=250\nunit_limit=4000\nseed=42\ngame_seed=42\nspeed=7.5\nquit_minutes=2\nturbo=0\ncontrol_pipe=1\n'
(work/'ageofai_autotest.ini').write_text(ini,encoding='ascii');env=dict(os.environ,EEAIMOD_SLOT=str(slot),EEAIMOD_SLOT_DIR=str(work.resolve()),EEAIMOD_HEADLESS='1')
sys.path.insert(0,str(Path('work/ageofai-update-772db66/scripts/test').resolve()));import eectl
eectl.PIPE=rf'\\.\pipe\eeaimod{slot}';p=subprocess.Popen(chr(34)+str(game/exe)+chr(34)+' -loadgame '+chr(34)+save.name+chr(34),cwd=str(game),env=env);start=time.time();snapshots=[];counts=[]
try:
 while p.poll() is None and time.time()-start<120:
  if time.time()-start>5:
   status=eectl.send('status',connect_timeout=.2,reply_timeout=2)
   if 'time_ms=' in status:
    snapshots.append(status)
    if not counts:
     count=eectl.send('count 1',connect_timeout=.2,reply_timeout=2)
     if 'error' not in count.lower():counts.append(count);print('HUMAN COUNTS',count[:1000],flush=True)
  time.sleep(2)
 if p.poll() is None:raise RuntimeError('Smoke test exceeded120 real seconds')
 assert p.returncode==0,p.returncode
 log=(work/'ageofai_log.csv').read_text(encoding='utf-8',errors='replace');spec=re.search(r'# spec: (\d+) checks against the exe, all hold',log);assert spec
 assert '# random map:' in log and snapshots,'Fresh-map simulation did not start'
 times=[int(re.search(r'time_ms=(\d+)',s)[1]) for s in snapshots];assert max(times)>60000,times
 assert hashlib.sha256(save.read_bytes()).hexdigest()==before
 result=dict(game=folder,exit_code=p.returncode,real_seconds=round(time.time()-start,2),last_observed_game_ms=max(times),native_checks=int(spec[1]),count_reply=counts,source_save_unchanged=True,map='Continental',initial_citizens_requested=250,staff_car_speed_test='native separate test passed18-19-20-21')
 Path('outputs/validacao-update-0.3/'+('Partida-base.json' if base else 'Partida-AoC.json')).write_text(json.dumps(result,indent=2),encoding='utf8');print(json.dumps(result,indent=2))
finally:
 if p.poll() is None:p.terminate();p.wait(timeout=10)
