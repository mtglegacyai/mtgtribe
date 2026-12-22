import numpy as np, subprocess
from scipy.signal import butter, sosfiltfilt
SR=48000
def ld(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
v=ld('v3/qa3/stem_voice.wav'); b=ld('v3/qa3/stem_bed.wav')
sos=butter(4,[500,3000],'band',fs=SR,output='sos'); vb=sosfiltfilt(sos,v); bb=sosfiltfilt(sos,b)
W=int(0.4*SR); n=len(v)//W
def db(x): return 10*np.log10((x[:n*W].reshape(n,W)**2).mean(1)+1e-12)
V=db(vb)[8:n-10]; B=db(bb)[8:n-10]; talk=V>np.percentile(V,40)
print('bed 500-3k median %.1f loudest1%% %.1f | margin talking %.1f | loudest bed under median voice %.1f | swell %.1f'%(np.median(B),np.percentile(B,99),np.median(V[talk]-B[talk]),np.median(V[talk])-np.percentile(B,99),np.median(B[~talk])-np.median(B[talk])))
