"""Load genuine pre-update fixture saves and preserve their per-citizen policies."""
from pathlib import Path
import json, struct, hashlib
W=Path(__file__).resolve().parents[1]
scope={'__file__':str(W/'work/new_horizons_validate_initiative.py')};exec((W/'work/new_horizons_validate_initiative.py').read_text().split('reports=[]')[0],scope)
Session=scope['Session'];F=scope['F'];results=[]
for base,folder in [(True,'Empire Earth'),(False,'Empire Earth - The Art of Conquest')]:
    candidates=[]
    for side in (F/folder/'Data/Saved Games').glob('EEGCIni*.ageofai'):
        raw=side.read_bytes();p=40;blocks={}
        while p+40<=len(raw):
            tag=raw[p:p+32].split(b'\0')[0];size,layout=struct.unpack_from('<II',raw,p+32);p+=40
            blocks[tag]=raw[p:p+size];p+=size
        if b'g_tr_pay' in blocks and b'g_gold_policy' in blocks and side.with_suffix('.ees').exists():
            policies={serial:flags for serial,flags in struct.iter_unpack('<II',blocks[b'g_gold_policy']) if serial}
            if policies:candidates.append((side,policies))
    assert candidates,'No genuine pre-update policy save found'
    side,policies=sorted(candidates,key=lambda x:x[0].name)[-1]
    before=(hashlib.sha256(side.read_bytes()).hexdigest(),hashlib.sha256(side.with_suffix('.ees').read_bytes()).hexdigest())
    s=Session(base,side.with_suffix('.ees').name)
    try:
        found=[]
        for u in s.units():
            serial=u['unit']
            if serial not in policies:continue
            flags=policies[serial];expected_range=[10,15,20,30,40][(flags>>1)&7]
            assert u['initiative']==(0 if flags&1 else 1) and u['range']==expected_range,(u,flags)
            found.append(dict(serial=serial,initiative=u['initiative'],range=u['range']))
        assert len(found)>=2,found
    finally:s.close()
    assert before==(hashlib.sha256(side.read_bytes()).hexdigest(),hashlib.sha256(side.with_suffix('.ees').read_bytes()).hexdigest())
    results.append(dict(game='ee' if base else 'aoc',passed=True,previous_save_unchanged=True,policies=found))
    print('PASS old-save policy migration',folder,flush=True)
(W/'work/new-horizons-old-save-tests.json').write_text(json.dumps(results,indent=2)+'\n')
