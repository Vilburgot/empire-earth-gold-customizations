from pathlib import Path
import os,json,wave,re,difflib,hashlib
W=Path(__file__).resolve().parents[1];D=W/'outputs/new-horizons-2.5/audio'
os.environ.update(HF_HOME=str(W/'work/voice-model-cache'),HF_HUB_OFFLINE='1')
import numpy as np,soundfile as sf
from faster_whisper import WhisperModel
model=WhisperModel('tiny.en',device='cpu',compute_type='int8',download_root=str(W/'work/voice-asr-cache'),cpu_threads=2)
results=[];preview=[]
for row in json.loads((D/'manifest.json').read_text()):
    path=D/row['file']
    with wave.open(str(path)) as wav:fmt=(wav.getnchannels(),wav.getsampwidth(),wav.getframerate())
    signal,sr=sf.read(path);rms=float(np.sqrt(np.mean(signal*signal)));peak=float(np.max(np.abs(signal)))
    assert fmt==(1,1,22050) and .3<len(signal)/sr<8 and .02<rms<.25 and peak<.99
    segments,_=model.transcribe(str(path),language='en',beam_size=5,condition_on_previous_text=False,vad_filter=False)
    recognized=' '.join(s.text.strip() for s in segments);norm=lambda s:' '.join(re.findall('[a-z]+',s.lower()))
    ratio=difflib.SequenceMatcher(None,norm(row['text']),norm(recognized)).ratio()
    assert ratio>=.70,(row['text'],recognized,ratio)
    results.append(dict(file=path.name,expected=row['text'],recognized=recognized,lexical_similarity=ratio,rms=rms,peak=peak,format_pass=True,transcript_pass=True,sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    preview.extend([signal,np.zeros(sr//2)])
    print(results[-1],flush=True)
(D/'verification.json').write_text(json.dumps(results,indent=2)+'\n')
sf.write(D/'preview-all-six.wav',np.concatenate(preview),22050,subtype='PCM_16')
