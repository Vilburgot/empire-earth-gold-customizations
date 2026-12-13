from pathlib import Path
import sys,struct,json
sys.path[:0]=[str(Path('work/python-libs').resolve()),str(Path('work/ageofai-source/scripts/re').resolve())]
import pefile,capstone,cem_export
ROOT=Path(r'${GAME_ROOT}')
def dis(addr,size=180,base=True):
 p=ROOT/('Empire Earth/Empire Earth.exe' if base else 'Empire Earth - The Art of Conquest/EE-AOC.exe')
 pe=pefile.PE(str(p)); data=pe.get_data(addr-pe.OPTIONAL_HEADER.ImageBase,size)
 return '\n'.join(f'{i.address:08x} {i.mnemonic} {i.op_str}' for i in capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32).disasm(data,addr))
def read_graphics(data):
 count=struct.unpack_from('<I',data)[0];pos=4;rows=[]
 for _ in range(count):
  start=pos;strings=[]
  for k in range(33):
   n=struct.unpack_from('<I',data,pos)[0];pos+=4
   assert n<1000,(pos,n)
   strings.append(data[pos:pos+n]);pos+=n
  fixed=data[pos:pos+716];pos+=716
  rows.append(dict(start=start,end=pos,strings=strings,fixed=fixed,name=fixed[:100].split(b'\0')[0].decode('latin1'),numbers=struct.unpack('<154i',fixed[100:])))
 assert pos==len(data),(pos,len(data))
 return rows
if __name__=='__main__':
 for game in ['Empire Earth','Empire Earth - The Art of Conquest']:
  f,files=cem_export.read_archive(ROOT/game/'Data/data.ssa');data=cem_export.read_file(f,files['db\\dbgraphics.dat']);f.close()
  rows=read_graphics(data);print(game,len(rows))
  Path('work/'+('graphics-ee.dat' if game=='Empire Earth' else 'graphics-aoc.dat')).write_bytes(data)
  for r in rows:
   if r['name'] in ['Citizen Paleo','Rock Thrower-paleo']:
    print(r['name'],r['numbers'][:6]);print([(k,s.decode('latin1').rstrip('\0')) for k,s in enumerate(r['strings']) if s.strip(b'\0')]);print(list(enumerate(r['numbers'][5:145])))
 print(dis(0x4d1f6a,530));print('ASSIGN\n'+dis(0x48c81c,360))
