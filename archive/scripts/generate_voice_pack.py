import os,sys,json,time,io,math
from pathlib import Path
base=Path(__file__).resolve().parent.parent;os.environ['HF_HOME']=str(base/'work/voice-model-cache');os.environ['HF_HUB_DISABLE_XET']='1';os.environ['HF_HUB_DISABLE_SYMLINKS_WARNING']='1'
import torch,numpy as np,soundfile as sf,librosa
from chatterbox.tts_turbo import ChatterboxTurboTTS
out=base/'outputs/vozes-ee';(out/'novas-falas').mkdir(exist_ok=True);plan=json.loads((out/'Plano-de-falas.json').read_text());report=[]
torch.set_num_threads(4);model=ChatterboxTurboTTS.from_pretrained(device='cpu',nano=True);print('MODEL READY',flush=True)
for pi,p in enumerate(plan):
 waves=[];original_rms=[]
 for r in p['references']:
  x,sr=sf.read(r['path']);x=x.mean(axis=1) if x.ndim>1 else x;x=librosa.resample(x,orig_sr=sr,target_sr=24000);waves.extend([x,np.zeros(2400)]);original_rms.append(float(np.sqrt(np.mean(x*x))))
 ref=np.concatenate(waves)
 while len(ref)<24000*6:ref=np.concatenate([ref,ref])
 ref=ref[:24000*12].astype(np.float32);refpath=out/'referencias-originais'/f'{p["profile"]}-clone-ref.wav';sf.write(refpath,ref,24000,subtype='PCM_16');model.prepare_conditionals(str(refpath))
 target_rms=min(.17,max(.05,float(np.median(original_rms))));embed_ref=model.ve.embeds_from_wavs([ref],sample_rate=24000)[0]
 for i,line in enumerate(p['lines']):
  dest=Path(line['path']);start=time.time()
  if dest.exists():continue
  torch.manual_seed(43000+pi*10+i)
  wav=model.generate(line['text'],temperature=.7).squeeze().numpy();wav,_=librosa.effects.trim(wav,top_db=35);wav=np.concatenate([np.zeros(720),wav,np.zeros(1200)])
  rms=float(np.sqrt(np.mean(wav*wav)));wav*=min(target_rms/max(rms,1e-6),.95/max(float(np.max(np.abs(wav))),1e-6));
  emb=model.ve.embeds_from_wavs([wav.astype(np.float32)],sample_rate=24000)[0];sim=float(np.dot(emb,embed_ref)/(np.linalg.norm(emb)*np.linalg.norm(embed_ref)))
  wav=librosa.resample(wav,orig_sr=24000,target_sr=22050);sf.write(dest,wav,22050,subtype='PCM_U8')
  row=dict(profile=p['profile'],text=line['text'],path=str(dest),duration=len(wav)/22050,speaker_similarity=sim,seconds=time.time()-start);report.append(row);(out/'Geracao-resultados.json').write_text(json.dumps(report,indent=2),encoding='utf8');print(json.dumps(row),flush=True)
print('BATCH COMPLETE',len(report),flush=True)

