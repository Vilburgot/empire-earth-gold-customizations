"""Prepare the two databases and expand the existing .eevox selector. Default is read-only; --install writes with backup."""
from pathlib import Path
import sys,json,struct,hashlib,datetime,shutil,subprocess
W=Path(__file__).resolve().parents[1];sys.path[:0]=[str(W/'work/python-libs'),str(W/'work/ageofai-source/scripts/re')]
import pefile,keystone,dat_read,cem_export
G=Path(r'C:\Games\GOG\Empire Earth Gold');OUT=W/'outputs/vozes-aldeoes';PLAN=json.loads((OUT/'plan.json').read_text(encoding='utf8'));OLD=json.loads((W/'outputs/vozes-ee/Plano-de-falas.json').read_text())
sha=lambda data:hashlib.sha256(data).hexdigest()
NEW_COUNT=sum(len(p['lines']) for p in PLAN)
def sound_records(data):
 records=[];pos=4
 for _ in range(struct.unpack_from('<I',data)[0]):
  start=pos;n=struct.unpack_from('<I',data,pos)[0];pos+=4+n+132;records.append(data[start:pos])
 assert pos==len(data)
 return records
def sound_path(record):
 n=struct.unpack_from('<I',record)[0];return record[4:4+n].rstrip(b'\0').decode('latin1')
