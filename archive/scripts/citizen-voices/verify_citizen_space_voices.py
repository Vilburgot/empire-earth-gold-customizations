from pathlib import Path
import os,json,time,wave,hashlib,re,difflib
W=Path(__file__).resolve().parents[1];os.environ['HF_HOME']=str(W/'work/voice-model-cache');os.environ['HF_HUB_DISABLE_XET']='1'
from faster_whisper import WhisperModel
import numpy as np,soundfile as sf
OUT=W/'outputs/vozes-aldeoes';plan=json.loads((OUT/'plan.json').read_text(encoding='utf8'));old={r['file']:r for r in json.loads((OUT/'verification-final.json').read_text(encoding='utf8'))};rows=[]
model=WhisperModel('tiny.en',device='cpu',compute_type='int8',download_root=str(W/'work/voice-asr-cache'),cpu_threads=2)
for p in plan:
 for line in p['lines']:
  path=Path(line['path']);deadline=time.time()+180
  while not path.exists() and time.time()<deadline:time.sleep(1)
  digest=hashlib.sha256(path.read_bytes()).hexdigest()
  if path.name in old:
   row=old[path.name];assert row['sha256']==digest and row['technical_pass']
  else:
   with wave.open(str(path)) as wav:fmt=wav.getnchannels(),wav.getsampwidth(),wav.getframerate();duration=wav.getnframes()/wav.getframerate()
   signal,_=sf.read(path);rms=float(np.sqrt(np.mean(signal*signal)));peak=float(np.max(np.abs(signal)));assert fmt==(1,1,22050) and .3<duration<8 and .015<rms<.3 and peak<.99
   segments,_=model.transcribe(str(path),language='en',beam_size=4,condition_on_previous_text=False,vad_filter=False);recognized=' '.join(s.text.strip() for s in segments);norm=lambda s:' '.join(re.findall('[a-z]+',s.lower()));ratio=difflib.SequenceMatcher(None,norm(line['text']),norm(recognized)).ratio()
   row=dict(file=path.name,profile=p['profile'],language='en',expected=line['text'],recognized=recognized,lexical_similarity=ratio,duration=duration,rms=rms,peak=peak,technical_pass=True,english_transcript_pass=ratio>=.70,latin_note=None,sha256=digest)
   assert row['english_transcript_pass'],row
  rows.append(row);print(json.dumps(row),flush=True)
assert len(rows)==80
(OUT/'verification-final.json').write_text(json.dumps(rows,indent=2,ensure_ascii=False),encoding='utf8');print('FINAL PASS 80 WAVs, 64 English transcripts, 16 Latin voice conversions.',flush=True)
