from pathlib import Path
import ctypes,sys,os,subprocess,time,json,struct,re,hashlib
W=Path(__file__).resolve().parents[1];sys.path[:0]=[str(W/'work/python-libs'),str(W/'work/ageofai-update-772db66/scripts/test')]
import keystone,eectl
G=Path(r'C:\Games\GOG\Empire Earth Gold');OUT=W/'outputs/vozes-aldeoes'
k=ctypes.WinDLL('kernel32',use_last_error=True)
for name,args,ret in [('OpenProcess',[ctypes.c_uint32,ctypes.c_bool,ctypes.c_uint32],ctypes.c_void_p),('ReadProcessMemory',[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_size_t,ctypes.POINTER(ctypes.c_size_t)],ctypes.c_bool),('VirtualAllocEx',[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_size_t,ctypes.c_uint32,ctypes.c_uint32],ctypes.c_void_p),('WriteProcessMemory',[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_size_t,ctypes.POINTER(ctypes.c_size_t)],ctypes.c_bool),('CreateRemoteThread',[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_uint32,ctypes.c_void_p],ctypes.c_void_p),('WaitForSingleObject',[ctypes.c_void_p,ctypes.c_uint32],ctypes.c_uint32),('GetExitCodeThread',[ctypes.c_void_p,ctypes.POINTER(ctypes.c_uint32)],ctypes.c_bool),('VirtualFreeEx',[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_size_t,ctypes.c_uint32],ctypes.c_bool),('CloseHandle',[ctypes.c_void_p],ctypes.c_bool)]:
 f=getattr(k,name);f.argtypes=args;f.restype=ret
