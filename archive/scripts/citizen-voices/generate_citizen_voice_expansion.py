import os,sys,json,time
from pathlib import Path
W=Path(__file__).resolve().parents[1];os.environ['HF_HOME']=str(W/'work/voice-model-cache');os.environ['HF_HUB_DISABLE_XET']='1';os.environ['HF_HUB_DISABLE_SYMLINKS_WARNING']='1'
import torch,numpy as np,soundfile as sf,librosa
from chatterbox.tts_turbo import ChatterboxTurboTTS
OUT=W/'outputs/vozes-aldeoes';plan=json.loads((OUT/'plan.json').read_text(encoding='utf8'));report=json.loads((OUT/'generation.json').read_text()) if (OUT/'generation.json').exists() else []
torch.set_num_threads(4);model=ChatterboxTurboTTS.from_pretrained(device='cpu',nano=True);print('MODEL READY',flush=True)
for pi,p in enumerate(plan):
 samples=[];rmses=[]
 for r in p['references']:
  x,sr=sf.read(r['path']);x=x.mean(axis=1) if x.ndim>1 else x;x=librosa.resample(x,orig_sr=sr,target_sr=24000);samples.extend([x,np.zeros(2400)]);rmses.append(float(np.sqrt(np.mean(x*x))))
 reference=np.concatenate(samples)
 while len(reference)<24000*6:reference=np.concatenate([reference,reference])
 reference=reference[:24000*12].astype(np.float32);rp=OUT/'references-local-only'/f'{p["profile"]}-conditioning.wav';sf.write(rp,reference,24000,subtype='PCM_16');model.prepare_conditionals(str(rp))
 target=min(.17,max(.05,float(np.median(rmses))))
 for i,line in enumerate(p['lines']):
  dest=Path(line['path'])
  if dest.exists():continue
  start=time.time();torch.manual_seed(792600+pi*100+i)
  signal=model.generate(line['text'],temperature=.65).squeeze().numpy();signal,_=librosa.effects.trim(signal,top_db=35);signal=np.concatenate([np.zeros(720),signal,np.zeros(1200)])
  gain=min(target/max(float(np.sqrt(np.mean(signal*signal))),1e-6),.95/max(float(np.max(np.abs(signal))),1e-6));signal*=gain
  signal=librosa.resample(signal,orig_sr=24000,target_sr=22050)
  signal*=min(1.0,.94/max(float(np.max(np.abs(signal))),1e-6))
  sf.write(dest,signal,22050,subtype='PCM_U8')
  row=dict(profile=p['profile'],file=line['file'],text=line['text'],language=p['language'],seconds=time.time()-start,duration=len(signal)/22050);report.append(row);(OUT/'generation.json').write_text(json.dumps(report,indent=2),encoding='utf8');print(json.dumps(row),flush=True)
print('GENERATION COMPLETE',len(list((OUT/'audio').glob('*.wav'))),flush=True)
