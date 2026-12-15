"""Extend the existing voice selector for three robotized human phrases per space citizen profile."""
from pathlib import Path
import struct,json,sys,hashlib
W=Path(__file__).resolve().parents[1];sys.path.insert(0,str(W/'work/python-libs'));import pefile
OUT=W/'outputs/new-horizons-2.5';stage=OUT/'prepared-aoc';game=Path('C:/Games/GOG/Empire Earth Gold/Empire Earth - The Art of Conquest')
sounds=(game/'Data/db/dbsounds.dat').read_bytes();count=struct.unpack_from('<I',sounds)[0];records=[];pos=4
for _ in range(count):
    n=struct.unpack_from('<I',sounds,pos)[0];end=pos+4+n+132;records.append(sounds[pos:end]);pos=end
assert pos==len(sounds) and count==1307
data=bytearray((game/'EE-AOC.exe').read_bytes());pe=pefile.PE(data=bytes(data));section=pe.sections[-1];assert section.Name.startswith(b'.eevox') and section.PointerToRawData+section.SizeOfRawData==len(data)
va=pe.OPTIONAL_HEADER.ImageBase+section.VirtualAddress;old=data[section.PointerToRawData:];mapping=[];groups={};pos=0x300
while True:
    sound,pointer,n,gid=struct.unpack_from('<4I',old,pos);pos+=16
    if sound==0xffffffff:break
    size=n&0x7fffffff;choices=list(struct.unpack_from('<%dI'%size,old,pointer-va));candidate=dict(choices=choices,no_original=bool(n&0x80000000))
    if gid in groups:assert groups[gid]==candidate
    groups[gid]=candidate;mapping.append((sound,gid))
assert sorted(groups)==list(range(32)) and len(mapping)==341
old_groups=json.loads((W/'outputs/vozes-aldeoes/prepared-aoc/manifest.json').read_text())['groups']
assert len(old_groups)==32
male=next(i for i,g in enumerate(old_groups) if g['profile']=='dc4');female=next(i for i,g in enumerate(old_groups) if g['profile']=='nc4')
original_pools={gid:groups[gid]['choices'][:] for gid in [male,female]};indices={male:[],female:[]};additions=[]
manifest=json.loads((OUT/'audio/manifest.json').read_text());verified=json.loads((OUT/'audio/verification.json').read_text());assert len(manifest)==len(verified)==6 and all(r['transcript_pass'] for r in verified)
for row in manifest:
    gid=male if row['profile']=='robot-male' else female;template=records[original_pools[gid][0]]
    sound=count+len(additions);values=list(struct.unpack('<8i',template[-32:]));values[0]=max(struct.unpack('<i',r[-32:-28])[0] for r in records)+len(additions)+1;values[1]=sound
    path=('sounds\\eevox\\'+row['file']).encode();name=('NH '+row['profile']+' '+row['file'].split('-')[-1]).encode()
    assert len(name)<100;additions.append(struct.pack('<I',len(path))+path+name+b'\0'*(100-len(name))+struct.pack('<8i',*values))
    indices[gid].append(sound);mapping.append((sound,gid))
    p=stage/'Data/Sounds/eevox'/row['file'];p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((OUT/'audio'/row['file']).read_bytes())
for gid in [male,female]:groups[gid]=dict(choices=indices[gid],no_original=True)
choices_start=va+0x300+16*(len(mapping)+1);cursor=choices_start;pointers={}
for gid in range(32):pointers[gid]=cursor;cursor+=4*len(groups[gid]['choices'])
payload=bytearray(old[:0x300]);payload[0x184:0x184+32*4]=b'\xff'*(32*4)
for sound,gid in mapping:
    group=groups[gid];payload+=struct.pack('<4I',sound,pointers[gid],len(group['choices'])|(0x80000000 if group['no_original'] else 0),gid)
payload+=struct.pack('<4I',0xffffffff,0,0,0)
for gid in range(32):payload+=struct.pack('<%dI'%len(groups[gid]['choices']),*groups[gid]['choices'])
assert len(payload)==cursor-va
align=lambda n,a:(n+a-1)//a*a
rawsize=align(len(payload),pe.OPTIONAL_HEADER.FileAlignment)
struct.pack_into('<I',data,section.get_field_absolute_offset('Misc_VirtualSize'),len(payload));struct.pack_into('<I',data,section.get_field_absolute_offset('SizeOfRawData'),rawsize)
struct.pack_into('<I',data,pe.OPTIONAL_HEADER.get_field_absolute_offset('SizeOfImage'),align(section.VirtualAddress+len(payload),pe.OPTIONAL_HEADER.SectionAlignment));struct.pack_into('<I',data,pe.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),0)
data=data[:section.PointerToRawData]+payload+b'\0'*(rawsize-len(payload))
(stage/'EE-AOC.exe').write_bytes(data);(stage/'Data/db/dbsounds.dat').write_bytes(struct.pack('<I',count+6)+b''.join(records+additions))
effects=bytearray((stage/'Data/db/dbeffects.dat').read_bytes());changes=[]
for i in range(len(effects)//88):
    values=struct.unpack_from('<22i',effects,i*88)
    if values[5] not in [32,480] or values[8] not in [15,18,20,21]:continue
    gid=male if values[5]==32 else female
    if values[12] not in original_pools[gid]:continue
    slot={15:0,20:1,18:2,21:0}[values[8]];new=indices[gid][slot];struct.pack_into('<i',effects,i*88+48,new)
    changes.append(dict(effect=i,unit=values[5],before=values[12],after=new))
assert len(changes)==8,changes
(stage/'Data/db/dbeffects.dat').write_bytes(effects)
result=dict(game='aoc',old_sound_count=count,new_sound_count=count+6,male_group=male,female_group=female,male_choices=indices[male],female_choices=indices[female],sound_mapping_entries=len(mapping),original_voice_slots=False,epoch_effect_changes=changes,other_voice_groups_unchanged=True,original_sound_records_unchanged=True,actual_game_written=False)
(OUT/'robot-voice-patch.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
