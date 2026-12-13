from pathlib import Path
import sys,struct,json
sys.path.insert(0,str(Path('work/python-libs').resolve()));import pefile,unicorn
from unicorn.x86_const import *
p=pefile.PE(r'C:\Games\GOG\Empire Earth Gold\Empire Earth - The Art of Conquest\EE-AOC.exe');m=json.loads(Path('work/elite-appearance.json').read_text())
for id in range(1,61):
 u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32);u.mem_map(0x400000,0x700000);u.mem_write(0x400000,p.get_memory_mapped_image());u.mem_map(0x100000,0x10000);u.reg_write(UC_X86_REG_EBP,0x108000);u.reg_write(UC_X86_REG_ESP,0x107000);u.mem_write(0x107fe4,struct.pack('<i',id));u.emu_start(m['helpers']['list_name'],0x67dea5,count=20)
 assert u.reg_read(UC_X86_REG_EAX)==(61 if id==36 else id)
 assert struct.unpack('<i',u.mem_read(0x107fe4,4))[0]==id
 flags=u.reg_read(UC_X86_REG_EFLAGS);assert bool(flags&1)==((61 if id==36 else id)<37)
print('60 label routing cases passed; saved selection IDs unchanged.')
