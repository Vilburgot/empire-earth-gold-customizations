from pathlib import Path
import sys,struct,datetime,shutil,json
sys.path.insert(0,str(Path('work/python-libs').resolve()));import pefile,keystone,unicorn
from unicorn.x86_const import *
root=Path(r'C:\Games\GOG\Empire Earth Gold');p=root/'Empire Earth - The Art of Conquest/EE-AOC.exe';d=bytearray(p.read_bytes());pe=pefile.PE(data=bytes(d));s=pe.sections[-1];ks=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);pos=(s.Misc_VirtualSize+15)//16*16;va=0x400000+s.VirtualAddress+pos
# Use the native special-power display path: it clears the prefix after the row is parsed.
code=bytes(ks.asm('cmp dword ptr [ebp-0x18],36; je 0x67d983; cmp dword ptr [ebp-0x18],38; jb 0x67d991; jmp 0x67d983',addr=va)[0]);assert pos+len(code)<=s.SizeOfRawData
at=pe.get_offset_from_rva(0x67d97d-0x400000);assert d[at:at+6]==bytes.fromhex('837de826720e');d[at:at+6]=bytes(ks.asm(f'jmp {va}',addr=0x67d97d)[0])+b'\x90';d[s.PointerToRawData+pos:s.PointerToRawData+pos+len(code)]=code;struct.pack_into('<I',d,s.get_field_absolute_offset('Misc_VirtualSize'),pos+len(code))
# Restore the original, nonempty serialized percent field. Native rendering now hides it for bonus36.
at=pe.get_offset_from_rva(0x67df00-0x400000);assert d[at]==0xe9;d[at:at+6]=bytes.fromhex('ff357c539600')
check=pefile.PE(data=bytes(d));mapped=check.get_memory_mapped_image()
for id in range(1,61):
 u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32);u.mem_map(0x400000,0x700000);u.mem_write(0x400000,mapped);u.mem_map(0x100000,0x10000);u.reg_write(UC_X86_REG_EBP,0x108000);u.mem_write(0x107fe8,struct.pack('<I',id));stops=[]
 def stop(uc,a,z,x):
  if a in [0x67d983,0x67d991]:stops.append(a);uc.emu_stop()
 u.hook_add(unicorn.UC_HOOK_CODE,stop);u.emu_start(0x67d97d,0,count=20);assert stops==[0x67d983 if id==36 or id>=38 else 0x67d991]
 assert struct.unpack('<I',u.mem_read(0x107fe8,4))[0]==id
back=root/('backup-elite-name-spacing-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'));back.mkdir();shutil.copy2(p,back/p.name);p.write_bytes(d);assert p.read_bytes()==d
assert check.FILE_HEADER.Characteristics&32
Path('outputs/Elite-Units-Department-nome.json').write_text(json.dumps(dict(backup=str(back),display_name='Elite Units Department',render_hook=hex(va),tested_ids=60,serialization='native'),indent=2),encoding='utf8');print('Applied native prefix suppression for bonus36. 60 routing tests passed. Backup:',back)
