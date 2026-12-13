from pathlib import Path
import sys,struct,json,datetime,shutil
sys.path.insert(0,str(Path('work/python-libs').resolve()));import pefile,keystone
sys.path.insert(0,str(Path('work/ageofai-source/scripts/re').resolve()));import dat_read
dat_read.DATS=str(Path('work/dats-aoc').resolve())
root=Path(r'C:\Games\GOG\Empire Earth Gold');game=root/'Empire Earth - The Art of Conquest';db=game/'Data/db'
back=root/('backup-elite-activation-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'));back.mkdir()
changes=[]
def save(p,d):
 b=back/p.relative_to(root);b.parent.mkdir(parents=True,exist_ok=True);exists=p.exists()
 if exists:shutil.copy2(p,b)
 p.write_bytes(d);changes.append(dict(path=str(p),backup=str(b),existed=exists))
# UI formatter: only its local decoded attribute is mapped to the language entry for the new power.
p=game/'EE-AOC.exe';d=bytearray(p.read_bytes());pe=pefile.PE(data=bytes(d));section=pe.sections[-1];assert section.Name.startswith(b'.eud')
ks=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);start=(section.Misc_VirtualSize+15)//16*16;va=0x400000+section.VirtualAddress+start
code=bytes(ks.asm('mov eax,[ebp-8]; cmp eax,36; jne regular; mov eax,61; mov [ebp-8],eax; regular: jmp 0x64e744',addr=va)[0]);assert start+len(code)<=section.SizeOfRawData
old=pe.get_offset_from_rva(0x64e741-0x400000);assert d[old:old+6]==bytes.fromhex('8b45f883f825')
j=bytes(ks.asm(f'jmp {va}',addr=0x64e741)[0]);d[old:old+6]=j+b'\x90';d[section.PointerToRawData+start:section.PointerToRawData+start+len(code)]=code
struct.pack_into('<I',d,section.get_field_absolute_offset('Misc_VirtualSize'),start+len(code));save(p,d)
# Use reserved empty event/effect records, preserving database record counts.
events=json.loads(Path('work/events-aoc.json').read_text());assert events[1499][2]==[] and not events[1499][0]
cat=json.loads(Path('outputs/Elite-Units-Department-catalogo.json').read_text());targets=[6901]+[r['tech'] for r in cat['units']];assert len(targets)==len(set(targets))==101
used={x for r in events for x in r[2]};ids=list(range(1899,2000));assert not used.intersection(ids)
effect=bytearray(Path('work/db-aoc/db/dbeffects.dat').read_bytes());template=effect[1513*88:1514*88]
for id,tid in zip(ids,targets):
 row=bytearray(template);struct.pack_into('<ii',row,0,2000+id,id);struct.pack_into('<i',row,40,tid);effect[id*88:(id+1)*88]=row
save(db/'dbeffects.dat',effect)
events[1499]=['Elite Units Department Selected',2000,ids]
out=bytearray()
for name,seq,refs in events:
 n=name.encode('latin1');out+=n+b'\0'*(100-len(n));out+=struct.pack('<ii',seq,len(refs));out+=struct.pack('<%di'%len(refs),*refs)
save(db/'dbevents.dat',out)
# Patch technology fields in place so every other byte and epoch group remains exact.
p=db/'dbtechtree.dat';d=bytearray(p.read_bytes());fields=dat_read.layout('dbtechtree');offs={};pos=0
for k,n,t in fields:
 if k not in offs:offs[k]=pos
 pos+=n
size=pos;pos=0;found=set()
while pos<len(d):
 count=struct.unpack_from('<i',d,pos)[0]+1;pos+=4
 for _ in range(count):
  id=struct.unpack_from('<i',d,pos+offs['ID'])[0]
  if id==1929:
   struct.pack_into('<i',d,pos+offs['Event ID'],1499);struct.pack_into('<i',d,pos+offs['Object ID'],0);found.add(id)
  if id in targets[1:]:struct.pack_into('<i',d,pos+offs['Event ID'],0);found.add(id)
  extra=struct.unpack_from('<i',d,pos+size-4)[0];pos+=size+4*extra
assert len(found)==101 and pos==len(d);save(p,d)
# Extend the original full rollback to remove the two new loose database files too.
p=Path('outputs/Registro-Elite-Units-Department.json');manifest=json.loads(p.read_text());known={r['path'] for r in manifest}
for r in changes:
 if r['path'] not in known:manifest.append(r)
p.write_text(json.dumps(manifest,indent=2),encoding='utf8')
(back/'manifest.json').write_text(json.dumps(changes,indent=2),encoding='utf8')
Path('work/elite-activation-fix.json').write_text(json.dumps(dict(backup=str(back),formatter=hex(va),event=1499,effects=ids,targets=targets),indent=2),encoding='utf8')
print('Patched label formatter; event1499 enables101 technologies. Backup:',back)
