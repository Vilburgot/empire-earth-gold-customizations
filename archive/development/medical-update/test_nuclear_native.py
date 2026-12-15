from pathlib import Path
import json,time,re,ctypes,struct,sys
W=Path(__file__).resolve().parents[1];scope={'__file__':str(W/'work/new_horizons_validate_initiative.py')}
source=(W/'work/new_horizons_validate_initiative.py').read_text().split('reports=[]')[0].replace('start_epoch=0\\n','start_epoch=12\\n').replace('new-horizons-validation-','nuclear-native-').replace('22 if base else 23','26 if base else 27')
source=source[:source.index("for folder in")] + source[source.index("def rows("):]
exec(compile(source,scope['__file__'],'exec'),scope);Session=scope['Session'];rows=scope['rows'];reports=[]
baseline='--baseline' in sys.argv;cp_only='--cp-only' in sys.argv
for base,launcher_type in ([(False,749)] if cp_only else [(True,67),(False,67)]):
 game=scope['F']/('Empire Earth' if base else 'Empire Earth - The Art of Conquest');db=game/'Data/db/dbobjects.dat';original_db=db.read_bytes()
 if baseline:
  sys.path.insert(0,str(W/'work'));from prepare_medical_update import Table,dat_read
  dat_read.DATS=str(W/('work/ageofai-source/local/games/ee/dats' if base else 'work/dats-aoc'));table=Table('dbobjects',original_db)
  plan=json.loads((W/'outputs/new-horizons-2.5'/('prepared-ee' if base else 'prepared-aoc')/'plan.json').read_text())
  for row in plan['nuclear']:table.by(row['unit']).set(**row['before'])
  db.write_bytes(table.bytes())
 s=Session(base)
 try:
  def units(p=1):return rows(s.send(f'newh list {p}'))
  def spawn(t,x,y,p=1):
   old={u['unit'] for u in units(p)};s.send(f'spawn {p} {t} {x} {y} 1');s.send('resume');s.wait(lambda:any(u['unit'] not in old and u['type']==t for u in units(p)),8);s.send('pause');return next(u for u in units(p) if u['unit'] not in old and u['type']==t)
  man=next(u for u in units() if u['type']==32);x,y=man['x']-15,man['y']-12
  launcher=spawn(launcher_type,x,y);target=spawn(37,x+27,y+5,2);inside=spawn(37,x+32,y+5,2);outside=spawn(37,x+37,y+5,2)
  cargo=spawn(750,x+2,y+2) if launcher_type==749 else None
  scout=spawn(32,x+24,y+5);s.send(f'goldmine initiative {scout["unit"]} 0')
  before={u['unit']:u for u in units(2)};reply=s.send(f'goldmine attack {launcher["unit"]} {target["unit"]}');print('ATTACK',base,reply,flush=True)
  assert 'attack=1' in reply
  # Invoke the original weapon-launch routine while paused. The generic infantry attack test
  # goal does not drive missile bases; this launches their actual projectile and native flight.
  ns={'__file__':str(W/'work/test_citizen_voices_native.py')};exec((W/'work/test_citizen_voices_native.py').read_text().split('def run(base):')[0],ns)
  k=ns['k'];h=k.OpenProcess(0x43a,False,s.proc.pid);assert h
  def read(addr,n):
   b=ctypes.create_string_buffer(n);assert k.ReadProcessMemory(h,addr,b,n,None);return b.raw
  def integer(addr):return struct.unpack('<I',read(addr,4))[0]
  def pointer(p,serial):
   pl=integer((0x918374 if base else 0x930db4)+4*p);u=integer(pl+0x450)
   for _ in range(5000):
    if not u:break
    if integer(u+0x24)==serial:return u
    u=integer(u+0xc)
   raise AssertionError(serial)
  lp=pointer(1,launcher['unit']);tp=pointer(2,target['unit']);mem=k.VirtualAllocEx(h,None,4096,0x3000,0x40);assert mem
  data=struct.pack('<3f',target['x']+.5,target['y']+.5,0.0);b=ctypes.create_string_buffer(data);assert k.WriteProcessMemory(h,mem+2048,b,len(data),None)
  cp=pointer(1,cargo['unit']) if cargo else 0
  asm='pushad;'+(f'push {cp};' if not base else '')+f'push {mem+2048};push {tp};push {lp};mov ecx,[{lp+0x2c}];call {0x62028b if base else 0x6340a7};'
  if cp:asm+=f'push 10003;mov ecx,{cp};call 0x5fdfa5;push {cp};mov ecx,[{cp+0x2c}];mov eax,[ecx];call [eax+0x74];'
  asm+='popad;xor eax,eax;ret 4'
  code=bytes(ns['keystone'].Ks(ns['keystone'].KS_ARCH_X86,ns['keystone'].KS_MODE_32).asm(asm,addr=mem)[0]);b=ctypes.create_string_buffer(code);assert k.WriteProcessMemory(h,mem,b,len(code),None)
  thread=k.CreateRemoteThread(h,None,0,mem,None,0,None);assert thread;assert k.WaitForSingleObject(thread,10000)==0
  rc=ctypes.c_uint32();assert k.GetExitCodeThread(thread,ctypes.byref(rc)) and rc.value==0,rc.value;k.CloseHandle(thread);k.VirtualFreeEx(h,mem,0,0x8000);k.CloseHandle(h)
  s.send('resume');start=time.time();seen=[]
  while time.time()-start<30:
   allunits=units();missiles=[u for u in allunits if u['type'] in [225,750]]
   if missiles:seen.append(dict(status=s.send('status'),missiles=missiles,info=s.send(f'newh info {missiles[0]["unit"]}')))
   current={u['unit']:u for u in units(2)}
   if current.get(target['unit'],{}).get('hp',0)<=0:break
   time.sleep(.10)
  s.send('pause');after={u['unit']:u for u in units(2)}
  result=dict(game='ee' if base else 'aoc',baseline=baseline,launcher_type=launcher_type,launcher=s.send(f'newh info {launcher["unit"]}'),targets=[dict(distance=d,before=before[u['unit']],after=after.get(u['unit'])) for d,u in [(0,target),(5,inside),(10,outside)]],missile_observations=seen)
  assert seen and after.get(outside['unit'],{}).get('hp')==before[outside['unit']]['hp'],result
  if not baseline:assert after.get(inside['unit'],{}).get('hp',0)<before[inside['unit']]['hp'],result
  else:assert after.get(inside['unit'],{}).get('hp')==before[inside['unit']]['hp'],result
  print('PASS',result['game'],launcher_type,'baseline',baseline,'inside5',after.get(inside['unit']),flush=True);reports.append(result)
 finally:
  s.close()
  if baseline:db.write_bytes(original_db)
name='nuclear-'+('cp-' if cp_only else '')+('baseline' if baseline else 'native')+'.json'
(W/'outputs/new-horizons-2.5'/name).write_text(json.dumps(reports,indent=2))
