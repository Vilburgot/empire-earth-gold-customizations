from pathlib import Path
import sys,struct,json,datetime,shutil
sys.path.insert(0,str(Path('work/python-libs').resolve()));import pefile,keystone,unicorn
from unicorn.x86_const import *
root=Path(r'C:\Games\GOG\Empire Earth Gold');p=root/'Empire Earth - The Art of Conquest/EE-AOC.exe';d=bytearray(p.read_bytes());pe=pefile.PE(data=bytes(d));s=pe.sections[-1];assert s.Name.startswith(b'.eud');assert s.PointerToRawData+s.SizeOfRawData==len(d)
va=0x400000+s.VirtualAddress+0x200;ks=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32)
source='''cmp dword ptr [esp+4],6901; jne original; push eax; push edx; push ebx; mov eax,[ecx+0x450]; mov edx,65536; scan: test eax,eax; jz allow; mov ebx,[eax+0x2c]; test ebx,ebx; jz next_unit; cmp dword ptr [ebx+0x1bc],753; je deny; next_unit: mov eax,[eax+0xc]; dec edx; jnz scan; deny: pop ebx; pop edx; pop eax; xor eax,eax; ret 24; allow: pop ebx; pop edx; pop eax; original: push ebp; mov ebp,esp; push ebx; push esi; push edi; jmp 0x563a2b'''
code=bytes(ks.asm(source,addr=va)[0]);off=pe.get_offset_from_rva(0x563a25-0x400000);assert d[off:off+6]==bytes.fromhex('558bec535657');d[off:off+6]=bytes(ks.asm(f'jmp {va}',addr=0x563a25)[0])+b'\x90';d.extend(b'\0'*512);d[s.PointerToRawData+0x200:s.PointerToRawData+0x200+len(code)]=code
struct.pack_into('<I',d,s.get_field_absolute_offset('SizeOfRawData'),1024);struct.pack_into('<I',d,s.get_field_absolute_offset('Misc_VirtualSize'),0x200+len(code));struct.pack_into('<I',d,pe.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),0)
image=pefile.PE(data=bytes(d)).get_memory_mapped_image()
cases=[('no headquarters',6901,[],True),('headquarters foundation',6901,[753],False),('other buildings',6901,[63,516,801],True),('headquarters among others',6901,[32,63,753,480],False),('other technology',10075,[753],True),('headquarters removed',6901,[32,63],True)]
for name,tech,types,allowed in cases:
 u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32);u.mem_map(0x400000,0x700000);u.mem_write(0x400000,image);u.mem_map(0x100000,0x30000)
 pl=0x101000;stack=0x120000;sentinel=0x110000;u.reg_write(UC_X86_REG_ECX,pl);u.reg_write(UC_X86_REG_ESP,stack);u.reg_write(UC_X86_REG_EBX,0x1234);u.reg_write(UC_X86_REG_ESI,0x2345);u.reg_write(UC_X86_REG_EDI,0x3456);u.reg_write(UC_X86_REG_EBP,0x4567);u.mem_write(stack,struct.pack('<7I',sentinel,tech,32,1,1,3,0));u.mem_write(pl+0x450,struct.pack('<I',0x103000 if types else 0))
 for i,t in enumerate(types):
  unit=0x103000+i*0x100;td=0x108000+i*0x400;u.mem_write(unit+12,struct.pack('<I',unit+0x100 if i+1<len(types) else 0));u.mem_write(unit+44,struct.pack('<I',td));u.mem_write(td+0x1bc,struct.pack('<I',t))
 stops=[]
 def stop(uc,a,size,data):
  if a in [0x563a2b,sentinel]:stops.append(a);uc.emu_stop()
 u.hook_add(unicorn.UC_HOOK_CODE,stop);u.emu_start(0x563a25,0,count=500)
 assert stops==([0x563a2b] if allowed else [sentinel]),(name,stops)
 if not allowed:assert u.reg_read(UC_X86_REG_EAX)==0 and u.reg_read(UC_X86_REG_ESP)==stack+28
 assert u.reg_read(UC_X86_REG_ECX)==pl and u.reg_read(UC_X86_REG_EBX)==0x1234 and u.reg_read(UC_X86_REG_ESI)==0x2345 and u.reg_read(UC_X86_REG_EDI)==0x3456
 print('PASS',name)
back=root/('backup-elite-single-hq-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'));back.mkdir();shutil.copy2(p,back/p.name);p.write_bytes(d);assert p.read_bytes()==d
Path('outputs/Elite-Units-Department-sede-unica.json').write_text(json.dumps(dict(backup=str(back),per_player_limit=1,counts_foundations=True,rebuild_after_loss=True,building_id=753,technology_id=6901,hook=hex(va),tested_cases=[c[0] for c in cases]),indent=2),encoding='utf8');print('Installed:',back)
