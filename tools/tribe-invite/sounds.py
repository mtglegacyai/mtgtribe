"""sounds.py DIR: the soft sounds of the film, made here (no samples): pop, ding, swish, click, knock. 48 kHz mp3."""
import sys,subprocess as sp,numpy as np
from scipy import signal
R=48000;D=sys.argv[1];T=lambda d:np.arange(int(d*R))/R;rng=np.random.default_rng(7);bp=lambda x,a,b:signal.sosfilt(signal.butter(2,[a,b],'bandpass',fs=R,output='sos'),x)
def out(n,x,pk):
    x=x/np.abs(x).max()*pk;k=int(.004*R);x[-k:]*=np.linspace(1,0,k);sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','1','-i','-','-b:a','192k',f'{D}/s_{n}.mp3'],input=x.astype('f4').tobytes(),check=True)
t=T(.16);f=320+520*np.exp(-((t-.03)/.022)**2)+180*(1-np.exp(-t/.02));out('pop',np.sin(2*np.pi*np.cumsum(f)/R)*np.minimum(1,t/.003)*np.exp(-t/.035),.8)
t=T(1.3);out('ding',sum(a*np.sin(2*np.pi*1046.5*m*t)*np.exp(-t/d) for m,a,d in((1,1,.42),(2,.35,.28),(3.01,.16,.16),(1.5,.3,.34)))*np.minimum(1,t/.002),.7)
d=.62;t=T(d);n=rng.standard_normal(len(t));y=np.zeros(len(t));B=480
for i in range(0,len(t),B):
    k=i/len(t);c=420+2100*np.sin(np.pi*min(1,k*1.05))**1.5;j=max(0,i-2400);y[i:i+B]=bp(n[j:i+B],c*.6,c*1.7)[i-j:]
out('swish',y*np.sin(np.pi*np.minimum(1,t/d))**2.2,.7)
t=T(.05);out('click',bp(rng.standard_normal(len(t)),1500,5200)*np.exp(-t/.006)+.5*np.sin(2*np.pi*900*t)*np.exp(-t/.008),.7)
t=T(.3);out('knock',(np.sin(2*np.pi*165*t)*np.exp(-t/.05)+.5*np.sin(2*np.pi*410*t)*np.exp(-t/.018)+.2*bp(rng.standard_normal(len(t)),800,2500)*np.exp(-t/.006)),.8)
