from pathlib import Path
import sys,re,struct,json
sys.path.insert(0,str(Path('work/python-libs').resolve()))
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32
from unicorn.x86_const import *
source=Path('work/ageofai-update-772db66/dll/game/api/gold_mining.c').read_text()
body=source.split('const uint8_t code[] = {',1)[1].split('};',1)[0]
code=bytes(int(h,16) for h in re.findall(r'0x([0-9a-fA-F]{2})',body))
u=Uc(UC_ARCH_X86,UC_MODE_32)
for base,size in [(0x100000,0x1000),(0x200000,0x1000),(0x300000,0x1000),(0x400000,0x1000),(0x500000,0x1000),(0x620000,0x10000)]:u.mem_map(base,size)
u.mem_write(0x100000,code);u.mem_write(0x200808,struct.pack('<I',0x300000));u.mem_write(0x300018,struct.pack('<I',0x400000))
cases=0
for cap in [6,7,12,16,20]:
 for resource in [2,3,4,5,6]:
  for diagonal in range(5):
   for straight in range(5):
    u.mem_write(0x400ae4,struct.pack('<I',cap));u.mem_write(0x500038,struct.pack('<I',resource))
    for reg,value in [(UC_X86_REG_EAX,diagonal),(UC_X86_REG_ECX,straight),(UC_X86_REG_EDX,0x12345678),(UC_X86_REG_EBX,0x500000),(UC_X86_REG_EBP,0x200800),(UC_X86_REG_ESP,0x200700),(UC_X86_REG_EFLAGS,0x246)]:u.reg_write(reg,value)
    u.emu_start(0x100000,0x6237fc,count=100)
    expected=2*(straight+diagonal) if cap>=16 and 4<=resource<=6 else 2*straight+diagonal
    assert u.reg_read(UC_X86_REG_EAX)==expected,(cap,resource,diagonal,straight)
    assert struct.unpack('<I',u.mem_read(0x20080c,4))[0]==expected
    assert u.reg_read(UC_X86_REG_ESP)==0x200700
    assert u.reg_read(UC_X86_REG_EBP)==0x200800
    assert u.reg_read(UC_X86_REG_EDX)==0x12345678
    assert u.reg_read(UC_X86_REG_ECX)==straight
    assert u.reg_read(UC_X86_REG_EFLAGS)==0x246
    cases+=1
report=dict(passed=True,cases=cases,code_hex=code.hex(),registers_and_flags_preserved=True,normal_and_food_wood_paths_unchanged=True)
Path('outputs/Gold-mining-thunk-tests.json').write_text(json.dumps(report,indent=2),encoding='utf8')
print(json.dumps(report,indent=2))
