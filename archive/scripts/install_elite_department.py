from pathlib import Path
import sys,struct,copy,json,datetime,shutil,re,ctypes
sys.path.insert(0,str(Path('work/ageofai-source/scripts/re').resolve()))
sys.path.insert(0,str(Path('work/python-libs').resolve()))
import dat_read,pefile
ROOT=Path(r'C:\Games\GOG\Empire Earth Gold');GAME=ROOT/'Empire Earth - The Art of Conquest';DB=GAME/'Data/db'
BACK=ROOT/('backup-elite-department-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'));BACK.mkdir();manifest=[]
dat_read.DATS=str(Path('work/dats-aoc').resolve())
def layout(name):
 seen={};out=[];pos=0
 for k,n,t in dat_read.layout(name):
  seen[k]=seen.get(k,0)+1;k=k if seen[k]==1 else f'{k} #{seen[k]}'
  out.append((k,pos,n,t));pos+=n
 return out,pos
def read(name,tech=False):
 p=DB/(name+'.dat')
 if not p.exists():p=Path('work/db-aoc/db')/(name+'.dat')
 return dat_read.read(p,name,**({'adjust':1,'extra_count_field':'Num of tech builders'} if tech else {}))
def pack(name,rows,tech=False):
 fs,size=layout(name);out=bytearray(struct.pack('<i',len(rows)-(1 if tech else 0)))
 for r in rows:
  d=bytearray(size)
  for k,off,n,t in fs:
   v=r[k]
   if t=='STRING':raw=v.encode('latin1');assert len(raw)<=n;d[off:off+len(raw)]=raw
   elif t=='FLOAT':struct.pack_into('<f',d,off,v)
   elif n==1:struct.pack_into('<b',d,off,v)
   else:struct.pack_into('<i',d,off,v)
  out+=d
  if tech:out+=struct.pack('<%di'%len(r['extra']),*r['extra'])
 return bytes(out)
