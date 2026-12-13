from pathlib import Path
import sys,struct,datetime,shutil
sys.path.insert(0,str(Path('work/ageofai-source/scripts/re').resolve()))
import dat_read
root=Path(r'C:\Games\GOG\Empire Earth Gold');back=root/('backup-roster-count-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
for game,kind in [('Empire Earth','ee'),('Empire Earth - The Art of Conquest','aoc')]:
 dat_read.DATS=str(Path('work/dats-aoc').resolve()) if kind=='aoc' else str(Path('work/ageofai-source/local/games/ee/dats').resolve())
 fs={};seen={};size=0
 for key,n,typ in dat_read.layout('dbobjects'):
  seen[key]=seen.get(key,0)+1;k=key if seen[key]==1 else f'{key} #{seen[key]}'
  fs[k]=(size,n);size+=n
 p=root/game/'Data/db/dbobjects.dat';d=bytearray(p.read_bytes());rows=dat_read.read(p,'dbobjects')
 roster=[(k,off) for k,(off,n) in fs.items() if k.startswith('dbtechtree.dat:0 #')]
 b=back/p.relative_to(root);b.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,b)
 for i,r in enumerate(rows):
  if r['ID'] not in (63,68,395):continue
  values=[r[k] for k,off in roster if r[k]>=0]
  for j,(key,off) in enumerate(roster):struct.pack_into('<i',d,4+i*size+off,values[j] if j<len(values) else -1)
  struct.pack_into('<i',d,4+i*size+fs['Num techs it can build'][0],len(values))
  print(game,r['ID'],'count',r['Num techs it can build'],'->',len(values))
 p.write_bytes(d)
 check=dat_read.read(p,'dbobjects')
 for r in check:
  if r['ID'] in (63,68,395):assert r['Num techs it can build']==len([r[k] for k,off in roster if r[k]>=0])
print(back)
