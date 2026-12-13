from pathlib import Path
import sys,struct,json,hashlib,math
sys.path.insert(0,str(Path('work/ageofai-source/scripts/re').resolve()));import dat_read
root=Path(r'C:\Games\GOG\Empire Earth Gold');changes=[]
def fields(name):
 out={};seen={};pos=0
 for k,n,t in dat_read.layout(name):
  seen[k]=seen.get(k,0)+1;k=k if seen[k]==1 else f'{k} #{seen[k]}';out[k]=(pos,n,t);pos+=n
 return out,pos
for game,dats,kind in [('Empire Earth','work/ageofai-source/local/games/ee/dats','ee'),('Empire Earth - The Art of Conquest','work/dats-aoc','aoc')]:
 dat_read.DATS=str(Path(dats).resolve());db=root/game/'Data/db';obj=db/'dbobjects.dat';rows=dat_read.read(obj,'dbobjects');i=next(i for i,r in enumerate(rows) if r['ID']==397);car=rows[i];assert math.isclose(car['Speed'],.7,abs_tol=1e-6) and car['Updrade ID']==0
 up=db/'dbupgrade.dat';source=up if up.exists() else Path(f'work/db-{kind}/db/dbupgrade.dat');urs=dat_read.read(source,'dbupgrade');ud=bytearray(source.read_bytes());uf,us=fields('dbupgrade');newid=len(urs);assert all(r['ID']==i for i,r in enumerate(urs));row=bytearray(ud[4:4+us])
 name=b'Staff Car Speed';row[:100]=name+b'\0'*(100-len(name))
 for k,(off,n,t) in uf.items():
  if t=='FLOAT':struct.pack_into('<f',row,off,0)
 for k,v in [('Speed mult',1/18),('Speed cost mult',.65),('Max upgrades per stat',3),('ID',newid),('Sequence number',max(r['Sequence number'] for r in urs)+1),('<It seems a starting epoch>',9)]:
  off,n,t=uf[k];struct.pack_into('<f' if t=='FLOAT' else '<i',row,off,v)
 ud+=row;struct.pack_into('<I',ud,0,newid+1)
 od=bytearray(obj.read_bytes());of,os=fields('dbobjects');struct.pack_into('<f',od,4+i*os+of['Speed'][0],.9);struct.pack_into('<i',od,4+i*os+of['Updrade ID'][0],newid)
 up.write_bytes(ud);obj.write_bytes(od);after=dat_read.read(obj,'dbobjects')[i];u=dat_read.read(up,'dbupgrade')[-1]
 assert after['Updrade ID']==u['ID'] and u['Max upgrades per stat']==3
 display=[round(20*(after['Speed']+level*max(.05,after['Speed']*u['Speed mult']))) for level in range(4)];assert display==[18,19,20,21]
 assert all(after[k]==car[k] for k in car if k not in ['Speed','Updrade ID']);changes.append(dict(game=game,object=397,base_display_speed=18,display_levels=display,base_internal_speed=after['Speed'],speed_step=u['Speed mult'],max_improvements=3,upgrade_row=newid,cost_factor=u['Speed cost mult']))
Path('outputs/Staff-Car-velocidade-18-21.json').write_text(json.dumps(changes,indent=2),encoding='utf8');print(json.dumps(changes,indent=2))
