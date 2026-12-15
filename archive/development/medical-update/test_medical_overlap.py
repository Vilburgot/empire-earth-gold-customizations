from pathlib import Path
import json,time,re
W=Path(__file__).resolve().parents[1];scope={'__file__':str(W/'work/new_horizons_validate_initiative.py')}
source=(W/'work/new_horizons_validate_initiative.py').read_text().split('reports=[]')[0].replace('start_epoch=0\\n','start_epoch=9\\n').replace('new-horizons-validation-','medical-overlap-')
exec(compile(source,scope['__file__'],'exec'),scope);Session=scope['Session'];rows=scope['rows'];reports=[]
for base in [True,False]:
 s=Session(base)
 try:
  def units():return rows(s.send('newh list 1'))
  def spawn(t,x,y):
   ids={u['unit'] for u in units()};s.send(f'spawn 1 {t} {x} {y} 1');s.send('resume');s.wait(lambda:any(u['unit'] not in ids and u['type']==t for u in units()),8);s.send('pause');return next(u for u in units() if u['unit'] not in ids and u['type']==t)
  def advance(ms):
   now=int(re.search(r'time_ms=(\d+)',s.send('status'))[1]);s.send('resume');s.wait(lambda:int(re.search(r'time_ms=(\d+)',s.send('status'))[1])>=now+ms,ms/1500+10);s.send('pause')
  def hp(u):return rows(s.send(f'newh info {u["unit"]}'))[0]['hp']
  man=next(u for u in units() if u['type']==32);x,y=man['x'],man['y']
  hospital=spawn(62,x-8,y);amb=spawn(630,x-4,y+2);patient=spawn(32,x-5,y+1);s.send(f'goldmine initiative {patient["unit"]} 0')
  advance(3000);s.send(f'newh hurt {patient["unit"]} 10');advance(6000);overlap=hp(patient)
  assert 10<overlap<=45,overlap
  s.send(f'newh hurt {patient["unit"]} 10');s.send(f'move 1 {amb["x"]} {amb["y"]} 0 {amb["x"]+15} {amb["y"]}');advance(3000);moving=hp(patient)
  assert moving>10,moving
  result=dict(game='ee' if base else 'aoc',passed=True,overlapping_sources_hp_after_six_seconds=overlap,hospital_still_heals_while_ambulance_moves_hp_after_three_seconds=moving);reports.append(result);print(json.dumps(result),flush=True)
 finally:s.close()
(W/'outputs/new-horizons-2.5/medical-overlap.json').write_text(json.dumps(reports,indent=2))
