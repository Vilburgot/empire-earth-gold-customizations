from pathlib import Path
import ctypes,struct,json,sys,time
sys.path.insert(0,str(Path('work/python-libs').resolve()));import keystone
base='--base' in sys.argv;pid=int(Path('work/update-base-test-pid.txt' if base else 'work/update-aoc-test-pid.txt').read_text());vector=0x8d1f7c if base else 0x8e867c;old=965 if base else 1087;load=0x4d49a6 if base else 0x4da7e6
k=ctypes.WinDLL('kernel32',use_last_error=True)
for name,args,ret in [('OpenProcess',[ctypes.c_uint32,ctypes.c_bool,ctypes.c_uint32],ctypes.c_void_p),('ReadProcessMemory',[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_size_t,ctypes.POINTER(ctypes.c_size_t)],ctypes.c_bool),('VirtualAllocEx',[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_size_t,ctypes.c_uint32,ctypes.c_uint32],ctypes.c_void_p),('WriteProcessMemory',[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_size_t,ctypes.POINTER(ctypes.c_size_t)],ctypes.c_bool),('CreateRemoteThread',[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_uint32,ctypes.c_void_p],ctypes.c_void_p),('WaitForSingleObject',[ctypes.c_void_p,ctypes.c_uint32],ctypes.c_uint32),('GetExitCodeThread',[ctypes.c_void_p,ctypes.POINTER(ctypes.c_uint32)],ctypes.c_bool),('VirtualFreeEx',[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_size_t,ctypes.c_uint32],ctypes.c_bool),('CloseHandle',[ctypes.c_void_p],ctypes.c_bool)]:
 fn=getattr(k,name);fn.argtypes=args;fn.restype=ret
h=k.OpenProcess(0x43a,False,pid);assert h,ctypes.get_last_error()
def read(a,n):
 b=ctypes.create_string_buffer(n);got=ctypes.c_size_t();assert k.ReadProcessMemory(h,a,b,n,ctypes.byref(got));return b.raw
begin=end=0
for attempt in range(80):
 begin,end=struct.unpack('<II',read(vector,8))
 if (end-begin)//4==old+140:break
 time.sleep(.25)
assert (end-begin)//4==old+140
time.sleep(4)
pointers=struct.unpack('<140I',read(begin+old*4,560));assert all(pointers)
# Invoke the engine's own thread-safe LoadMedia method for the new sound objects; no playback or volume changes.
address=k.VirtualAllocEx(h,None,4096,0x3000,0x40);assert address
ks=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);code=bytes(ks.asm('pushad;'+''.join(f'mov ecx,{p};call {load};' for p in pointers)+'popad;xor eax,eax;ret 4',addr=address)[0]);assert len(code)<4096
buf=ctypes.create_string_buffer(code);assert k.WriteProcessMemory(h,address,buf,len(code),None);thread=k.CreateRemoteThread(h,None,0,address,None,0,None);assert thread
wait=k.WaitForSingleObject(thread,45000);assert wait==0,wait;exitcode=ctypes.c_uint32();assert k.GetExitCodeThread(thread,ctypes.byref(exitcode));assert exitcode.value==0,hex(exitcode.value)
samples=[struct.unpack('<I',read(p+24,4))[0] for p in pointers];uses=[struct.unpack('<I',read(p+40,4))[0] for p in pointers];assert len(set(samples))==140 and all(x not in [0,0xffffffff] for x in samples);assert all(x==1 for x in uses)
# Verify the actual native Staff Car table and the per-type improvement implementation.
type_table=0x9418a0 if base else 0x9636ac
type_ptr=struct.unpack('<I',read(type_table+397*4,4))[0];assert type_ptr
base_speed=struct.unpack('<f',read(type_ptr+(0x430 if base else 0x134),4))[0]
upgrade=struct.unpack('<I',read(type_ptr+(0x410 if base else 0x114),4))[0];assert upgrade
max_levels=struct.unpack('<I',read(upgrade+0x84,4))[0];assert max_levels==3
step=struct.unpack('<f',read(upgrade+4+14*8+4,4))[0]
ctor=0x627765 if base else 0x63b6ae;change=0x62792b if base else 0x63b87a;dtor=0x6277dc if base else 0x63b729
# The isolated test stats live only in this temporary allocation and never become a player's unit.
stats=address+0x800;result=address+0x400
assembly=f'pushad;push {type_ptr};mov ecx,{stats};call {ctor};'
for level in range(4):
 if level:assembly+=f'push 1;push 14;mov ecx,{stats};call {change};'
 assembly+=f'mov eax,[{stats+0xac}];mov [{result+level*4}],eax;'
# No destructor is called from the test thread: the private stats are discarded with this test process.
assembly+='popad;xor eax,eax;ret 4'
code=bytes(ks.asm(assembly,addr=address)[0]);buf=ctypes.create_string_buffer(code);assert k.WriteProcessMemory(h,address,buf,len(code),None)
thread2=k.CreateRemoteThread(h,None,0,address,None,0,None);assert thread2
assert k.WaitForSingleObject(thread2,30000)==0;ec=ctypes.c_uint32();assert k.GetExitCodeThread(thread2,ctypes.byref(ec)) and ec.value==0,hex(ec.value)
speeds=struct.unpack('<4f',read(result,16));display=[round(v*20) for v in speeds];assert display==[18,19,20,21],speeds
k.CloseHandle(thread2)
print('Native Staff Car speeds',display,'upgrade step',step,'maximum',max_levels)

r=dict(game='Empire Earth' if base else 'Art of Conquest',pid=pid,loaded_sound_records=old+140,new_sound_objects=140,unique_loaded_samples=len(set(samples)),all_wav_files_loaded_by_native_engine=True,staff_car_display_speeds=display,staff_car_max_improvements=max_levels,staff_car_internal_speeds=speeds)
Path('outputs/validacao-update-0.3/'+('Carregamento-base.json' if base else 'Carregamento-AoC.json')).write_text(json.dumps(r,indent=2),encoding='utf8');print(r)
k.VirtualFreeEx(h,address,0,0x8000);k.CloseHandle(thread);k.CloseHandle(h)
