from pathlib import Path
import sys,struct,json,datetime,shutil
sys.path.insert(0,str(Path('work/ageofai-source/scripts/re').resolve()))
import dat_read
root=Path(r'C:\Games\GOG\Empire Earth Gold')
back=root/('backup-siege-roster-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'));back.mkdir();manifest=[]
def fieldmap(name):
 out={};seen={};pos=0
 for key,size,typ in dat_read.layout(name):
  seen[key]=seen.get(key,0)+1;k=key if seen[key]==1 else f'{key} #{seen[key]}'
  out[k]=(pos,size);pos+=size
 return out,pos
for game,kind in [('Empire Earth','ee'),('Empire Earth - The Art of Conquest','aoc')]:
 dat_read.DATS=str(Path('work/dats-aoc').resolve()) if kind=='aoc' else str(Path('work/ageofai-source/local/games/ee/dats').resolve())
 source=Path('work/db-'+kind)/'db';dest=root/game/'Data'/'db'
 fields,size=fieldmap('dbobjects');data=bytearray((source/'dbobjects.dat').read_bytes());rows=dat_read.read(source/'dbobjects.dat','dbobjects')
 roster=[(k,off) for k,(off,n) in fields.items() if k.startswith('dbtechtree.dat:0')][1:]
 for idx,r in enumerate(rows):
  if r['ID'] not in (63,68,395):continue
  pos=4+idx*size
  if r['ID'] in (68,395):
   for key,off in roster:
    if r[key] in (10100,1433):struct.pack_into('<i',data,pos+off,-1)
  else:
   empty=[off for key,off in roster if r[key]==-1];assert len(empty)>=2
   for off,tid in zip(empty,(10100,1433)):struct.pack_into('<i',data,pos+off,tid)
 f,bs=fieldmap('dbbuttons');buttons=bytearray((source/'dbbuttons.dat').read_bytes());brows=dat_read.read(source/'dbbuttons.dat','dbbuttons')
 for idx,r in enumerate(brows):
  if r['ID'] in (823,790):struct.pack_into('<i',buttons,4+idx*bs+f['Position'][0],9 if r['ID']==823 else 10)
 for name,content in [('dbobjects.dat',data),('dbbuttons.dat',buttons)]:
  p=dest/name;b=back/p.relative_to(root);exists=p.exists()
  if exists:b.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,b)
  p.write_bytes(content);manifest.append(dict(path=str(p),backup=str(b),existed=exists))
 factory=next(r for r in dat_read.read(dest/'dbobjects.dat','dbobjects') if r['ID']==63)
 assert {10100,1433}.issubset({v for k,v in factory.items() if k.startswith('dbtechtree.dat:0')})
 print(game,': roster contains Cargo Truck and Staff Car; buttons 9 and 10')
(back/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
Path('outputs/Registro-lista-Siege-Factory.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
print(back)
