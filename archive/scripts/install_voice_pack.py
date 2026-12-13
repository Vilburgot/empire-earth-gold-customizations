from pathlib import Path
import sys,json,struct,datetime,shutil,math,wave
sys.path.insert(0,str(Path('work/python-libs').resolve()));import pefile,keystone,unicorn
from unicorn.x86_const import *
ROOT=Path(r'C:\Games\GOG\Empire Earth Gold');GAME=ROOT/'Empire Earth - The Art of Conquest';OUT=Path('outputs/vozes-ee');PLAN=json.loads((OUT/'Plano-de-falas.json').read_text());SOURCE=Path('work/db-aoc/db/dbsounds.dat');raw=SOURCE.read_bytes();records=[];pos=4
for _ in range(struct.unpack_from('<I',raw)[0]):
 start=pos;n=struct.unpack_from('<I',raw,pos)[0];pos+=4+n+100+32;records.append(raw[start:pos])
assert pos==len(raw);sounds=json.loads(Path('work/sounds-aoc-rows.json').read_text());mapping=[];newrecords=[];copies=[]
for group,p in enumerate(PLAN):
 first=len(records)+len(newrecords);assert p['original_sound_ids'];template=sounds[p['original_sound_ids'][0]]
 for i,line in enumerate(p['lines']):
  source=Path(line['path']);assert source.exists() or '--test' in sys.argv,source
  with wave.open(str(source) if source.exists() else str(Path(PLAN[0]['lines'][0]['path']))) as w:assert w.getnchannels()==1 and w.getframerate()==22050 and w.getsampwidth()==1 and .3<w.getnframes()/22050<8
  new_id=len(records)+len(newrecords);name=f'EEVOX {p["profile"]} {i+1}'.encode();path=f'sounds\\eevox\\{p["profile"]}-{i+1}.wav'.encode();values=list(template['values']);values[0]=max(s['values'][0] for s in sounds)+len(newrecords)+1;values[1]=new_id
  newrecords.append(struct.pack('<I',len(path))+path+name+b'\0'*(100-len(name))+struct.pack('<8i',*values));copies.append((source,GAME/'Data'/path.decode().replace('\\','/')))
 for old in p['original_sound_ids']:mapping.append((old,first,group))
