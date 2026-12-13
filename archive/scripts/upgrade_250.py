from pathlib import Path
import datetime,re,shutil,json,hashlib
root=Path(r'C:\Games\GOG\Empire Earth Gold')
backup=root/('backup-aldeoes-250-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
pattern=bytes.fromhex('4383fb6476d583450804817d08380200007cc5')
edits=[]
for game,exe in [('Empire Earth','Empire Earth.exe'),('Empire Earth - The Art of Conquest','EE-AOC.exe')]:
 p=root/game/exe;d=p.read_bytes();assert d.count(pattern)==1,(p,'unexpected executable')
 pos=d.index(pattern)+1
 # cmp bl,250, unsigned jbe: unlike cmp ebx,imm8, 250 is not sign-extended to -6.
 new=d[:pos]+bytes.fromhex('80fbfa')+d[pos+3:]
 assert len(new)==len(d)
 edits.append((p,d,new))
 for p in (root/game/'Data'/'Random Map Scripts').rglob('*.rmv'):
  d=p.read_bytes();text=d.decode('latin1')
  matches=list(re.finditer(r'^PlaceUnit\s*\(\s*(?:Citizen|FemaleCitizen)\s*,\s*([-\d.]+)\s*,\s*([-\d.]+)[^\r\n]*',text,re.M))
  if not matches:continue
  assert len(matches)==100,(p,len(matches))
  occupied={(float(m[1]),float(m[2])) for m in matches};points=[]
  for r in (2.5,3,3.5,4,4.5,5):
   for side in range(4):
    for k in range(int(r*4)):
     a=-r+k*.5
     pt=[(a,-r),(r,a),(-a,r),(-r,-a)][side]
     if pt not in occupied:points.append(pt);occupied.add(pt)
  points=points[:150];assert len(points)==150
  extra='\r\n\r\n// Extra slots for the selected starting citizen count, up to 250.\r\n'
  extra+='\r\n'.join(f'PlaceUnit ({"Citizen" if i%2==0 else "FemaleCitizen"}, {x:g}, {y:g}, 0)' for i,(x,y) in enumerate(points))+'\r\n'
  pos=matches[-1].end();new=(text[:pos]+extra+text[pos:]).encode('latin1')
  assert len(re.findall(rb'^PlaceUnit\s*\(\s*(?:Citizen|FemaleCitizen)\s*,',new,re.M))==250
  edits.append((p,d,new))
assert len(edits)==8,len(edits)
backup.mkdir();manifest=[]
for p,d,new in edits:
 dest=backup/p.relative_to(root);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
 p.write_bytes(new);assert p.read_bytes()==new
 manifest.append(dict(path=str(p),backup=str(dest),sha256_before=hashlib.sha256(d).hexdigest(),sha256_after=hashlib.sha256(new).hexdigest()))
 print(p.relative_to(root))
(backup/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
Path('outputs/Registro-250-aldeoes.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print('Backup:',backup)
