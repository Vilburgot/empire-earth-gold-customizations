from pathlib import Path
import sys,struct,json,datetime,shutil,hashlib
sys.path.insert(0,str(Path('work').resolve()))
from inspect_mining import read_graphics,ROOT
stamp=datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
backup=ROOT/('backup-mining-animation-recovery-'+stamp)
games=['Empire Earth','Empire Earth - The Art of Conquest']
targets=[ROOT/'ageofai.dll']
for game in games:
 targets += [ROOT/game/'ageofai.dll',ROOT/game/'Data/db/dbgraphics.dat',ROOT/game/'Data/db/dbcivpowers.dat']
state=[]
for p in targets:
 rel=p.relative_to(ROOT); exists=p.exists()
 if exists:
  dest=backup/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
 state.append(dict(path=rel.as_posix(),existed=exists,sha256=hashlib.sha256(p.read_bytes()).hexdigest() if exists else None))
backup.mkdir(parents=True,exist_ok=True)
(backup/'state.json').write_text(json.dumps(state,indent=2),encoding='utf8')
Path('work/mining-recovery-baseline.json').write_text(json.dumps(dict(root=str(ROOT),backup=str(backup),files=state),indent=2),encoding='utf8')
ps=["$ErrorActionPreference='Stop'", "if(Get-Process 'Empire Earth','EE-AOC' -ErrorAction SilentlyContinue){throw 'Feche o jogo antes de restaurar.'}",f"$root='{ROOT}'",f"$backup='{backup}'"]
for row in state:
 rel=row['path'].replace('/','\\')
 if row['existed']:ps.append(f"Copy-Item -LiteralPath (Join-Path $backup '{rel}') -Destination (Join-Path $root '{rel}') -Force")
 else:ps.append(f"if(Test-Path -LiteralPath (Join-Path $root '{rel}')){{Remove-Item -LiteralPath (Join-Path $root '{rel}')}}")
Path('outputs/Restaurar-antes-mineracao-animacao.ps1').write_text('\n'.join(ps)+'\n',encoding='utf8')
report=[]
for game,key in zip(games,['ee','aoc']):
 path=ROOT/game/'Data/db/dbgraphics.dat'
 data=path.read_bytes() if path.exists() else Path('work/graphics-'+key+'.dat').read_bytes()
 rows=read_graphics(data)
 donor=next(r for r in rows if r['numbers'][1]==54)
 target=next(r for r in rows if r['numbers'][1]==509)
 strings=target['strings'][:]
 # Auxiliary citizen models for carrying, mining and gathering; the main combat model stays intact.
 for k in range(7,32):
  if donor['strings'][k].strip(b'\0'):strings[k]=donor['strings'][k]
 fixed=bytearray(target['fixed'])
 # Serialized fields 134..203: the seven auxiliary animations, ten numeric fields each.
 fixed[368:648]=donor['fixed'][368:648]
 record=b''.join(struct.pack('<I',len(s))+s for s in strings)+fixed
 output=data[:target['start']]+record+data[target['end']:]
 after=read_graphics(output)
 assert len(after)==len(rows)
 for a,b in zip(rows,after):
  if a['numbers'][1]!=509:assert a['strings']==b['strings'] and a['fixed']==b['fixed']
 check=next(r for r in after if r['numbers'][1]==509)
 assert check['strings'][:7]==target['strings'][:7]
 assert check['fixed'][:368]==target['fixed'][:368]
 path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(output)
 report.append(dict(game=game,graphics=509,donor=54,sha256=hashlib.sha256(output).hexdigest(),animation_slots=[9,10,11],combat_preserved=True))
path=ROOT/games[1]/'Data/db/dbcivpowers.dat';data=bytearray(path.read_bytes())
assert struct.unpack_from('<i',data,1492)[0]==12
struct.pack_into('<i',data,1492,16);path.write_bytes(data)
Path('outputs/Mining-animation-database.json').write_text(json.dumps(dict(backup=str(backup),graphics=report,advanced_mining=16,normal_mining=12),indent=2),encoding='utf8')
print(backup);print(json.dumps(report,indent=2))
