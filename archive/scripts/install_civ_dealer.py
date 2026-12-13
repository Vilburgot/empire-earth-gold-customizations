from pathlib import Path
import sys,struct,copy,json,datetime,shutil,ctypes
sys.path.insert(0,str(Path('work/ageofai-source/scripts/re').resolve()))
import dat_read
ROOT=Path(r'C:\Games\GOG\Empire Earth Gold')
BACK=ROOT/('backup-civ-concessionaria-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
BACK.mkdir(); manifest=[]
def install(p,data):
 rel=p.relative_to(ROOT); b=BACK/rel; existed=p.exists()
 if existed:b.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,b)
 p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
 manifest.append(dict(path=str(p),backup=str(b),existed=existed))
def fields(name):
 labels={}; out=[];off=0
 for label,size,typ in dat_read.layout(name):
  labels[label]=labels.get(label,0)+1; key=label if labels[label]==1 else f'{label} #{labels[label]}'
  out.append((key,off,size,typ));off+=size
 return out,off
def load(db,name,tech=False):
 rows=dat_read.read(db/(name+'.dat'),name,**({'adjust':1,'extra_count_field':'Num of tech builders'} if tech else {}))
 return rows
def pack(name,rows,tech=False):
 fs,size=fields(name);out=bytearray(struct.pack('<i',len(rows)-(1 if tech else 0)))
 for r in rows:
  d=bytearray(size)
  for k,off,n,typ in fs:
   v=r[k]
   if typ=='STRING':raw=v.encode('latin1');assert len(raw)<=n,(name,k,v);d[off:off+len(raw)]=raw
   elif typ=='FLOAT':struct.pack_into('<f',d,off,v)
   elif n==1:struct.pack_into('<b',d,off,v)
   else:struct.pack_into('<i',d,off,v)
  out+=d
  if tech:out+=struct.pack('<%di'%len(r['extra']),*r['extra'])
 return bytes(out)
def pack_tech_groups(db,rows):
 data=(db/'dbtechtree.dat').read_bytes();fs,size=fields('dbtechtree');pos=0;groups=[];index=0
 original=load(db,'dbtechtree',True)
 while pos<len(data):
  n=struct.unpack_from('<i',data,pos)[0]+1;pos+=4
  group=original[index:index+n];index+=n
  for _ in range(n):
   count=struct.unpack_from('<i',data,pos+size-4)[0];pos+=size+4*count
  groups.append(group)
 for r in rows[len(original):]:groups[r['Starting epoch']].append(r)
 return b''.join(pack('dbtechtree',g,True) for g in groups)
def add(rows,baseid,newid,**updates):
 r=copy.deepcopy(next(r for r in rows if r['ID']==baseid));r['ID']=newid;r['Sequence number']=max(x['Sequence number'] for x in rows)+1;r.update(updates);rows.append(r);return r
