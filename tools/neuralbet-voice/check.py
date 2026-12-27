"""Listens to every line by itself and writes what it hears next to what it should be: python check.py OUT_DIR/PAGE. A word heard as letters, a missing word or a line cut at the wrong breath shows at once."""
import json,sys,re,numpy as np,soundfile as sf
from faster_whisper import WhisperModel
f=sys.argv[1]; J=json.load(open(f+'.json')); x,sr=sf.read(f+'.wav'); M=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4)
for i,c in enumerate(J['cues']+[c for v in J['x'].values() for c in v]):
    y=x[int(c['a']*sr):int(c['b']*sr)]; y=np.concatenate([np.zeros(sr//3),y,np.zeros(sr//2)]); n=int(len(y)*16000/sr); z=np.interp(np.arange(n)*sr/16000,np.arange(len(y)),y).astype(np.float32)
    s,_=M.transcribe(z,beam_size=3,condition_on_previous_text=False); print(i,f"{c['b']-c['a']:.2f}s {20*np.log10(np.sqrt(np.mean(y**2))+1e-9):.0f}dB",'|',c['show'],'|',' '.join(q.text.strip() for q in s))
