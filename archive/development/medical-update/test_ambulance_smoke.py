from pathlib import Path
import json,sys,time,re
W=Path(__file__).resolve().parents[1]
source=W/'work/new_horizons_validate_initiative.py'
scope={'__file__':str(source)}
text=source.read_text().split('reports=[]')[0].replace('start_epoch=0\\n','start_epoch=9\\n').replace('new-horizons-validation-','ambulance-smoke-')
exec(compile(text,str(source),'exec'),scope)
Session=scope['Session'];results=[]
for base in [True,False]:
    s=Session(base)
    try:
        assert 'ambulance_hooks=1' in s.send('newh hooks')
        man=next(u for u in s.units() if u['type']==32);x,y=man['x'],man['y']
        before=scope['rows'](s.send('newh list 1'))
        reply=s.send(f'spawn 1 630 {x+4} {y+4} 1');print(reply,flush=True)
        s.send('resume');s.wait(lambda:any(u['type']==630 for u in scope['rows'](s.send('newh list 1'))),8);s.send('pause')
        current=scope['rows'](s.send('newh list 1'));amb=next(u for u in current if u['type']==630)
        info=s.send(f'newh info {amb["unit"]}');assert 'model=1' in info,info
        s.send(f'goldmine select {amb["unit"]}');s.send('vmouse 600 200');s.send('resume');time.sleep(1);s.send('pause')
        label='AmbulanceClassic'+('EE' if base else 'AoC');s.send('shot '+label)
        print(info,flush=True)
        # Spawn the hospital separately to inspect its actual training card.
        reply=s.send(f'spawn 1 62 {x-8} {y+1} 1');print(reply,flush=True)
        s.send('resume');s.wait(lambda:any(u['type']==62 for u in scope['rows'](s.send('newh list 1'))),8);s.send('pause')
        hospital=next(u for u in scope['rows'](s.send('newh list 1')) if u['type']==62)
        s.send(f'goldmine select {hospital["unit"]}');time.sleep(.7);s.send('shot HospitalAmbulance'+('EE' if base else 'AoC'))
        controls=s.send('controls');results.append(dict(game='ee' if base else 'aoc',passed=True,ambulance_info=info,hospital_controls=controls,ambulance=amb,hospital=hospital,man=man))
        print('PASS smoke',results[-1]['game'],flush=True)
    finally:s.close()
(W/'outputs/new-horizons-2.5/ambulance-smoke.json').write_text(json.dumps(results,indent=2)+'\n')