def prepare(base):
 folder='Empire Earth' if base else 'Empire Earth - The Art of Conquest';game=G/folder;exe=game/('Empire Earth.exe' if base else 'EE-AOC.exe')
 sounds=game/'Data/db/dbsounds.dat';objects=game/'Data/db/dbobjects.dat'
 previous=json.loads((W/'outputs/empire-earth-gold-customizations/reports/citizen-voices-baseline-installation.json').read_text())
 for path in [exe,sounds,objects]:
  record=next(r for r in previous['files'] if r['path']==path.relative_to(G).as_posix());assert sha(path.read_bytes())==record['sha256'],f'Installation changed: {path}'
 records=sound_records(sounds.read_bytes());old_count=1105 if base else 1227;assert len(records)==old_count
 additions=[];indices={}
 for group in PLAN:
  indices[group['profile']]=[]
  template_group=next(g for g in OLD if g['profile']==({'dc0':'dc1','nc0':'nc1','dc4':'dc3','nc4':'nc3'}.get(group['profile'],group['profile'])))
  template=records[template_group['original_sound_ids'][0]];values=list(struct.unpack('<8i',template[-32:]))
  for line in group['lines']:
   index=len(records)+len(additions);path=('sounds\\eevox\\'+line['file']).encode();name=('EEVOX '+group['profile']+' '+Path(line['file']).stem.split('-')[-1]).encode()
   values[0]=max(struct.unpack('<i',r[-32:-28])[0] for r in records)+len(additions)+1;values[1]=index
   additions.append(struct.pack('<I',len(path))+path+name+b'\0'*(100-len(name))+struct.pack('<8i',*values));indices[group['profile']].append(index)
 dat_read.DATS=str(W/('work/ageofai-source/local/games/ee/dats' if base else 'work/dats-aoc'))
 fields=dat_read.layout('dbobjects');offsets={};pos=0
 for name,size,_ in fields:offsets[name]=pos;pos+=size
 rows=dat_read.read(objects,'dbobjects');object_data=bytearray(objects.read_bytes());object_changes=[]
 for unit,profile in [(32,'dc0'),(480,'nc0')]:
  row=next(i for i,r in enumerate(rows) if r['ID']==unit)
  for k,name in enumerate(['Action sound 1','Action sound 2','Selection sound 1','Selection sound 2']):
   before=struct.unpack_from('<i',object_data,4+row*pos+offsets[name])[0];after=indices[profile][k]
   struct.pack_into('<i',object_data,4+row*pos+offsets[name],after);object_changes.append(dict(unit=unit,field=name,before=before,after=after))
 # Reuse the 28 existing voice groups, extending the six English citizen pools; add two primitive citizen-only groups.
 groups=[];mapping=[]
 for i,p in enumerate(OLD):
  old_variants=[n for n,r in enumerate(records) if sound_path(r).lower().startswith('sounds\\eevox\\'+p['profile']+'-')]
  assert len(old_variants)==5,(p['profile'],old_variants)
  choices=old_variants+indices.get(p['profile'],[]);groups.append(dict(profile=p['profile'],choices=choices,original_slots=2))
  for original in p['original_sound_ids']:mapping.append((original,i))
 for p in ['dc0','nc0','dc4','nc4']:
  i=len(groups);groups.append(dict(profile=p,choices=indices[p],original_slots=0))
  for original in indices[p]:mapping.append((original,i))
 assert len({x[0] for x in mapping})==len(mapping)==341
 data=bytearray(exe.read_bytes());pe=pefile.PE(data=bytes(data));section=next(s for s in pe.sections if s.Name.startswith(b'.eevox'))
 assert section==pe.sections[-1] and section.PointerToRawData+section.SizeOfRawData==len(data)
 va=pe.OPTIONAL_HEADER.ImageBase+section.VirtualAddress;state=va+0x180;last=va+0x184;table=va+0x300;choices_start=table+(len(mapping)+1)*16
 pointers=[];cursor=choices_start
 for group in groups:pointers.append(cursor);cursor+=len(group['choices'])*4
 vector=0x8d1f7c if base else 0x8e867c;end=vector+4;load=0x4d49a6 if base else 0x4da7e6;resume=0x53bb39 if base else 0x548338;null=0x53bb62 if base else 0x548361
 asm=f'''mov ecx,[esp+8];test ecx,ecx;jz {null};push eax;push edx;push esi;push edi;push ebx;mov ebx,ecx;mov esi,[{vector}];test esi,esi;jz original;mov edi,{table};search:mov edx,[edi];cmp edx,-1;je original;lea eax,[esi+edx*4];cmp eax,[{end}];jae original;mov eax,[eax];cmp eax,ebx;je matched;add edi,16;jmp search;matched:mov eax,[{state}];imul eax,eax,1664525;add eax,1013904223;mov [{state}],eax;shr eax,16;xor edx,edx;mov ecx,[edi+8];and ecx,0x7fffffff;test dword ptr [edi+8],0x80000000;jnz divisor;add ecx,2;divisor:div ecx;mov eax,[edi+12];cmp [{last}+eax*4],edx;jne fresh;inc edx;cmp edx,ecx;jb fresh;xor edx,edx;fresh:mov [{last}+eax*4],edx;test dword ptr [edi+8],0x80000000;jnz alternative;cmp edx,2;jb original;sub edx,2;alternative:mov eax,[edi+4];mov edx,[eax+edx*4];lea eax,[esi+edx*4];cmp eax,[{end}];jae original;mov ecx,[eax];test ecx,ecx;jz original;cmp dword ptr [ecx+0x28],0;jne loaded;push ecx;call {load};pop ecx;loaded:cmp dword ptr [ecx+0x18],-1;jne done;original:mov ecx,ebx;done:pop ebx;pop edi;pop esi;pop edx;pop eax;test ecx,ecx;jmp {resume}'''
 code=bytes(keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32).asm(asm,addr=va)[0]);assert len(code)<0x180
 payload=bytearray(0x300);payload[:len(code)]=code;struct.pack_into('<I',payload,0x180,0xa51ee202);payload[0x184:0x184+len(groups)*4]=b'\xff'*(len(groups)*4)
 for original,i in mapping:payload+=struct.pack('<IIII',original,pointers[i],len(groups[i]['choices'])|(0x80000000 if not groups[i]['original_slots'] else 0),i)
 payload+=struct.pack('<4I',0xffffffff,0,0,0)
 for group in groups:payload+=struct.pack('<%dI'%len(group['choices']),*group['choices'])
 assert len(payload)==cursor-va
 align=lambda x,n:(x+n-1)//n*n
 size=align(len(payload),pe.OPTIONAL_HEADER.FileAlignment);header=section.get_file_offset()
 struct.pack_into('<I',data,header+8,len(payload));struct.pack_into('<I',data,header+16,size)
 struct.pack_into('<I',data,pe.OPTIONAL_HEADER.get_field_absolute_offset('SizeOfImage'),align(section.VirtualAddress+len(payload),pe.OPTIONAL_HEADER.SectionAlignment))
 struct.pack_into('<I',data,pe.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),0)
 data=data[:section.PointerToRawData]+payload+b'\0'*(size-len(payload))
 effects=game/'Data/db/dbeffects.dat'
 if effects.exists():effect_source=effects.read_bytes()
 else:
  archive,files=cem_export.read_archive(game/'Data/data.ssa');effect_source=cem_export.read_file(archive,files['db\\dbeffects.dat']);archive.close()
 effect_size=68 if base else 88
 assert len(effect_source)%effect_size==0
 effect_data=bytearray(effect_source);effect_changes=[]
 for i in range(len(effect_source)//effect_size):
  values=struct.unpack_from('<17i' if base else '<22i',effect_source,i*effect_size)
  primitive=914<=values[12]<=931
  space=not base and 1059<=values[12]<=1062
  if values[5] in [32,480] and values[7]==0 and values[8] in [15,18,20,21] and (primitive or space):
   profile=('dc' if values[5]==32 else 'nc')+('0' if primitive else '4');after=indices[profile][{15:0,20:1,18:2,21:3}[values[8]]]
   struct.pack_into('<i',effect_data,i*effect_size+48,after);effect_changes.append(dict(record=i,unit=values[5],effect=values[8],before=values[12],after=after))
 assert len(effect_changes)==(8 if base else 16),effect_changes
 outputs={exe:bytes(data),sounds:struct.pack('<I',len(records)+len(additions))+b''.join(records+additions),objects:bytes(object_data),effects:bytes(effect_data)}
 out=OUT/('prepared-ee' if base else 'prepared-aoc');out.mkdir(exist_ok=True)
 for path,b in outputs.items():(out/path.name).write_bytes(b)
 report=dict(game=folder,old_sounds=old_count,new_sounds=old_count+NEW_COUNT,section=hex(va),code_bytes=len(code),mapping_entries=len(mapping),groups=groups,new_indices=indices,object_changes=object_changes,effect_changes=effect_changes,outputs=[dict(path=p.relative_to(G).as_posix(),existed=p.exists(),before_sha256=sha(p.read_bytes()) if p.exists() else None,archive_source_sha256=sha(effect_source) if p==effects else None,after_sha256=sha(b)) for p,b in outputs.items()])
 (out/'manifest.json').write_text(json.dumps(report,indent=2),encoding='utf8')
 return outputs,report
if __name__=='__main__':
 plans=[prepare(True),prepare(False)];print([(r['game'],r['new_sounds'],r['code_bytes']) for _,r in plans])
 if '--install' not in sys.argv:sys.exit()
 assert subprocess.check_output(['powershell','-NoProfile','-Command',"@(Get-Process 'Empire Earth','EE-AOC' -ErrorAction SilentlyContinue).Count"],text=True).strip()=='0','Close both games'
 import wave
 for p in PLAN:
  for line in p['lines']:
   with wave.open(line['path']) as wav:assert (wav.getnchannels(),wav.getsampwidth(),wav.getframerate())==(1,1,22050)
 backup=G/(f'backup-citizen-voices-{NEW_COUNT}-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'));backup.mkdir();entries=[];writes=[]
 for outputs,report in plans:
  writes.extend(outputs.items())
  for p in PLAN:
   for line in p['lines']:writes.append((G/report['game']/'Data/Sounds/eevox'/line['file'],Path(line['path']).read_bytes()))
 for target,content in writes:
  relative=target.relative_to(G);dest=backup/relative;exists=target.exists()
  if exists:dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(target,dest)
  entries.append(dict(path=relative.as_posix(),existed=exists,before_sha256=sha(target.read_bytes()) if exists else None,after_sha256=sha(content)))
 (backup/'state.json').write_text(json.dumps(entries,indent=2),encoding='utf8')
 state=dict(backup=str(backup),entries=entries);(OUT/'installation.json').write_text(json.dumps(state,indent=2),encoding='utf8')
 ps=["$ErrorActionPreference='Stop'","if(Get-Process 'Empire Earth','EE-AOC' -ErrorAction SilentlyContinue){throw 'Feche os jogos antes de restaurar.'}",f"$root='{G}'",f"$backup='{backup}'"]
 for e in entries:
  rel=e['path'];ps.append(f"Copy-Item -LiteralPath (Join-Path $backup '{rel}') -Destination (Join-Path $root '{rel}') -Force" if e['existed'] else f"if(Test-Path -LiteralPath (Join-Path $root '{rel}')){{Remove-Item -LiteralPath (Join-Path $root '{rel}')}}")
 (OUT/f'Restaurar-antes-vozes-aldeoes-{NEW_COUNT}.ps1').write_text('\n'.join(ps)+'\n',encoding='utf8')
 try:
  for target,content in writes:target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(content)
 except Exception:
  for e in reversed(entries):
   target=G/e['path']
   if e['existed']:shutil.copy2(backup/e['path'],target)
   elif target.exists():target.unlink()
  raise
 print('INSTALLED',len(writes),'files; backup',backup)