def run(base):
 game=G/('Empire Earth' if base else 'Empire Earth - The Art of Conquest');exe=game/('Empire Earth.exe' if base else 'EE-AOC.exe');slot=24 if base else 25;folder=W/'work'/('citizen-voice-native-ee' if base else 'citizen-voice-native-aoc');folder.mkdir(exist_ok=True)
 log=folder/'ageofai_log.csv'
 if log.exists():log.rename(folder/f'previous-{time.time_ns()}.csv')
 last_epoch=13 if base else 14
 ini=f'[autotest]\nheadless=1\nskip_intro=1\nrandom_map=Continental\nmap_scale=small\ngame_mode=standard\nai_count=1\nstart_epoch=0\nend_epoch={last_epoch}\ncitizens=4\nunit_limit=4000\nseed=42\ngame_seed=42\nspeed=1\nquit_minutes=30\nturbo=0\ncontrol_pipe=1\n'
 (folder/'ageofai_autotest.ini').write_text(ini,encoding='ascii');save=sorted((game/'Data/Saved Games').glob('*.ees'))[0];before=hashlib.sha256(save.read_bytes()).hexdigest()
 eectl.PIPE=rf'\\.\pipe\eeaimod{slot}';env=dict(os.environ,EEAIMOD_SLOT=str(slot),EEAIMOD_SLOT_DIR=str(folder),EEAIMOD_HEADLESS='1')
 proc=subprocess.Popen(f'"{exe}" -loadgame "{save.name}"',cwd=str(game),env=env);h=None;memory=None
 def send(cmd):return eectl.send(cmd,connect_timeout=.3,reply_timeout=4)
 try:
  start=time.time();status=''
  while time.time()-start<60 and proc.poll() is None:
   status=send('status')
   if 'time_ms=' in status and int(re.search(r'time_ms=(\d+)',status)[1])>2000:break
   time.sleep(.4)
  assert 'time_ms=' in status and proc.poll() is None,(proc.poll(),status)
  send('pause');h=k.OpenProcess(0x43a,False,proc.pid);assert h
  def read(addr,n):
   b=ctypes.create_string_buffer(n);got=ctypes.c_size_t();assert k.ReadProcessMemory(h,addr,b,n,ctypes.byref(got)),(hex(addr),ctypes.get_last_error());assert got.value==n;return b.raw
  def integer(addr):return struct.unpack('<I',read(addr,4))[0]
  vector=0x8d1f7c if base else 0x8e867c;begin,end=struct.unpack('<II',read(vector,8));count=(end-begin)//4;expected=1185 if base else 1313;assert count==expected,count
  pointers=struct.unpack('<%dI'%count,read(begin,count*4));inverse={p:i for i,p in enumerate(pointers)}
  original_count=965 if base else 1087;new=pointers[original_count:];assert len(new)==(220 if base else 226)
  memory=k.VirtualAllocEx(h,None,4096,0x3000,0x40);assert memory
  load=0x4d49a6 if base else 0x4da7e6
  asm='pushad;'+''.join(f'mov ecx,{p};call {load};' for p in new)+'popad;xor eax,eax;ret 4';code=bytes(keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32).asm(asm,addr=memory)[0]);assert len(code)<4096
  buffer=ctypes.create_string_buffer(code);assert k.WriteProcessMemory(h,memory,buffer,len(code),None);thread=k.CreateRemoteThread(h,None,0,memory,None,0,None);assert thread
  assert k.WaitForSingleObject(thread,45000)==0;rc=ctypes.c_uint32();assert k.GetExitCodeThread(thread,ctypes.byref(rc)) and rc.value==0,rc.value;k.CloseHandle(thread)
  samples=[integer(p+24) for p in new];assert len(set(samples))==(220 if base else 226) and all(v not in [0,0xffffffff] for v in samples)
  pl=integer((0x918374 if base else 0x930db4)+4)
  def citizen_stats():
   unit=integer(pl+0x450);found={};steps=0
   while unit and steps<1000:
    td=integer(unit+0x2c);type_id=integer(td+(0x4b8 if base else 0x1bc))
    if type_id in [32,480]:found[type_id]=integer(unit+0x34)
    unit=integer(unit+0xc);steps+=1
   assert set(found)=={32,480},found
   return {str(t):[inverse.get(integer(st+0x74+j*4),-1) for j in range(4)] for t,st in found.items()}
  epochs=[]
  for epoch in range(last_epoch+1):
   voices=citizen_stats();epochs.append(dict(epoch=epoch,sound_ids=voices))
   if epoch==0:
    assert all(i>=1105 if base else i>=1227 for ids in voices.values() for i in ids),voices
   if epoch<last_epoch:
    reply=send('epochup 1');assert '->' in reply,reply
  media=json.loads((OUT/('prepared-ee' if base else 'prepared-aoc')/'manifest.json').read_text())
  source_groups={}
  for p in json.loads((W/'outputs/vozes-ee/Plano-de-falas.json').read_text()):
   for i in p['original_sound_ids']:source_groups[i]=p['profile']
  for p in ['dc0','nc0','dc4','nc4']:
   for i in media['new_indices'][p]:source_groups[i]=p
  source_groups.update({i:'dc4' for i in [1307,1308,1309]});source_groups.update({i:'nc4' for i in [1310,1311,1312]})
  for e in epochs:
   e['profiles']={t:[source_groups.get(i,'UNMAPPED') for i in ids] for t,ids in e['sound_ids'].items()}
   assert all(v!='UNMAPPED' for values in e['profiles'].values() for v in values),e
  send('quit');proc.wait(timeout=20);assert proc.returncode==0
  text=log.read_text(encoding='utf8',errors='replace');checks=re.search(r'# spec: (\d+) checks against the exe, all hold',text);assert checks
  assert hashlib.sha256(save.read_bytes()).hexdigest()==before
  result=dict(game=game.name,passed=True,sound_records=count,complete_generated_voice_set_loaded=len(new),distinct_samples=len(set(samples)),new_expansion_clips=80,all_epochs_covered=True,epochs=epochs,native_checks=int(checks[1]),exit_code=proc.returncode,save_unchanged=True,playback_performed=False,system_volume_changed=False,exe_sha256=hashlib.sha256(exe.read_bytes()).hexdigest())
  (OUT/('native-ee.json' if base else 'native-aoc.json')).write_text(json.dumps(result,indent=2),encoding='utf8');print(json.dumps(result),flush=True)
 finally:
  if h:
   if memory and proc.poll() is None:k.VirtualFreeEx(h,memory,0,0x8000)
   k.CloseHandle(h)
  if proc.poll() is None:proc.terminate();proc.wait(timeout=10)
if __name__=='__main__':run(True);run(False)
