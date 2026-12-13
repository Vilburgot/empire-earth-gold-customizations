from pathlib import Path
import datetime, hashlib, json, shutil, struct
root=Path(r'C:\Games\GOG\Empire Earth Gold')
backup=root/('backup-menu-100-aldeoes-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
pattern=bytes.fromhex('4383fb1476d583450804817d08380200007cc5')
paths=[root/'Empire Earth'/'Empire Earth.exe',root/'Empire Earth - The Art of Conquest'/'EE-AOC.exe']
entries=[]
for p in paths:
 d=p.read_bytes()
 assert d.count(pattern)==1,(p,'unexpected binary')
 pos=d.index(pattern)+3
 entries.append((p,d,pos))
backup.mkdir()
manifest=[]
for p,d,pos in entries:
 rel=p.relative_to(root); dest=backup/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
 new=bytearray(d);new[pos]=100
 assert len(new)==len(d) and sum(a!=b for a,b in zip(new,d))==1
 p.write_bytes(new)
 assert p.read_bytes()==new
 manifest.append(dict(path=str(p),backup=str(dest),offset=pos,old=20,new=100,sha256_before=hashlib.sha256(d).hexdigest(),sha256_after=hashlib.sha256(new).hexdigest()))
 print(p.name,'list limit 20 -> 100; file offset',hex(pos))
(backup/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
Path('work/menu-patch-manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print('Backup:',backup)
