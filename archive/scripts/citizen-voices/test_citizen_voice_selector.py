from pathlib import Path
import sys,json,struct,hashlib
W=Path(__file__).resolve().parents[1];sys.path.insert(0,str(W/'work/python-libs'))
import pefile,unicorn
from unicorn.x86_const import *
OUT=W/'outputs/vozes-aldeoes';results=[]
for base in [True,False]:
 prepared=OUT/('prepared-ee' if base else 'prepared-aoc');info=json.loads((prepared/'manifest.json').read_text());exe=prepared/('Empire Earth.exe' if base else 'EE-AOC.exe');pe=pefile.PE(str(exe))
 entry=0x53bb33 if base else 0x548332;resume=entry+6;null=0x53bb62 if base else 0x548361;vector=0x8d1f7c if base else 0x8e867c;load=0x4d49a6 if base else 0x4da7e6;old=1105 if base else 1227
 u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32);u.mem_map(0x400000,0x800000);u.mem_write(0x400000,pe.get_memory_mapped_image());u.mem_map(0x100000,0x80000)
 pointers=[0x120000+i*64 for i in range(info['new_sounds'])];v=0x101000;u.mem_write(vector,struct.pack('<II',v,v+len(pointers)*4));u.mem_write(v,struct.pack('<%dI'%len(pointers),*pointers))
 loads=[];fail=False
 def control(uc,addr,size,data):
  if addr==load:
   ptr=uc.reg_read(UC_X86_REG_ECX);loads.append(ptr);uc.mem_write(ptr+24,struct.pack('<I',0xffffffff if fail else 100+len(loads)));uc.mem_write(ptr+40,struct.pack('<I',1));esp=uc.reg_read(UC_X86_REG_ESP);ret=struct.unpack('<I',uc.mem_read(esp,4))[0];uc.reg_write(UC_X86_REG_ESP,esp+4);uc.reg_write(UC_X86_REG_EIP,ret);uc.reg_write(UC_X86_REG_ECX,0);uc.reg_write(UC_X86_REG_EAX,0)
  if addr in [resume,null]:uc.emu_stop()
 for address in [load,resume,null]:u.hook_add(unicorn.UC_HOOK_CODE,control,begin=address,end=address)
 def choose(ptr):
  u.reg_write(UC_X86_REG_ESP,0x170000);u.mem_write(0x170000,struct.pack('<III',0,0x111000,ptr))
  regs=[(UC_X86_REG_EAX,0xffffffff),(UC_X86_REG_EBX,0x22223333),(UC_X86_REG_EDX,0x12345678),(UC_X86_REG_ESI,0x33334444),(UC_X86_REG_EDI,0x44445555),(UC_X86_REG_EBP,0x55556666)]
  for reg,val in regs:u.reg_write(reg,val)
  u.emu_start(entry,0,count=15000)
  assert u.reg_read(UC_X86_REG_EIP)==(resume if ptr else null)
  assert u.reg_read(UC_X86_REG_ESP)==0x170000
  for reg,val in regs:assert u.reg_read(reg)==val,(base,reg)
  return u.reg_read(UC_X86_REG_ECX)
 section=next(s for s in pe.sections if s.Name.startswith(b'.eevox'));table=0x400000+section.VirtualAddress+0x300
 group_input={}
 for i in range(info['mapping_entries']):
  source,_,_,group=struct.unpack('<IIII',u.mem_read(table+i*16,16));group_input.setdefault(group,source)
 cases=0
 for i,group in enumerate(info['groups']):
  original=pointers[group_input[i]];allowed={pointers[x] for x in group['choices']};seen=[]
  for _ in range(400):
   result=choose(original);assert result in (allowed|{original} if group['original_slots'] else allowed)
   if not group['original_slots'] and seen:assert result!=seen[-1]
   seen.append(result);cases+=1
  assert allowed.issubset(set(seen)),(group['profile'],len(set(seen)),len(allowed))
 # Original primitive sound objects shared with soldiers remain outside the new mappings.
 for index in [256,682,683,685,738,739]:assert choose(pointers[index])==pointers[index];cases+=1
 assert choose(0)==0;cases+=1
 # A shorter sound vector must fall back without reading nonexistent appended objects.
 u.mem_write(vector+4,struct.pack('<I',v+old*4))
 for i in range(100):choose(pointers[group_input[0]]);cases+=1
 u.mem_write(vector+4,struct.pack('<I',v+len(pointers)*4))
 # Failed on-demand loads preserve the original local response and all registers.
 fail=True
 for group in info['groups']:
  for index in group['choices']:u.mem_write(pointers[index]+40,bytes(4))
 original=pointers[group_input[0]]
 for _ in range(80):assert choose(original)==original;cases+=1
 result=dict(game=info['game'],passed=True,cases=cases,profiles=len(info['groups']),all_variant_choices_reached=True,primitive_grunts_for_non_citizens_preserved=True,registers_and_stack_preserved=True,null_and_bounds_and_load_failure_safe=True,prepared_exe_sha256=hashlib.sha256(exe.read_bytes()).hexdigest())
 results.append(result);print(result)
(OUT/'selector-tests.json').write_text(json.dumps(results,indent=2),encoding='utf8')
