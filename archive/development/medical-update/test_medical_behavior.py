from pathlib import Path
import json,time,re,ctypes,struct,sys
W=Path(__file__).resolve().parents[1]
scope={'__file__':str(W/'work/new_horizons_validate_initiative.py')}
source=(W/'work/new_horizons_validate_initiative.py').read_text().split('reports=[]')[0].replace('start_epoch=0\\n','start_epoch=8\\n').replace('new-horizons-validation-','medical-behavior-')
exec(compile(source,scope['__file__'],'exec'),scope)
rows=scope['rows'];Session=scope['Session'];reports=[]
for base in [True,False]:
 s=Session(base)
 try:
  def units(p=1):return rows(s.send(f'newh list {p}'))
  def spawn(t,x,y,p=1):
   old={u['unit'] for u in units(p)};s.send(f'spawn {p} {t} {x} {y} 1');s.send('resume');s.wait(lambda:any(u['unit'] not in old and u['type']==t for u in units(p)),8);s.send('pause');return next(u for u in units(p) if u['unit'] not in old and u['type']==t)
  def advance(ms):
   now=int(re.search(r'time_ms=(\d+)',s.send('status'))[1]);s.send('resume');s.wait(lambda:int(re.search(r'time_ms=(\d+)',s.send('status'))[1])>=now+ms,ms/1500+10);s.send('pause')
  def info(u):return rows(s.send(f'newh info {u["unit"]}'))[0]
  man=next(u for u in units() if u['type']==32);x,y=man['x'],man['y']
  for u in s.units():s.send(f'goldmine initiative {u["unit"]} 0')
  hospital=spawn(62,x-8,y);amb=spawn(630,x+6,y+5)
  early=s.send(f'newh queue {hospital['unit']} 630');assert 'available=0' in early,early
  assert '->' in s.send('epochup 1')
  s.send('newh give 1 10000');reply=s.send(f'newh queue {hospital['unit']} 630');print('QUEUE',base,reply,flush=True)
  assert 'queueable=1' in reply,reply
  stocks=re.search(r'stock=(\d+),(\d+) after=(\d+),(\d+)',reply);assert int(stocks[1])-int(stocks[3])==500 and int(stocks[2])-int(stocks[4])==800,reply
  queue_reply=reply
  # A real production queue must complete without spawning the second ambulance through test commands.
  advance(70000);assert sum(u['type']==630 for u in units())==2
  patient=spawn(32,amb['x']+2,amb['y']);s.send(f'goldmine initiative {patient["unit"]} 0');s.send(f'newh hurt {patient["unit"]} 10');advance(6000)
  healed=info(patient)['hp'];assert healed>10,(healed,s.events[-10:]);print('HEAL',base,healed,flush=True)
  # Movement orders use the native move goal. Watch speed and HP over short intervals.
  s.send(f'newh hurt {patient["unit"]} 10');reply=s.send(f'move 1 {amb["x"]} {amb["y"]} 0 {amb["x"]+13} {amb["y"]}');print('MOVE',reply,flush=True)
  advance(500);moving=info(amb);hp0=info(patient)['hp'];advance(1000);hp1=info(patient)['hp'];assert float(moving['speed'])>.01,(moving,reply);assert hp1==hp0,(hp0,hp1,moving)
  s.send(f'newh stop {amb["unit"]}');advance(500)
  # Existing ambulance changes its graphic as the civilization reaches Digital age.
  graphics=[info(amb)['gfx']]
  for epoch in [10,11,12]:
   print(s.send('epochup 1'),flush=True);graphics.append(info(amb)['gfx'])
  assert graphics[0]==graphics[1]==graphics[2] and graphics[3]!=graphics[0],graphics
  s.send(f'goldmine select {amb["unit"]}');advance(700);s.send('shot AmbulanceFuture'+('EE' if base else 'AoC'))
  name='NHMedicalTest'+str(time.time_ns());s.send('save '+name);s.wait(lambda:(s.game/'Data/Saved Games'/f'{name}.ees').exists(),15)
  result=dict(game='ee' if base else 'aoc',queue=queue_reply,healing_from_10=healed,moving_hp=[hp0,hp1],graphics=graphics,save=name,checks=['native hospital production completed','stationary healing','no healing during observed movement','Digital graphic transition'])
  reports.append(result);print('PASS',json.dumps(result),flush=True)
 finally:s.close()
(W/'outputs/new-horizons-2.5/medical-behavior.json').write_text(json.dumps(reports,indent=2))
