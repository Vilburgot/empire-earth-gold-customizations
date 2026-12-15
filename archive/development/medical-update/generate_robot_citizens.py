from pathlib import Path
import os,json,time,hashlib
W=Path(__file__).resolve().parents[1];OUT=W/'outputs/new-horizons-2.5/audio';OUT.mkdir(exist_ok=True)
os.environ.update(HF_HOME=str(W/'work/voice-model-cache'),HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',HF_HUB_DISABLE_XET='1')
import torch,numpy as np,soundfile as sf,librosa
from scipy.signal import butter,sosfilt
from chatterbox.tts_turbo import ChatterboxTurboTTS
torch.set_num_threads(4);model=ChatterboxTurboTTS.from_pretrained(device='cpu',nano=True)
plans=[('robot-male','dc3',['Awaiting your command.','Coordinates received.','Work sequence engaged.']),('robot-female','nc3',['Systems ready for your command.','Coordinates confirmed.','Beginning the assigned task.'])]
report=[]
for profile,ref,lines in plans:
    model.prepare_conditionals(str(W/f'outputs/vozes-aldeoes/references-local-only/{ref}-conditioning.wav'))
    for index,text in enumerate(lines,1):
        start=time.time();torch.manual_seed(25900+len(report))
        signal=model.generate(text,temperature=.6).squeeze().numpy()
        signal,_=librosa.effects.trim(signal,top_db=35)
        signal=librosa.resample(signal,orig_sr=24000,target_sr=22050)
        sr=22050;t=np.arange(len(signal))/sr
        filtered=sosfilt(butter(3,[160,4300],btype='bandpass',fs=sr,output='sos'),signal)
        delay=int(sr*.006);comb=np.concatenate([np.zeros(delay),filtered[:-delay]])
        result=(.82*filtered+.18*comb)*(.85+.15*np.cos(2*np.pi*72*t))
        rms=float(np.sqrt(np.mean(result*result)));peak=float(np.max(np.abs(result)))
        result*=min(.105/max(rms,1e-6),.88/max(peak,1e-6))
        result=np.concatenate([np.zeros(660),result,np.zeros(1100)])
        path=OUT/f'{profile}-{index}.wav';sf.write(path,result,22050,subtype='PCM_U8')
        row=dict(file=path.name,profile=profile,text=text,language='en',duration=len(result)/sr,generation_seconds=time.time()-start,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),synthesis='Chatterbox Nano, existing human citizen conditioning',processing='160–4300 Hz bandpass, 6 ms metallic comb, subtle 72 Hz modulation')
        report.append(row);(OUT/'manifest.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(row),flush=True)
print('PASS: six generated and robotized human speech clips',flush=True)