assert len({r[0] for r in mapping})==len(mapping)
exe=GAME/'EE-AOC.exe';data=bytearray(exe.read_bytes());pe=pefile.PE(data=bytes(data));assert not any(s.Name.startswith(b'.eevox') for s in pe.sections)
align=lambda x,a:(x+a-1)//a*a;rva=align(max(s.VirtualAddress+max(s.Misc_VirtualSize,s.SizeOfRawData) for s in pe.sections),pe.OPTIONAL_HEADER.SectionAlignment);va=0x400000+rva;raw_offset=align(len(data),pe.OPTIONAL_HEADER.FileAlignment);state=va+0x180;last=va+0x184;table=va+0x300
asm=f'''mov ecx,[esp+8]; test ecx,ecx; jz 0x548361; push eax; push edx; push esi; push edi; push ebx; mov ebx,ecx; mov esi,[0x8e867c]; test esi,esi; jz done; mov edi,{table}; search: mov edx,[edi]; cmp edx,-1; je done; mov eax,[esi+edx*4]; cmp eax,ebx; je matched; add edi,12; jmp search; matched: mov eax,[{state}]; imul eax,eax,1664525; add eax,1013904223; mov [{state}],eax; shr eax,16; xor edx,edx; mov ecx,7; div ecx; mov eax,[edi+8]; cmp [{last}+eax*4],edx; jne fresh; inc edx; cmp edx,7; jb fresh; xor edx,edx; fresh: mov [{last}+eax*4],edx; cmp edx,2; jb original; sub edx,2; add edx,[edi+4]; lea eax,[esi+edx*4]; cmp eax,[0x8e8680]; jae original; mov ecx,[eax]; test ecx,ecx; jnz done; original: mov ecx,ebx; done: pop ebx; pop edi; pop esi; pop edx; pop eax; test ecx,ecx; jmp 0x548338'''
ks=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);code=bytes(ks.asm(asm,addr=va)[0]);assert len(code)<0x180
payload=bytearray(0x300);payload[:len(code)]=code;struct.pack_into('<I',payload,0x180,0xa51ee202);payload[0x184:0x184+len(PLAN)*4]=b'\xff'*(len(PLAN)*4)
for item in mapping:payload+=struct.pack('<3i',*item)
payload+=struct.pack('<3i',-1,0,0);size=align(len(payload),pe.OPTIONAL_HEADER.FileAlignment);header=pe.sections[-1].get_file_offset()+40;assert header+40<=min(s.PointerToRawData for s in pe.sections if s.PointerToRawData)
data[header:header+40]=struct.pack('<8sIIIIIIHHI',b'.eevox\0\0',len(payload),rva,size,raw_offset,0,0,0,0,0xe0000060);struct.pack_into('<H',data,pe.FILE_HEADER.get_field_absolute_offset('NumberOfSections'),pe.FILE_HEADER.NumberOfSections+1);struct.pack_into('<I',data,pe.OPTIONAL_HEADER.get_field_absolute_offset('SizeOfImage'),align(rva+len(payload),pe.OPTIONAL_HEADER.SectionAlignment));struct.pack_into('<I',data,pe.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),0)
off=pe.get_offset_from_rva(0x548332-0x400000);assert data[off:off+6]==bytes.fromhex('8b4c240885c9');data[off:off+6]=bytes(ks.asm(f'jmp {va}',addr=0x548332)[0])+b'\x90';data.extend(b'\0'*(raw_offset-len(data)));data+=payload+b'\0'*(size-len(payload));mapped=pefile.PE(data=bytes(data)).get_memory_mapped_image()
# Exercise actual machine code, including lookup bounds, register preservation, original responses and repeat avoidance.
for scenario in ['unmapped','mapped','null','missing-new-records']:
 u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32);u.mem_map(0x400000,0x800000);u.mem_write(0x400000,mapped);u.mem_map(0x100000,0x40000);vector=0x101000;u.mem_write(0x8e867c,struct.pack('<II',vector,vector+4*(len(records)+len(newrecords) if scenario!='missing-new-records' else len(records))))
 ptrs=[0x110000+i*32 for i in range(len(records)+len(newrecords))];u.mem_write(vector,struct.pack('<%dI'%len(ptrs),*ptrs));old,first,g=mapping[0];orig=ptrs[old] if scenario not in ['unmapped','null'] else ptrs[0] if scenario=='unmapped' else 0;seen=[];last_choice=None
 for _ in range(40):
  u.reg_write(UC_X86_REG_ESP,0x130000);u.mem_write(0x130000,struct.pack('<III',0,0x120000,orig));regs=[(UC_X86_REG_EAX,0xffffffff),(UC_X86_REG_EDX,0x7654),(UC_X86_REG_EBX,0x8765),(UC_X86_REG_ESI,0x9876),(UC_X86_REG_EDI,0xa987)]
  for reg,value in regs:u.reg_write(reg,value)
  stop=[]
  def halt(uc,a,z,x):
   if a in [0x548338,0x548361]:stop.append(a);uc.emu_stop()
  hook=u.hook_add(unicorn.UC_HOOK_CODE,halt);u.emu_start(0x548332,0,count=5000);u.hook_del(hook);result=u.reg_read(UC_X86_REG_ECX)
  assert stop==[0x548361 if scenario=='null' else 0x548338]
  for reg,value in regs:assert u.reg_read(reg)==value
  if scenario=='mapped':assert result in [orig]+ptrs[first:first+5];seen.append(result)
  else:assert result==orig
 if scenario=='mapped':assert len(set(seen))==6
 print('PASS',scenario)
if '--install' not in sys.argv:
 print('Validated; run with --install after review.');sys.exit()
import subprocess
assert subprocess.check_output(['powershell','-NoProfile','-Command',"@(Get-Process EE-AOC -ErrorAction SilentlyContinue).Count"],text=True).strip()=='0','Close the game before installation'
back=ROOT/('backup-ee-voice-pack-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'));back.mkdir();manifest=[]
def put(p,b):
 dest=back/p.relative_to(ROOT);exists=p.exists()
 if exists:dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
 p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b);manifest.append(dict(path=str(p),backup=str(dest),existed=exists))
for source,dest in copies:put(dest,source.read_bytes())
put(GAME/'Data/db/dbsounds.dat',struct.pack('<I',len(records)+len(newrecords))+b''.join(records+newrecords));put(exe,data)
(OUT/'Registro-instalacao-vozes.json').write_text(json.dumps(manifest,indent=2),encoding='utf8');(back/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf8');print('INSTALLED',len(copies),'new clips;',len(mapping),'native voice entries;',back)

