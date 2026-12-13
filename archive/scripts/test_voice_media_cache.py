from pathlib import Path
import sys,struct,json
sys.path.insert(0,str(Path('work/python-libs').resolve()));import pefile,unicorn
from unicorn.x86_const import *
root=Path(r'C:\Games\GOG\Empire Earth Gold');plan=json.loads(Path('outputs/vozes-ee/Plano-de-falas.json').read_text())
for base in [False,True]:
 p=root/('Empire Earth/Empire Earth.exe' if base else 'Empire Earth - The Art of Conquest/EE-AOC.exe');pe=pefile.PE(str(p));mapped=pe.get_memory_mapped_image();oldn=965 if base else 1087;entry=0x53bb33 if base else 0x548332;end=entry+6;null=0x53bb62 if base else 0x548361;vec=0x8d1f7c if base else 0x8e867c;load=0x4d49a6 if base else 0x4da7e6
 for scenario in ['mapped','load-failed','unmapped','null']:
  u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32);u.mem_map(0x400000,0x800000);u.mem_write(0x400000,mapped);u.mem_map(0x100000,0x40000);v=0x101000;ptrs=[0x110000+i*32 for i in range(oldn+140)];u.mem_write(vec,struct.pack('<II',v,v+len(ptrs)*4));u.mem_write(v,struct.pack('<%di'%len(ptrs),*ptrs));old=plan[0]['original_sound_ids'][0];orig=ptrs[old] if scenario not in ['unmapped','null'] else ptrs[0] if scenario=='unmapped' else 0;loads=[];seen=[]
  def hook(uc,a,z,x):
   if a==load:
    obj=uc.reg_read(UC_X86_REG_ECX);loads.append(obj);uc.mem_write(obj+24,struct.pack('<I',0xffffffff if scenario=='load-failed' else 100+len(loads)));uc.mem_write(obj+40,struct.pack('<I',1));esp=uc.reg_read(UC_X86_REG_ESP);ret=struct.unpack('<I',uc.mem_read(esp,4))[0];uc.reg_write(UC_X86_REG_ESP,esp+4);uc.reg_write(UC_X86_REG_EIP,ret);uc.reg_write(UC_X86_REG_ECX,0);uc.reg_write(UC_X86_REG_EAX,9 if scenario=='load-failed' else 0)
   if a in [end,null]:uc.emu_stop()
  u.hook_add(unicorn.UC_HOOK_CODE,hook)
  for _ in range(40):
   u.reg_write(UC_X86_REG_ESP,0x130000);u.mem_write(0x130000,struct.pack('<III',0,0x120000,orig));u.reg_write(UC_X86_REG_EAX,0xffffffff);u.emu_start(entry,0,count=12000);res=u.reg_read(UC_X86_REG_ECX);assert u.reg_read(UC_X86_REG_EAX)==0xffffffff
   if scenario=='mapped':assert res in [orig]+ptrs[oldn:oldn+5];seen.append(res)
   else:assert res==orig
  if scenario=='mapped':assert len(set(seen))==6 and len(loads)==5
  if scenario=='load-failed':assert len(loads)==5
  print('PASS',base,scenario,'loads',len(loads))
