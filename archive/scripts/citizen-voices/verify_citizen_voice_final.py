from pathlib import Path
import os,json,wave,hashlib,re,difflib
W=Path(__file__).resolve().parents[1];os.environ['HF_HOME']=str(W/'work/voice-model-cache');os.environ['HF_HUB_DISABLE_XET']='1'
from faster_whisper import WhisperModel
import numpy as np,soundfile as sf
OUT=W/'outputs/vozes-aldeoes';plan=json.loads((OUT/'plan.json').read_text(encoding='utf8'));old={r['file']:r for r in json.loads((OUT/'verification.json').read_text(encoding='utf8'))}
model=WhisperModel('tiny',device='cpu',compute_type='int8',download_root=str(W/'work/voice-asr-cache'),cpu_threads=2);rows=[]
for p in plan:
 for line in p['lines']:
  path=Path(line['path']);digest=hashlib.sha256(path.read_bytes()).hexdigest()
  with wave.open(str(path)) as wav:fmt=(wav.getnchannels(),wav.getsampwidth(),wav.getframerate());duration=wav.getnframes()/wav.getframerate()
  signal,_=sf.read(path);rms=float(np.sqrt(np.mean(signal*signal)));peak=float(np.max(np.abs(signal)));assert fmt==(1,1,22050) and .3<duration<8 and .015<rms<.3 and peak<.99,(path,duration,rms,peak)
  if p['language']=='en':
   row=old[line['file']];assert row['sha256']==digest and row['english_transcript_pass'],row
  else:
   segments,_=model.transcribe(str(path),language='la',beam_size=4,condition_on_previous_text=False,vad_filter=False);recognized=' '.join(s.text.strip() for s in segments)
   norm=lambda s:' '.join(re.findall('[a-z]+',s.lower()))
   row=dict(file=line['file'],profile=p['profile'],language='la',expected=line['text'],translation_pt=line['translation_pt'],recognized=recognized,lexical_similarity=difflib.SequenceMatcher(None,norm(line['text']),norm(recognized)).ratio(),duration=duration,rms=rms,peak=peak,technical_pass=True,english_transcript_pass=None,latin_note='Pronunciation from eSpeak Latin, voice converted; ASR diagnostic does not certify historical pronunciation.',sha256=digest)
  rows.append(row);print(json.dumps(row),flush=True)
(OUT/'verification-final.json').write_text(json.dumps(rows,indent=2,ensure_ascii=False),encoding='utf8');print('FINAL PASS 64 technical checks; 48 English transcripts; 16 source-controlled Latin conversions.',flush=True)
