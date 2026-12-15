"""Build new databases/resources in a staging directory; never writes the installed games."""
from pathlib import Path
import sys,struct,json,copy,ctypes,hashlib
W=Path(__file__).resolve().parents[1];sys.path[:0]=[str(W/'work'),str(W/'work/python-libs'),str(W/'work/ageofai-source/scripts/re'),str(W/'outputs/empire-earth-gold-customizations/installer')]
import dat_read,ssa,pefile
from inspect_mining import read_graphics
G=Path('C:/Games/GOG/Empire Earth Gold');OUT=W/'outputs/new-horizons-2.5';UNIT=630
def fieldmap(name):
    out={};seen={};offset=0
    for label,size,kind in dat_read.layout(name):
        seen[label]=seen.get(label,0)+1;key=label if seen[label]==1 else f'{label} #{seen[label]}'
        out[key]=(offset,size,kind);offset+=size
    return out,offset
class Record:
    def __init__(self,table,raw,extra=b''):self.table=table;self.raw=bytearray(raw);self.extra=extra
    def __getitem__(self,key):
        off,size,kind=self.table.fields[key]
        if kind=='STRING':return bytes(self.raw[off:off+size]).split(b'\0')[0].decode('latin1')
        return struct.unpack_from('<f' if kind=='FLOAT' else '<b' if size==1 else '<i',self.raw,off)[0]
    def set(self,**values):
        for key,value in values.items():
            off,size,kind=self.table.fields[key]
            if kind=='STRING':
                data=value.encode('latin1');assert len(data)<size;self.raw[off:off+size]=data+b'\0'*(size-len(data))
            else:struct.pack_into('<f' if kind=='FLOAT' else '<b' if size==1 else '<i',self.raw,off,value)
        return self
    def clone(self,**values):return Record(self.table,self.raw[:],self.extra).set(**values)
    def bytes(self):return bytes(self.raw)+self.extra
class Table:
    def __init__(self,name,data,tech=False):
        self.name=name;self.fields,self.size=fieldmap(name);self.rows=[];self.groups=[];self.tech=tech;pos=0
        while pos<len(data):
            count=struct.unpack_from('<I',data,pos)[0]+int(tech);pos+=4;group=[]
            for _ in range(count):
                raw=data[pos:pos+self.size];pos+=self.size;record=Record(self,raw)
                if tech:
                    n=record['Num of tech builders'];record.extra=data[pos:pos+n*4];pos+=n*4
                self.rows.append(record);group.append(record)
            self.groups.append(group)
            if not tech:break
        assert pos==len(data),(name,pos,len(data))
    def by(self,id):return next(r for r in self.rows if r['ID']==id)
    def add(self,source,id,group=None,**kw):
        assert not any(r['ID']==id for r in self.rows),(self.name,id)
        r=self.by(source).clone(**{'ID':id,'Sequence number':max(v['Sequence number'] for v in self.rows)+1,**kw});self.rows.append(r)
        self.groups[0 if group is None else group].append(r);return r
    def bytes(self):return b''.join(struct.pack('<I',len(group)-int(self.tech))+b''.join(r.bytes() for r in group) for group in self.groups)
def events_read(data):
    rows=[];pos=0
    while pos<len(data):
        name=data[pos:pos+100];seq,count=struct.unpack_from('<ii',data,pos+100);pos+=108
        refs=list(struct.unpack_from('<%di'%count,data,pos));pos+=4*count;rows.append([name,seq,refs])
    assert pos==len(data);return rows
def events_write(rows):return b''.join(name+struct.pack('<ii',seq,len(refs))+struct.pack('<%di'%len(refs),*refs) for name,seq,refs in rows)
def string_block(pe,block,language=1033):
    if not hasattr(pe,'DIRECTORY_ENTRY_RESOURCE'):return ['']*16
    for root in pe.DIRECTORY_ENTRY_RESOURCE.entries:
        if root.id!=6:continue
        for item in root.directory.entries:
            if item.id!=block:continue
            lang=next((v for v in item.directory.entries if v.id==language),None)
            if not lang:continue
            data=pe.get_data(lang.data.struct.OffsetToData,lang.data.struct.Size);out=[];pos=0
            for _ in range(16):
                n=struct.unpack_from('<H',data,pos)[0];pos+=2;out.append(data[pos:pos+n*2].decode('utf-16le'));pos+=n*2
            return out
    return ['']*16
