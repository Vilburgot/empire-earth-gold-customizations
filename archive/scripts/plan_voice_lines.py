from pathlib import Path
import sys,json,re,io,wave
sys.path.insert(0,str(Path('work/ageofai-source/scripts/re').resolve()));import cem_export as c
out=Path('outputs/vozes-ee');sounds=json.loads(Path('work/sounds-aoc-rows.json').read_text());f,files=c.read_archive(r'C:\Games\GOG\Empire Earth Gold\Empire Earth\Data\data.ssa')
profiles=['dc1','dc2','dc3','nc1','nc2','nc3','dv1','dv2','dv3','kv1','kv2','kv3','wv1','wv2','wv3','fv1','fv2','fv3','jv3','nv3','dp1','dp2','dp3','dpr1','dpr2','dpr3','nm1','nm2']
texts={
 'worker':['Ready for the next task.','There is work to be done.','I will do my part.','You can count on me.','Always glad to help.'],
 'military':['We stand ready.','At your command.','We will see it through.','Our duty is clear.','You can rely on us.'],
 'priest':['May our faith guide us.','I bring words of peace.','There is hope for us all.','My faith will not waver.','Let wisdom lead the way.'],
 'prophet':['The signs are clear.','I have seen what is to come.','Our destiny awaits.','Heed the wisdom of the ages.','The future is in our hands.'],
 'medic':['Help is close at hand.','Every life matters.','I am ready to assist.','We will get through this.','Care and courage go together.']}
manifest=[]
for prefix in profiles:
 role='worker' if prefix.startswith(('dc','nc')) else 'prophet' if prefix.startswith('dpr') else 'priest' if prefix.startswith('dp') else 'medic' if prefix.startswith('nm') else 'military'
 selected=[]
 for n in files:
  stem=Path(n.replace('\\','/')).stem
  if not stem.startswith(prefix) or not n.endswith('.wav') or any(x in stem for x in ['grunt','scream']):continue
  raw=c.read_file(f,files[n]);p=out/'referencias-originais'/Path(n.replace('\\','/')).name;p.write_bytes(raw)
  with wave.open(io.BytesIO(raw)) as w:duration=w.getnframes()/w.getframerate()
  selected.append(dict(path=str(p.resolve()),duration=duration))
 if not selected:continue
 ids=[s['index'] for s in sounds if Path(s['path'].replace('\\','/')).stem.lower().startswith(prefix) and not any(x in s['path'].lower() for x in ['grunt','scream'])]
 manifest.append(dict(profile=prefix,role=role,language='en',references=selected,original_sound_ids=ids,lines=[dict(text=text,path=str((out/'novas-falas'/f'{prefix}-{i+1}.wav').resolve())) for i,text in enumerate(texts[role])]))
(out/'Plano-de-falas.json').write_text(json.dumps(manifest,indent=2),encoding='utf8');print(len(manifest),'voice profiles;',sum(len(p['lines']) for p in manifest),'new lines planned; voices unchanged in prehistoric grunt-only responses.')
