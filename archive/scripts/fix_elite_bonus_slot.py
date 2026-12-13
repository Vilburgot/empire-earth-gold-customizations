from pathlib import Path
import sys,struct,json,datetime,shutil
sys.path.insert(0,str(Path('work/python-libs').resolve()))
sys.path.insert(0,str(Path('work/ageofai-source/scripts/re').resolve()))
import pefile,keystone,capstone,dat_read
root=Path(r'C:\Games\GOG\Empire Earth Gold');game=root/'Empire Earth - The Art of Conquest';p=game/'EE-AOC.exe'
back=root/('backup-elite-slot-fix-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'));back.mkdir()
def keep(path):
 b=back/path.relative_to(root);b.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(path,b)
data=bytearray(p.read_bytes());pe=pefile.PE(data=bytes(data));assert not any(s.Name.startswith(b'.eud') for s in pe.sections)
align=lambda x,a:(x+a-1)//a*a
fa=pe.OPTIONAL_HEADER.FileAlignment;sa=pe.OPTIONAL_HEADER.SectionAlignment
rva=align(max(s.VirtualAddress+max(s.Misc_VirtualSize,s.SizeOfRawData) for s in pe.sections),sa)
raw=align(len(data),fa);va=pe.OPTIONAL_HEADER.ImageBase+rva;code=bytearray()
ks=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32)
def emit(source):
 while len(code)%16:code.append(0x90)
 address=va+len(code);encoded,_=ks.asm(source,addr=address);code.extend(encoded);return address
index=emit('''mov eax, [esp+4]; cmp eax, 36; jne regular; mov eax, 61; regular: sub eax, 38; imul eax, eax, 152; add eax, [ecx+8]; ret 4''')
copy=emit('''push ebx; push esi; push edi; mov ebx, ecx; mov eax, [esp+16]; mov edi, [esp+20]; push eax; push edi; xor eax,eax; mov ecx,38; rep stosd; pop edi; pop edx; mov eax,edx; cmp eax,36; jne regular; mov eax,61; regular: sub eax,38; cmp eax,24; jae failed; imul eax,eax,152; mov esi,[ebx+8]; add esi,eax; cmp [esi+104],edx; jne failed; mov ecx,38; rep movsd dword ptr es:[edi], dword ptr [esi]; mov eax,1; jmp done; failed: xor eax,eax; done: pop edi; pop esi; pop ebx; ret 8''')
name=emit('''push dword ptr [esp+8]; mov eax,[esp+8]; cmp eax,36; jne regular; mov eax,61; regular: mov ecx,[0x9318ec]; add eax,0x800c; push eax; call dword ptr [0x837198]; ret 8''')
slot=emit(f'''push eax; push ecx; push edx; push 36; mov ecx,0x92a310; call {index}; mov edx,[eax+108]; mov [ebp-0x170],edx; mov edx,[0x84bfcc]; mov [ebp-0x174],edx; pop edx; pop ecx; pop eax; mov ecx,[ebp-0x10]; mov eax,[ecx+0x522c]; jmp 0x681650''')
dispatch=emit('''cmp ebx,36; je 0x681eed; cmp ebx,37; jbe 0x681f01; cmp ebx,60; ja 0x681f01; jmp 0x681eed''')
def redirect(address,size,dest,expected):
 off=pe.get_offset_from_rva(address-0x400000)
 assert bytes(data[off:off+len(expected)//2])==bytes.fromhex(expected),(hex(address),data[off:off+size].hex())
 jump,_=ks.asm(f'jmp {dest}',addr=address);assert len(jump)==5 and size>=5
 data[off:off+size]=bytes(jump)+b'\x90'*(size-5)
redirect(0x683235,7,index,'8b44240483c0da')
redirect(0x6831d0,7,copy,'558bec518b4508')
redirect(0x6831b3,8,name,'ff7424088b442408')
redirect(0x681647,9,slot,'8b4df08b812c520000')
redirect(0x681ee3,8,dispatch,'83fb25761983fb3d')
for address,old,new in [(0x681641,24,23),(0x681d0b,61,60)]:
 off=pe.get_offset_from_rva(address-0x400000);assert data[off]==old;data[off]=new
header=pe.sections[-1].get_file_offset()+40
assert header+40<=min(s.PointerToRawData for s in pe.sections if s.PointerToRawData)
size=align(len(code),fa);image_size=align(rva+len(code),sa)
data[header:header+40]=struct.pack('<8sIIIIIIHHI',b'.eud\0\0\0\0',len(code),rva,size,raw,0,0,0,0,0x60000020)
struct.pack_into('<H',data,pe.FILE_HEADER.get_field_absolute_offset('NumberOfSections'),pe.FILE_HEADER.NumberOfSections+1)
struct.pack_into('<I',data,pe.OPTIONAL_HEADER.get_field_absolute_offset('SizeOfImage'),image_size)
struct.pack_into('<I',data,pe.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),0)
data.extend(b'\0'*(raw-len(data)));data.extend(code);data.extend(b'\0'*(raw+size-len(data)))
check=pefile.PE(data=bytes(data));assert check.FILE_HEADER.Characteristics&32;assert check.sections[-1].Name.startswith(b'.eud')
dat_read.DATS=str(Path('work/dats-aoc').resolve());power=game/'Data/db/dbcivpowers.dat';rows=dat_read.read(power,'dbcivpowers');assert rows[-1]['ID']==61
fields=dat_read.layout('dbcivpowers');record_size=sum(n for _,n,_ in fields);id_off=sum(n for k,n,t in fields[:next(i for i,f in enumerate(fields) if f[0]=='ID')])
pd=bytearray(power.read_bytes());struct.pack_into('<i',pd,4+(len(rows)-1)*record_size+id_off,36)
keep(p);keep(power);p.write_bytes(data);power.write_bytes(pd)
assert dat_read.read(power,'dbcivpowers')[-1]['ID']==36
cat=Path('outputs/Elite-Units-Department-catalogo.json');catalog=json.loads(cat.read_text());catalog['bonus']=36;cat.write_text(json.dumps(catalog,indent=2),encoding='utf8')
Path('work/elite-slot-fix.json').write_text(json.dumps(dict(backup=str(back),section_va=hex(va),bytes=len(code),index=hex(index),copy=hex(copy),name=hex(name),slot=hex(slot),dispatch=hex(dispatch)),indent=2),encoding='utf8')
print('Reserved attribute 36 registered as new power; native bonuses 38-60 preserved. Code',len(code),'bytes at',hex(va));print(back)
