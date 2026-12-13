from pathlib import Path
import sys,struct,datetime,shutil,json
sys.path.insert(0,str(Path('work/python-libs').resolve()));import pefile,keystone
sys.path.insert(0,str(Path('work/ageofai-source/scripts/re').resolve()));import dat_read
dat_read.DATS=str(Path('work/dats-aoc').resolve());root=Path(r'C:\Games\GOG\Empire Earth Gold');game=root/'Empire Earth - The Art of Conquest';db=game/'Data/db'
back=root/('backup-elite-appearance-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'));back.mkdir();manifest=[]
def save(p,data):
 b=back/p.relative_to(root);b.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,b);p.write_bytes(data);manifest.append(dict(path=str(p),backup=str(b),existed=True))
p=game/'EE-AOC.exe';d=bytearray(p.read_bytes());pe=pefile.PE(data=bytes(d));s=pe.sections[-1];ks=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32)
# Repair the tooltip trampoline's continuation at the next complete instruction.
a=0xa7b110;c=bytes(ks.asm('mov eax,[ebp-8]; cmp eax,36; jne regular; mov eax,61; mov [ebp-8],eax; regular: cmp eax,37; jmp 0x64e747',addr=a)[0]);off=pe.get_offset_from_rva(a-0x400000);d[off:off+len(c)]=c
pos=max(s.Misc_VirtualSize,0x110+len(c));pos=(pos+15)//16*16
helpers={}
def emit(source):
 global pos
 va=0x400000+s.VirtualAddress+pos;raw=bytes(ks.asm(source,addr=va)[0]);assert pos+len(raw)<s.SizeOfRawData;d[s.PointerToRawData+pos:s.PointerToRawData+pos+len(raw)]=raw;pos+=len(raw);return va
def redirect(va,size,dest,expected):
 off=pe.get_offset_from_rva(va-0x400000);assert d[off:off+size]==bytes.fromhex(expected);raw=bytes(ks.asm(f'jmp {dest}',addr=va)[0]);d[off:off+size]=raw+b'\x90'*(size-5)
helpers['list_name']=emit('mov eax,[ebp-0x1c]; cmp eax,36; jne regular; mov eax,61; regular: cmp eax,37; jmp 0x67dea5')
# A private empty C string for the redundant percent prefix of this bonus only.
empty=0x400000+s.VirtualAddress+0x1f0;d[s.PointerToRawData+0x1f0]=0
helpers['list_prefix']=emit(f'cmp dword ptr [ebp-0x1c],36; jne regular; push {empty}; jmp 0x67df06; regular: push dword ptr [0x96537c]; jmp 0x67df06')
redirect(0x67de9f,6,helpers['list_name'],'8b45e483f825');redirect(0x67df00,6,helpers['list_prefix'],'ff357c539600')
struct.pack_into('<I',d,s.get_field_absolute_offset('Misc_VirtualSize'),max(pos,0x1f1));save(p,d)
# Change only presentation and spatial dimensions of the new object; retain production and gameplay data.
def fields(name):
 out={};seen={};pos=0
 for k,n,t in dat_read.layout(name):
  seen[k]=seen.get(k,0)+1;k=k if seen[k]==1 else f'{k} #{seen[k]}';out[k]=(pos,n,t);pos+=n
 return out,pos
def patch_record(name,id,updates):
 p=db/(name+'.dat');d=bytearray(p.read_bytes());rows=dat_read.read(p,name);f,size=fields(name);idx=next(i for i,r in enumerate(rows) if r['ID']==id)
 for k,v in updates.items():
  o,n,t=f[k];o+=4+idx*size
  if t=='STRING':raw=v.encode('latin1');assert len(raw)<n;d[o:o+n]=raw+b'\0'*(n-len(raw))
  else:struct.pack_into('<f' if t=='FLOAT' else '<i',d,o,v)
 save(p,d)
rows=dat_read.read(db/'dbobjects.dat','dbobjects');src=next(r for r in rows if r['ID']==516);before=next(r for r in rows if r['ID']==753)
keys=['dbgraphics.dat:0','Graphic size','Square occupied','Circle selection size','Shadow size','Size in formation','Size of collider']
patch_record('dbobjects',753,{k:src[k] for k in keys})
buttons=dat_read.read(db/'dbbuttons.dat','dbbuttons');native=next(r for r in buttons if r['ID']==src['dbbuttons.dat:0']);patch_record('dbbuttons',before['dbbuttons.dat:0'],{'Texture':native['Texture']})
after=next(r for r in dat_read.read(db/'dbobjects.dat','dbobjects') if r['ID']==753)
assert all(after[k]==before[k] for k in before if k not in keys)
assert next(r for r in dat_read.read(db/'dbobjects.dat','dbobjects') if r['ID']==215)['Transport capacity']==12
(back/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf8');Path('work/elite-appearance.json').write_text(json.dumps(dict(backup=str(back),helpers=helpers,model=516,icon=native['Texture']),indent=2),encoding='utf8')
print('Tower of London appearance applied; bonus label routes patched; production unchanged.');print(back);print(helpers)
