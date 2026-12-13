from pathlib import Path
import sys,struct,json,datetime,shutil
sys.path.insert(0,str(Path('work/ageofai-source/scripts/re').resolve()))
import dat_read
root=Path(r'C:\Games\GOG\Empire Earth Gold')
back=root/('backup-pontos-veiculos-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'));back.mkdir()
manifest=[]
for game,kind in [('Empire Earth','ee'),('Empire Earth - The Art of Conquest','aoc')]:
 dat_read.DATS=str(Path('work/dats-aoc').resolve()) if kind=='aoc' else str(Path('work/ageofai-source/local/games/ee/dats').resolve())
 fields={};seen={};size=0
 for name,n,typ in dat_read.layout('dbtechtree'):
  seen[name]=seen.get(name,0)+1;key=name if seen[name]==1 else f'{name} #{seen[name]}'
  fields[key]=(size,n);size+=n
 source=Path('work/db-'+kind)/'db';data=bytearray((source/'dbtechtree.dat').read_bytes());pos=0;changed=[]
 def setval(start,key,value):
  off,n=fields[key];struct.pack_into('<b' if n==1 else '<i',data,start+off,value)
 while pos<len(data):
  count=struct.unpack_from('<i',data,pos)[0]+1;pos+=4
  for _ in range(count):
   obj=struct.unpack_from('<i',data,pos+fields['Object ID'][0])[0]
   makers=struct.unpack_from('<i',data,pos+size-4)[0]
   if obj in (215,397):
    assert makers==1,(obj,makers)
    values={'Starting epoch':9,'Only in scenario':0,'Unlocked by tech':0,'Unlocked by power':0,'Wood cost':0,'Stone cost':0,'Food cost':100 if obj==215 else 50,'Gold cost':0 if obj==215 else 75,'Iron cost':100 if obj==215 else 50,'Build time':50000 if obj==215 else 30000,'Last build object':63}
    for k,v in values.items():setval(pos,k,v)
    struct.pack_into('<i',data,pos+size,63)
    changed.append(obj)
   pos+=size+4*makers
 assert sorted(changed)==[215,397],changed
 world=bytearray((source/'dbworld.dat').read_bytes());assert struct.unpack_from('<i',world,2148)[0]==100;struct.pack_into('<i',world,2148,1000)
 dest=root/game/'Data'/'db';dest.mkdir(exist_ok=True)
 for name,content in [('dbtechtree.dat',data),('dbworld.dat',world)]:
  p=dest/name;b=back/p.relative_to(root);existed=p.exists()
  if existed:b.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,b)
  p.write_bytes(content);manifest.append(dict(path=str(p),backup=str(b),existed=existed))
 check=dat_read.read(dest/'dbtechtree.dat','dbtechtree',adjust=1,extra_count_field='Num of tech builders')
 for obj in (215,397):
  row=next(t for t in check if t['Object ID']==obj)
  assert row['extra']==[63] and row['Only in scenario']==0 and row['Starting epoch']==9
 print(game,': 1000 civ points; Cargo Truck and Staff Car in Siege Factory from WW1')
(back/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
Path('outputs/Registro-pontos-veiculos.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
print('Backup',back)
