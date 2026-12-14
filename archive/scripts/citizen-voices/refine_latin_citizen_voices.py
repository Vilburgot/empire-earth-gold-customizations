"""Latin pronunciation source followed by local reference-conditioned voice conversion."""
from pathlib import Path
import os,json,time,subprocess,hashlib
W=Path(__file__).resolve().parents[1];os.environ['HF_HOME']=str(W/'work/voice-model-cache');os.environ['HF_HUB_DISABLE_XET']='1'
import torch,numpy as np,soundfile as sf,librosa
from chatterbox.vc import ChatterboxVC
OUT=W/'outputs/vozes-aldeoes';plan=json.loads((OUT/'plan.json').read_text(encoding='utf8'))
espeak=next((W/'work/voice-tools/espeak-1.52.0').rglob('espeak-ng.exe'))
cache=W/'work/voice-model-cache/hub/models--ResembleAI--chatterbox-nano/snapshots/71ccd1d0081b430592cea481f4307e764e07bc64'
torch.set_num_threads(4);model=ChatterboxVC.from_local(cache,device='cpu');print('VC MODEL READY',flush=True);report=[]
for p in plan[:2]:
 ref=OUT/'references-local-only'/f'{p["profile"]}-conditioning.wav';model.set_target_voice(str(ref));x,_=sf.read(ref);target=min(.17,max(.05,float(np.sqrt(np.mean(x*x)))))
 for i,line in enumerate(p['lines']):
  start=time.time();source=OUT/'references-local-only'/f'{p["profile"]}-{i+1}-latin-source.wav'
  subprocess.run([str(espeak),'--path='+str(espeak.parent),'-v','la','-s','150','-p','55','-w',str(source),line['text']],check=True,capture_output=True)
  torch.manual_seed(89400+(0 if p['profile']=='dc0' else 100)+i)
  signal=model.generate(str(source)).squeeze().numpy();signal,_=librosa.effects.trim(signal,top_db=35);signal=np.concatenate([np.zeros(720),signal,np.zeros(1200)])
  gain=min(target/max(float(np.sqrt(np.mean(signal*signal))),1e-6),.95/max(float(np.max(np.abs(signal))),1e-6));signal*=gain
  signal=librosa.resample(signal,orig_sr=model.sr,target_sr=22050);dest=Path(line['path']);sf.write(dest,signal,22050,subtype='PCM_U8')
  row=dict(file=line['file'],text=line['text'],pronunciation='eSpeak NG 1.52.0, Latin voice, 150 words/minute',voice_conversion='Chatterbox S3Gen with original citizen references',duration=len(signal)/22050,seconds=time.time()-start,sha256=hashlib.sha256(dest.read_bytes()).hexdigest());report.append(row);(OUT/'latin-refinement.json').write_text(json.dumps(report,indent=2),encoding='utf8');print(json.dumps(row),flush=True)
print('LATIN REFINEMENT COMPLETE',len(report),flush=True)
