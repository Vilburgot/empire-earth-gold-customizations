from pathlib import Path
import sys,os,time,subprocess,json,re,hashlib
sys.path.insert(0,str(Path('work/ageofai-update-7e6164b/scripts/test').resolve()))
import eectl
ROOT=Path(json.loads(Path('work/initiative-fixture.json').read_text())['root'])
def run(base):
 game=ROOT/('Empire Earth' if base else 'Empire Earth - The Art of Conquest')
 exe=game/('Empire Earth.exe' if base else 'EE-AOC.exe')
 folder=Path('work')/('test-new-horizons-mining-ee' if base else 'test-new-horizons-mining-aoc');folder.mkdir(exist_ok=True)
 log=folder/'ageofai_log.csv'
 if log.exists():log.replace(folder/f'previous-{time.time_ns()}.csv')
 ini='[autotest]\nheadless=1\nskip_intro=1\nrandom_map=Continental\nmap_scale=small\ngame_mode=standard\nai_count=1\nstart_epoch=1\nend_epoch=3\ncitizens=4\nunit_limit=4000\nseed=42\ngame_seed=42\nspeed=2.5\nquit_minutes=30\nturbo=0\ncontrol_pipe=1\n'
 (folder/'ageofai_autotest.ini').write_text(ini,encoding='ascii')
 save=sorted((game/'Data/Saved Games').glob('*.ees'))[0];before=hashlib.sha256(save.read_bytes()).hexdigest()
 slot=28 if base else 29;eectl.PIPE=rf'\\.\pipe\eeaimod{slot}'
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
  original=parse(units(),'unit');assert original,units()
  site_text=send('goldmine sites');sites=parse(site_text,'site');assert sites,site_text
  origin=original[0];site=min(sites,key=lambda s:(s['x']-origin['x'])**2+(s['y']-origin['y'])**2)
  print('ORIGIN',origin,'SITE',site,flush=True)
  # Spawn a soldier beside a real mine on the same accessible land, then issue a real native gather order.
  send(f"spawn 1 170 {site['x']+3} {site['y']+3} 1")
  time.sleep(1)
  soldiers=[u for u in parse(units(),'unit') if u['type']==170];assert soldiers,replies[-2:]
  soldier=soldiers[0]
  result=send(f"goldmine order {soldier['unit']} {site['site']}");assert 'ordered=1' in result,result
  end=time.time()+28
  while time.time()<end and p.poll() is None:
   text=units();snapshots.append(text);time.sleep(.6)
  rows=[u for text in snapshots for u in parse(text,'unit') if u['type']==170]
  animated=[u for u in rows if u['anim']==9 and u['mine_model']==1 and u['model']==1]
  frames=sorted(set(u['frame'] for u in animated))
  loads=sorted(set(u['load'] for u in rows))
  assert animated and len(frames)>1,dict(frames=frames,loads=loads,rows=rows[-3:])
  assert any(v>0 for v in loads),loads
  assert any('auto=' in t and int(re.search(r'auto=(\d+)',t)[1])>0 for t in snapshots),'No idle male assigned'
  assert all(u['goal']=='none' for text in snapshots for u in parse(text,'unit') if u['type']==480),'Idle women were reassigned'
  retry_before=int(re.search(r'retry=(\d+)',snapshots[-1])[1])
  assert 'stalled=1' in send(f"goldmine stall {soldier['unit']}")
  recovery=[]
  end=time.time()+10
  while time.time()<end and p.poll() is None:
   recovery.append(units());time.sleep(.4)
  retry_after=int(re.search(r'retry=(\d+)',recovery[-1])[1])
  recovered=[u for text in recovery for u in parse(text,'unit') if u['unit']==soldier['unit'] and u['anim']==9 and u['state']!=5000]
  assert retry_after>retry_before and recovered,dict(before=retry_before,after=retry_after,last=recovery[-1])
  quota={};transport_samples=[]
  existing={u['unit'] for u in parse(units(),'unit')}
  send(f"spawn 1 32 {site['x']+3} {site['y']+3} 17")
  time.sleep(1)
  new=[u for u in parse(units(),'unit') if u['unit'] not in existing and u['type']==32]
  assert len(new)==17,len(new)
  for u in new:assert 'ordered=1' in send(f"goldmine order {u['unit']} {site['site']}")
  for cap in ([12] if base else [12,16]):
   assert f'cap={cap}' in send(f'goldmine cap 1 {cap}')
   observed=[];end=time.time()+18
   while time.time()<end and p.poll() is None:
    observed.extend(s['workers'] for s in parse(send('goldmine sites'),'site') if s['site']==site['site'])
    if len(observed)%5==0:transport_samples.extend(u for u in parse(units(),'unit') if u['unit']==soldier['unit'])
    time.sleep(.15)
   quota[cap]=dict(max_workers=max(observed),samples=observed)
   assert max(observed)==cap,dict(expected=cap,observed=sorted(set(observed)))
  print('RECOVERY/QUOTA',game.name,retry_before,retry_after,{k:v['max_workers'] for k,v in quota.items()},flush=True)
  # The mineral bank must receive a delivery, beyond merely incrementing the carried load.
  final=send('goldmine status 1')
  bank=tuple(map(int,re.search(r'stock=(\d+),(\d+),(\d+)',final).groups()))
  assert any(v>start for v,start in zip(bank,(800,100,100))),bank
  # Also exercise stone with the same soldier, beside a discovered natural stone mine.
  stone=min((s for s in sites if s['res']==4),key=lambda s:(s['x']-origin['x'])**2+(s['y']-origin['y'])**2)
  old_ids={u['unit'] for u in parse(units(),'unit')}
  send(f"spawn 1 170 {stone['x']+3} {stone['y']+3} 1");time.sleep(.8)
  stone_worker=next(u for u in parse(units(),'unit') if u['type']==170 and u['unit'] not in old_ids)
  send(f"goldmine order {stone_worker['unit']} {stone['site']}")
  stone_samples=[];end=time.time()+12
  while time.time()<end:
   stone_samples.extend(u for u in parse(units(),'unit') if u['unit']==stone_worker['unit']);time.sleep(.4)
  assert any(u['anim']==9 and u['load']>0 for u in stone_samples),stone_samples[-2:]
  # A directed combat order must still damage a hostile unit after mining.
  enemies={u['unit'] for u in parse(send('goldmine status 2'),'unit')}
  pos=next(u for u in parse(units(),'unit') if u['unit']==stone_worker['unit'])
  send(f"spawn 2 32 {pos['x']+3} {pos['y']} 1");time.sleep(.5)
  target=next(u for u in parse(send('goldmine status 2'),'unit') if u['unit'] not in enemies)
  before_hp=float(target['hp'])
  # The upstream random-map harness allies its idle human with every AI; explicitly enter war for this test.
  send(f"wave 1 2 1 {pos['x']} {pos['y']}")
  assert 'attack=1' in send(f"goldmine attack {stone_worker['unit']} {target['unit']}")
  combat=[];end=time.time()+10
  while time.time()<end:
   state=send('goldmine status 2');found=[u for u in parse(state,'unit') if u['unit']==target['unit']]
   combat.append(float(found[0]['hp']) if found else 0);time.sleep(.4)
  assert min(combat)<before_hp,dict(before=before_hp,hp=combat)
  print('STONE/DELIVERY/COMBAT',game.name,bank,min(combat),flush=True)
  final=send('goldmine status 1')
  send('quit');p.wait(timeout=20)
  assert p.returncode==0,p.returncode
  assert hashlib.sha256(save.read_bytes()).hexdigest()==before,'Saved game was changed'
  text=log.read_text(encoding='utf8',errors='replace')
  checks=re.search(r'# spec: (\d+) checks against the exe, all hold',text);assert checks,'Native checks missing'
  report=dict(game=game.name,exit_code=p.returncode,dll_sha256=hashlib.sha256((game/'ageofai.dll').read_bytes()).hexdigest(),native_checks=int(checks[1]),frames_while_mining=frames,observed_loads=loads,quota=quota,recovery_retries=[retry_before,retry_after],recovery_samples=recovery,transport_samples=transport_samples,stone_samples=stone_samples,bank_after_delivery=bank,combat_target_hp_before=before_hp,combat_target_hp_samples=combat,snapshots=snapshots,replies=replies,save_unchanged=hashlib.sha256(save.read_bytes()).hexdigest()==before)
  Path('outputs/New-horizons-mining-native-'+('ee' if base else 'aoc')+'.json').write_text(json.dumps(report,indent=2),encoding='utf8')
  print('PASS',game.name,'frames',frames,'loads',loads,flush=True)
  return report
 finally:
  (folder/'last-replies.json').write_text(json.dumps(replies,indent=2),encoding='utf8')
  if p.poll() is None:p.terminate();p.wait(timeout=10)
if __name__=='__main__':
 run(True);run(False)