def strings(p):
 # A new string-table block; no existing translations are replaced.
 k=ctypes.WinDLL('kernel32',use_last_error=True)
 k.BeginUpdateResourceW.argtypes=[ctypes.c_wchar_p,ctypes.c_bool];k.BeginUpdateResourceW.restype=ctypes.c_void_p
 k.UpdateResourceW.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_ushort,ctypes.c_void_p,ctypes.c_uint];k.UpdateResourceW.restype=ctypes.c_bool
 k.EndUpdateResourceW.argtypes=[ctypes.c_void_p,ctypes.c_bool];k.EndUpdateResourceW.restype=ctypes.c_bool
 b=BACK/p.relative_to(ROOT);b.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,b)
 manifest.append(dict(path=str(p),backup=str(b),existed=True))
 h=k.BeginUpdateResourceW(str(p),False)
 if not h:raise ctypes.WinError(ctypes.get_last_error())
 data=b''
 for i in range(16):
  s='Concessionaria' if i==0 else ''
  raw=s.encode('utf-16le');data+=struct.pack('<H',len(raw)//2)+raw
 buf=ctypes.create_string_buffer(data)
 if not k.UpdateResourceW(h,6,3751,0x409,buf,len(data)):
  k.EndUpdateResourceW(h,True);raise ctypes.WinError(ctypes.get_last_error())
 if not k.EndUpdateResourceW(h,False):raise ctypes.WinError(ctypes.get_last_error())
for game,kind in [('Empire Earth','ee'),('Empire Earth - The Art of Conquest','aoc')]:
 dat_read.DATS=str(Path('work/dats-aoc').resolve()) if kind=='aoc' else str(Path('work/ageofai-source/local/games/ee/dats').resolve())
 db=Path('work/db-'+kind)/'db'; dest=ROOT/game/'Data'/'db'
 objects=load(db,'dbobjects');techs=load(db,'dbtechtree',True);buttons=load(db,'dbbuttons')
 assert not any(o['ID']==753 for o in objects)
 # Native generic building upgrades are inherited from the tank factory.
 dealer=add(objects,68,753,Name='b Concessionaria',Health=2500,**{'Language ID':60000})
 newbutton=max(b['ID'] for b in buttons)+1
 add(buttons,900,newbutton,Name='Concessionaria',Position=39)
 dealer['dbbuttons.dat:0']=newbutton
 last_epoch=14 if kind=='ee' else 15
 dealer_id=max(t['ID'] for t in techs if 10000<=t['ID']<11000)+1
 staff_id=max(t['ID'] for t in techs if 11000<=t['ID']<12000)+1
 t=add(techs,10006,dealer_id,Name='Concessionaria',**{'Object ID':753,'dbbuttons.dat:0':newbutton,'Starting epoch':9,'Ending epoch':last_epoch,'Wood cost':300,'Gold cost':150,'Iron cost':50,'Food cost':0,'Stone cost':0,'Build time':60000,'Hotkey ID':-1,'Only in scenario':0})
 for obj,tid,epoch,slot,cost in [(215,dealer_id+1,9,33,(100,0,100)),(397,staff_id,10,34,(50,75,50))]:
  original=next(t for t in techs if t['Object ID']==obj)
  oldbutton=original['dbbuttons.dat:0'];newbutton+=1
  add(buttons,oldbutton,newbutton,Name='Dealer '+str(obj),Position=slot)
  r=add(techs,original['ID'],tid,Name='Dealer '+str(obj),**{'dbbuttons.dat:0':newbutton,'Starting epoch':epoch,'Ending epoch':last_epoch,'Only in scenario':0,'Unlocked by tech':0,'Unlocked by power':0,'Food cost':cost[0],'Gold cost':cost[1],'Iron cost':cost[2],'Wood cost':0,'Stone cost':0,'Build time':30000 if obj==397 else 50000,'Hotkey ID':-1,'Num of tech builders':1,'Last build object':753,'extra':[753]})
 for name,rows,tech in [('dbobjects',objects,False),('dbtechtree',techs,True),('dbbuttons',buttons,False)]:
  data=pack_tech_groups(db,rows) if tech else pack(name,rows,False);out=Path('work')/('dealer-'+kind)/(name+'.dat');out.parent.mkdir(exist_ok=True);out.write_bytes(data)
  check=dat_read.read(out,name,**({'adjust':1,'extra_count_field':'Num of tech builders'} if tech else {}));assert sorted(check,key=lambda r:r['ID'])==sorted(rows,key=lambda r:r['ID']),(name,'round trip')
  install(dest/(name+'.dat'),data)
 world=bytearray((db/'dbworld.dat').read_bytes());off=4+76*28+16
 assert struct.unpack_from('<i',world,off)[0]==100
 struct.pack_into('<i',world,off,1000);install(dest/'dbworld.dat',world)
 strings(ROOT/game/'Language.dll')
 print(game,': civ budget 1000; dealership 753; techs 16000,16001,16002')
(BACK/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
Path('work/dealer-manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
print('BACKUP',BACK)
