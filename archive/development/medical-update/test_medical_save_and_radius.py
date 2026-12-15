from pathlib import Path
import json,time,re,ctypes,struct
W=Path(__file__).resolve().parents[1];scope={'__file__':str(W/'work/new_horizons_validate_initiative.py')}
source=(W/'work/new_horizons_validate_initiative.py').read_text().split('reports=[]')[0].replace('new-horizons-validation-','medical-reload-')
exec(compile(source,scope['__file__'],'exec'),scope);Session=scope['Session'];rows=scope['rows'];reports=[]
ns={'__file__':str(W/'work/test_citizen_voices_native.py')};exec((W/'work/test_citizen_voices_native.py').read_text().split('def run(base):')[0],ns);k=ns['k']
for old in json.loads((W/'outputs/new-horizons-2.5/medical-behavior.json').read_text()):
 base=old['game']=='ee';s=Session(base,old['save']+'.ees');h=None
 try:
  units=rows(s.send('newh list 1'));assert sum(u['type']==630 for u in units)==2
  h=k.OpenProcess(0x43a,False,s.proc.pid);assert h
  def read(addr,n):
   b=ctypes.create_string_buffer(n);assert k.ReadProcessMemory(h,addr,b,n,None),(hex(addr),n);return b.raw
  def integer(addr):return struct.unpack('<I',read(addr,4))[0]
  def real(addr):return struct.unpack('<f',read(addr,4))[0]
  pl=integer((0x918374 if base else 0x930db4)+4);u=integer(pl+0x450);records=[]
  for _ in range(1000):
   if not u:break
   td=integer(u+0x2c);typ=integer(td+(0x4b8 if base else 0x1bc))
   if typ in [62,630]:
    stats=integer(u+0x34);scale=real(stats+0x84);effects=[]
    for off in [0xe4,0xf8]:
     raw=struct.unpack('<5I',read(u+off,20));print('AE RAW',typ,hex(off),[hex(v) for v in raw],flush=True)
     a,b,c=raw[2:5]
     if a and a<=b<=a+400:
      for p in range(a,b,4):
       e=integer(p);template=integer(e+0x10);owner=integer(e+0x14)
       if owner==u:effects.append(dict(vtable=hex(integer(e)),radius=real(template+0x2c)*scale,level=integer(template+0x40)))
    records.append(dict(type=typ,unit=integer(u+0x24),scale=scale,effects=effects))
   u=integer(u+0xc)
  print('RADII',base,records,flush=True)
  assert records and all(r['effects'] for r in records),records
  radii=[r['effects'][0]['radius'] for r in records];assert len(set(radii))==1,records
  amb=next(u for u in units if u['type']==630)
  # The loaded vehicle remains selectable through the remaining future epochs.
  for epoch in range(12,14 if base else 15):
   s.send(f'goldmine select {amb["unit"]}');assert 'model=1' in s.send(f'newh info {amb["unit"]}')
   if epoch<(13 if base else 14):assert '->' in s.send('epochup 1')
  reports.append(dict(game=old['game'],save_reload=True,all_future_epochs=True,radius_equal=True,units=records))
 finally:
  if h:k.CloseHandle(h)
  s.close()
(W/'outputs/new-horizons-2.5/medical-reload-radius.json').write_text(json.dumps(reports,indent=2))