def language_update(path):
    pe=pefile.PE(str(path));updates={60010:'Ambulance',70010:'Mobile medical support. Stops to treat nearby friendly ground units. Costs 500 gold and 800 iron. No passengers.'};blocks={}
    for id,text in updates.items():
        block=id//16+1
        if block not in blocks:blocks[block]=string_block(pe,block)
        assert blocks[block][id%16] in ['',text];blocks[block][id%16]=text
    pe.close();k=ctypes.WinDLL('kernel32',use_last_error=True)
    k.BeginUpdateResourceW.argtypes=[ctypes.c_wchar_p,ctypes.c_bool];k.BeginUpdateResourceW.restype=ctypes.c_void_p
    k.UpdateResourceW.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_ushort,ctypes.c_void_p,ctypes.c_uint];k.UpdateResourceW.restype=ctypes.c_bool
    k.EndUpdateResourceW.argtypes=[ctypes.c_void_p,ctypes.c_bool];k.EndUpdateResourceW.restype=ctypes.c_bool
    h=k.BeginUpdateResourceW(str(path),False);assert h
    for block,strings in blocks.items():
        raw=b''.join(struct.pack('<H',len(s.encode('utf-16le'))//2)+s.encode('utf-16le') for s in strings);buffer=ctypes.create_string_buffer(raw)
        assert k.UpdateResourceW(h,6,block,1033,buffer,len(raw))
    assert k.EndUpdateResourceW(h,False)
def patch_graphics(data,ids):
    rows=read_graphics(data);donor=next(r for r in rows if r['numbers'][1]==528);records=[]
    for i,(label,id) in enumerate(zip(['classic','future'],ids)):
        strings=donor['strings'][:];strings[0]=f'New Horizons Ambulance {label}\0'.encode();strings[1]=f'models\\nh_ambulance_{label}\0'.encode();strings[2]=b'textures\\nh_ambulance_palette\0'
        for index in range(3,32):strings[index]=b'\0'
        fixed=bytearray(donor['fixed']);name=f'Ambulance {label}'.encode();fixed[:100]=name+b'\0'*(100-len(name));struct.pack_into('<ii',fixed,100,max(r['numbers'][0] for r in rows)+1+i,id)
        # Main model's attack, movement, idle, secondary attack and death records.
        for off,first,last,speed in [(120,0,1,500),(160,2,13,70),(200,0,1,500),(240,0,1,500),(280,14,17,180)]:
            struct.pack_into('<4i',fixed,off,1,first,last,speed)
        records.append(b''.join(struct.pack('<I',len(s))+s for s in strings)+fixed)
    return struct.pack('<I',len(rows)+2)+data[4:]+b''.join(records)
def prepare(key,folder,schema):
    dat_read.DATS=str(W/schema);game=G/folder;stage=OUT/f'prepared-{key}';stage.mkdir(exist_ok=True)
    def read(name):
        p=game/'Data/db'/f'{name}.dat'
        return p.read_bytes() if p.exists() else ssa.resource(game/'Data/data.ssa',f'db/{name}.dat')
    def put(rel,data):
        p=stage/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
    objects=Table('dbobjects',read('dbobjects'));buttons=Table('dbbuttons',read('dbbuttons'));techs=Table('dbtechtree',read('dbtechtree'),True)
    effects_data=bytearray(read('dbeffects'));stride=68 if key=='ee' else 88;ints=stride//4
    effects=[list(struct.unpack_from('<%di'%ints,effects_data,i)) for i in range(0,len(effects_data),stride)];events=events_read(read('dbevents'));used={v for _,_,refs in events for v in refs}
    free=iter(i for i in range(min(1899,len(effects))-1,-1,-1) if i not in used)
    added=[]
    def effect_clone(index,changes):
        target=next(free);record=effects[index][:];record[0]=max(r[0] for r in effects)+1;record[1]=target
        for off,value in changes.items():record[off]=value
        effects[target]=record;struct.pack_into('<%di'%ints,effects_data,target*stride,*record);added.append(target);return target
    def attach_clone(source,changes):
        dest=effect_clone(source,changes);count=0
        for _,_,refs in events:
            if source in refs:refs.append(dest);count+=1
        assert count;return dest
    graphics=read('dbgraphics');grows=read_graphics(graphics);ids=[max(r['numbers'][1] for r in grows)+1+i for i in range(2)]
    put('Data/db/dbgraphics.dat',patch_graphics(graphics,ids))
    hospital=objects.by(62);slots=[k for k in objects.fields if k.startswith('dbtechtree.dat:0 #')];production=[hospital[k] for k in slots if hospital[k]>=0]
    occupied={buttons.by(t['dbbuttons.dat:0'])['Position'] for t in techs.rows if t['ID'] in production and t['dbbuttons.dat:0']>=0}
    position=next(n for n in range(1,40) if n not in occupied);bid=max(r['ID'] for r in buttons.rows)+1
    for offset,label in enumerate(['classic','future']):buttons.add(790,bid+offset,Name='Ambulance '+label,Texture=f'textures\\but_nh_ambulance_{label}',Position=position)
    tid=max(r['ID'] for r in techs.groups[9])+1
    node=techs.add(1433,tid,9,Name='Ambulance',**{'Starting epoch':9,'Ending epoch':14 if key=='ee' else 15,'Object ID':UNIT,'Language ID':60010,'dbbuttons.dat:0':bid,'Event ID':-1,'Only in scenario':0,'Unlocked by tech':-1,'Unlocked by power':0,'Gold cost':500,'Iron cost':800,'Food cost':0,'Wood cost':0,'Stone cost':0,'Build time':65000,'Last build object':62,'Num of tech builders':1,'Hotkey ID':-1});node.extra=struct.pack('<i',62)
    obj=objects.add(397,UNIT,Name='Ambulance',Health=600,Speed=.9,**{'Unit type':5,'TAI Script':'Land Patrolling','Language ID':60010,'Transport capacity':0,'Healer heal amount':0,'Healing range / Ability range':0.,'dbgraphics.dat:0':ids[0],'dbbuttons.dat:0':bid,'dbtechtree.dat:0':tid,'Num techs it can build':0,'dbareaeffect.dat:0':1})
    for k in slots:obj.set(**{k:-1})
    for key2 in ['dbareaeffect.dat:0 #2','dbareaeffect.dat:0 #3','dbareaeffect.dat:0 #4']:obj.set(**{key2:0})
    production.append(tid)
    for n,key2 in enumerate(slots):hospital.set(**{key2:production[n] if n<len(production) else -1})
    hospital.set(**{'Num techs it can build':len(production)})
    # The normal hospital upgrades replace its healing template. Apply the same native changes to the ambulance.
    hospital_effects=[i for i,r in enumerate(effects) if i in used and r[5]==62 and r[8]==2 and r[11]==40]
    for index in hospital_effects:attach_clone(index,{5:UNIT})
    epoch=techs.groups[12][0];event_id=epoch['Event ID'];assert event_id>=0,(epoch['Name'],event_id)
    graph_source=next(i for i,r in enumerate(effects) if r[5]==32 and r[8]==6)
    button_source=next(i for i,r in enumerate(effects) if r[5]==32 and r[8]==1 and r[13]>=0)
    events[event_id][2].extend([effect_clone(graph_source,{5:UNIT,9:ids[1]}),effect_clone(button_source,{5:UNIT,10:tid,13:bid+1})])
    nuclear=[]
    for id in [67,225]+([749,750] if key=='aoc' else []):
        row=objects.by(id);before={k:row[k] for k in ['Area of effect','Speed','Acceleration/Deceleration']};after={}
        if id in [67,225,749]:after['Area of effect']=before['Area of effect']*2
        if id in [225,750]:after.update(Speed=before['Speed']*1.2,**{'Acceleration/Deceleration':before['Acceleration/Deceleration']*1.2})
        row.set(**after);nuclear.append(dict(unit=id,before=before,after=after))
    for name,table in [('dbobjects',objects),('dbbuttons',buttons),('dbtechtree',techs)]:put(f'Data/db/{name}.dat',table.bytes())
    put('Data/db/dbevents.dat',events_write(events));put('Data/db/dbeffects.dat',effects_data)
    put('Language.dll',(game/'Language.dll').read_bytes());language_update(stage/'Language.dll')
    for path in (OUT/'assets').glob('*'):
        if path.suffix=='.cem':put('Data/Models/'+path.name,path.read_bytes())
        elif path.suffix=='.sst':put('Data/Textures/'+path.name,path.read_bytes())
    result=dict(game=key,unit=UNIT,production_tech=tid,button=bid,button_position=position,graphics=ids,modern_epoch_event=event_id,modern_epoch_name=epoch['Name'],hospital_effect_clones=len(hospital_effects),added_effect_indices=added,nuclear=nuclear,actual_game_written=False)
    (stage/'plan.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
if __name__=='__main__':
    prepare('ee','Empire Earth','work/ageofai-source/local/games/ee/dats')
    prepare('aoc','Empire Earth - The Art of Conquest','work/dats-aoc')