def save(p,data):
 b=BACK/p.relative_to(ROOT);exists=p.exists()
 if exists:b.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,b)
 p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
 manifest.append(dict(path=str(p),backup=str(b),existed=exists))
 (BACK/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
def clone(rows,source,newid,**kw):
 r=copy.deepcopy(next(r for r in rows if r['ID']==source));r['ID']=newid;r['Sequence number']=max(x['Sequence number'] for x in rows)+1;r.update(kw);rows.append(r);return r
objs=read('dbobjects');techs=read('dbtechtree',True);buttons=read('dbbuttons');powers=read('dbcivpowers')
assert not any(r['ID']==753 for r in objs);assert not any(r['ID']==61 for r in powers)
# Keep the original epoch groups, including each group's epoch node.
raw=(DB/'dbtechtree.dat').read_bytes();_,ts=layout('dbtechtree');groups=[];pos=index=0
while pos<len(raw):
 n=struct.unpack_from('<i',raw,pos)[0]+1;pos+=4;groups.append(techs[index:index+n]);index+=n
 for _ in range(n):k=struct.unpack_from('<i',raw,pos+ts-4)[0];pos+=ts+4*k
nextids=[max(r['ID'] for r in g)+1 for g in groups]
def newtech(src,epoch,**kw):
 tid=nextids[epoch];nextids[epoch]+=1
 r=clone(techs,src,tid,**kw);groups[epoch].append(r);return r
unlock=newtech(1088,0,Name='Elite Units Department unlock',**{'Event ID':-1,'Object ID':-1})['ID']
bid=max(r['ID'] for r in buttons)+1
clone(buttons,900,bid,Name='Elite Units Department',Position=39)
building=newtech(10075,5,Name='Elite Units Department',**{'Object ID':753,'dbbuttons.dat:0':bid,'Starting epoch':5,'Ending epoch':15,'Unlocked by tech':unlock,'Wood cost':450,'Stone cost':300,'Gold cost':250,'Iron cost':0,'Food cost':0,'Build time':75000,'Hotkey ID':-1})
dept=clone(objs,63,753,Name='b Elite Units Department',Health=3000,**{'Language ID':60000,'dbbuttons.dat:0':bid})
keys=[k for k,off,n,t in layout('dbobjects')[0] if k.startswith('dbtechtree.dat:0 #')]
dept['dbtechtree.dat:0']=building['ID']
for k in keys:dept[k]=-1
dept['Num techs it can build']=0
for o in objs:
 if o['ID'] in (32,480):
  vals=[o[k] for k in keys if o[k]>=0]+[building['ID']]
  assert len(vals)<=len(keys)
  for i,k in enumerate(keys):o[k]=vals[i] if i<len(vals) else -1
  o['Num techs it can build']=len(vals)
clone(powers,53,61,Name='Elite Units Department',Cost=0.5,**{'dbtechtree.dat:0':unlock,'dbunitset.dat:0':0,'dbobjects.dat:0':-1})
original=json.loads(Path('work/aoc-techs.json').read_text());objby={r['ID']:r for r in objs};powertechs={p['dbtechtree.dat:0'] for p in powers if p['dbtechtree.dat:0']>=0}
inventory=[];excluded=[]
for o in objs:
 nodes=[r for r in original if r['Object ID']==o['ID'] and r['Is object?']&1]
 special=[r for r in nodes if r['Only in scenario'] or r['Unlocked by tech'] in powertechs or r['Unlocked by power'] in powertechs]
 if not special:continue
 if o['Health']<=0 or o['Speed']<=0 or not o['Can be owned by a player'] or o['Resource type']!=0 or o['Is building?']:continue
 if o['Unit type'] not in (3,4,5,6,7,13,16,17,18,21,23,31,32,33,34):continue
 if re.search('artifact|flag|camera',o['Name'],re.I):continue
 src=min(special,key=lambda r:r['Starting epoch']);epoch=max(5,src['Starting epoch'])
 m=re.match(r'x(\d\d)',o['Name'])
 if m:epoch=max(epoch,min(14,int(m[1])-1))
 site=728 if o['Unit type'] in (31,32,33,34) or o['ID']==847 else 66 if o['Unit type'] in (3,7) else 36 if o['Unit type'] in (4,18,21) else 753
 if site==66:epoch=max(9,epoch)
 if site==728:epoch=max(14,epoch)
 if site==36 and 'Agincourt' in o['Name']:epoch=max(9,epoch)
 oldbutton=src['dbbuttons.dat:0']
 if not any(b['ID']==oldbutton for b in buttons):excluded.append(dict(id=o['ID'],name=o['Name'],reason='no native button'));continue
 inventory.append(dict(id=o['ID'],name=o['Name'],epoch=epoch,site=site,source=src['ID'],button=oldbutton))
# An explicit command-panel slot for every current/future entry, without replacing native controls.
slots={753:iter(range(1,96))}
for site in (36,66,728):
 existing=next(o for o in objs if o['ID']==site);ids={existing[k] for k in keys if existing[k]>=0};bmap={b['ID']:b for b in buttons}
 occupied={bmap[r['dbbuttons.dat:0']]['Position'] for r in techs if r['ID'] in ids and r['dbbuttons.dat:0'] in bmap}
 slots[site]=iter(i for i in range(1,96) if i not in occupied)
for item in inventory:
 o=objby[item['id']];src=next(r for r in original if r['ID']==item['source']);slot=next(slots[item['site']]);bid+=1
 clone(buttons,item['button'],bid,Name='EUD '+str(item['id']),Position=slot)
 costs={k:src[k] for k in ('Food cost','Wood cost','Gold cost','Iron cost','Stone cost')}
 if sum(costs.values())<=0:
  costs.update({'Food cost':100+item['epoch']*10,'Gold cost':100+item['epoch']*15,'Iron cost':100 if item['epoch']>=9 else 0})
 new=newtech(src['ID'],item['epoch'],Name='EUD '+str(item['id']),**costs,**{'Starting epoch':item['epoch'],'Ending epoch':15,'dbbuttons.dat:0':bid,'Only in scenario':0,'Unlocked by tech':unlock,'Unlocked by power':0,'Event ID':-1,'Hotkey ID':-1,'Build time':max(30000,min(120000,src['Build time'])),'Num of tech builders':1,'Last build object':item['site'],'extra':[item['site']]})
 new['<All powers and power techs use 0>']=0;new['<All powers and power techs use 0> #2']=0
 target=objby[item['site']];vals=[target[k] for k in keys if target[k]>=0]+[new['ID']]
 assert len(vals)<=len(keys)
 for i,k in enumerate(keys):target[k]=vals[i] if i<len(vals) else -1
 target['Num techs it can build']=len(vals)
 item.update(tech=new['ID'],slot=slot,cost=costs)
# All bytes outside the named database fields/records are recreated from the parsed original values.
for name,rows in [('dbobjects',objs),('dbbuttons',buttons),('dbcivpowers',powers)]:
 data=pack(name,rows);save(DB/(name+'.dat'),data)
 check=read(name);assert check==rows,name
data=b''.join(pack('dbtechtree',g,True) for g in groups);save(DB/'dbtechtree.dat',data)
check=read('dbtechtree',True);assert sorted(check,key=lambda r:r['ID'])==sorted(techs,key=lambda r:r['ID'])
# Extend the three native loops that enumerate/dispatch AoC civilization powers, 38..60 -> 38..61.
p=GAME/'EE-AOC.exe';data=bytearray(p.read_bytes());pe=pefile.PE(data=bytes(data))
for va,old,new in [(0x681641,0x17,0x18),(0x681d0b,0x3c,0x3d),(0x681eea,0x3c,0x3d)]:
 off=pe.get_offset_from_rva(va-0x400000);assert data[off]==old,(hex(va),data[off]);data[off]=new
save(p,data)
# Preserve every existing string in the affected RT_STRING blocks.
p=GAME/'Language.dll';pe=pefile.PE(str(p));changes={60000:'Elite Units Department',32841:'Elite Units Department (Epochs: 6-15)'}
blocks={}
for sid,text in changes.items():
 block=sid//16+1
 if block not in blocks:
  values=['']*16
  for typ in pe.DIRECTORY_ENTRY_RESOURCE.entries:
   if typ.id!=6:continue
   for b in typ.directory.entries:
    if b.id!=block:continue
    ent=b.directory.entries[0].data.struct;raw=pe.get_data(ent.OffsetToData,ent.Size);pos=0
    for i in range(16):n=struct.unpack_from('<H',raw,pos)[0];pos+=2;values[i]=raw[pos:pos+n*2].decode('utf-16le');pos+=n*2
  blocks[block]=values
 blocks[block][sid%16]=text
pe.close()
b=BACK/p.relative_to(ROOT);b.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,b);manifest.append(dict(path=str(p),backup=str(b),existed=True))
k=ctypes.WinDLL('kernel32',use_last_error=True)
k.BeginUpdateResourceW.argtypes=[ctypes.c_wchar_p,ctypes.c_bool];k.BeginUpdateResourceW.restype=ctypes.c_void_p
k.UpdateResourceW.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_ushort,ctypes.c_void_p,ctypes.c_uint];k.UpdateResourceW.restype=ctypes.c_bool
k.EndUpdateResourceW.argtypes=[ctypes.c_void_p,ctypes.c_bool];k.EndUpdateResourceW.restype=ctypes.c_bool
h=k.BeginUpdateResourceW(str(p),False);assert h
for block,values in blocks.items():
 raw=b''.join(struct.pack('<H',len(s.encode('utf-16le'))//2)+s.encode('utf-16le') for s in values);buf=ctypes.create_string_buffer(raw)
 assert k.UpdateResourceW(h,6,block,0x409,buf,len(raw))
assert k.EndUpdateResourceW(h,False)
(BACK/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
Path('work/elite-manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
Path('outputs/Elite-Units-Department-catalogo.json').write_text(json.dumps({'units':inventory,'excluded':excluded,'bonus':61,'building':753,'unlock':unlock},indent=2),encoding='utf8')
print('INSTALLED',len(inventory),'units; bonus 61; building 753; backup',BACK)
