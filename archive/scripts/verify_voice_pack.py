from pathlib import Path
import os,json,re,time,difflib,wave
base=Path(__file__).resolve().parent.parent;os.environ['HF_HOME']=str(base/'work/voice-model-cache');os.environ['HF_HUB_DISABLE_XET']='1';os.environ['HF_HUB_DISABLE_SYMLINKS_WARNING']='1'
from faster_whisper import WhisperModel
m=WhisperModel('tiny.en',device='cpu',compute_type='int8',download_root=str(base/'work/voice-asr-cache'),cpu_threads=2);out=base/'outputs/vozes-ee';plan=json.loads((out/'Plano-de-falas.json').read_text());all_lines=[(p['profile'],line) for p in plan for line in p['lines']];seen={};deadline=time.time()+2400
norm=lambda s:' '.join(re.findall('[a-z]+',s.lower()))
while len(seen)<len(all_lines) and time.time()<deadline:
 for profile,line in all_lines:
  p=Path(line['path'])
  if str(p) in seen or not p.exists():continue
  try:
   with wave.open(str(p)) as w:duration=w.getnframes()/w.getframerate()
   segments,info=m.transcribe(str(p),language='en',beam_size=3,condition_on_previous_text=False,vad_filter=False);text=' '.join(s.text.strip() for s in segments);ratio=difflib.SequenceMatcher(None,norm(line['text']),norm(text)).ratio();row=dict(profile=profile,path=str(p),expected=line['text'],recognized=text,match=ratio,duration=duration,passed=ratio>=.66 and .3<duration<7);seen[str(p)]=row;(out/'Verificacao-falas.json').write_text(json.dumps(list(seen.values()),indent=2),encoding='utf8');print(json.dumps(row),flush=True)
  except Exception as e:print('Pending',p.name,str(e),flush=True)
 if len(seen)<len(all_lines):time.sleep(4)
print('CHECKED',len(seen),'failed',sum(not r['passed'] for r in seen.values()),flush=True)
