"""sync.py MEDIA VA: is his voice where the pictures expect it? Compares the finished sound with voice-VA.wav (WORK is its folder), in 6 places, to the millisecond; then loudness."""
import sys,subprocess as sp,numpy as np,re
M,va,W=sys.argv[1:4]; rd=lambda p:np.frombuffer(sp.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-af','highpass=f=200','-f','f32le','-'],capture_output=True).stdout,'f4')
a,b=rd(M),rd(f'{W}/voice-{va}.wav'); print('length',round(len(a)/16000,3))
for t in np.linspace(5,len(b)/16000-8,6):
    i=int(t*16000); x=b[i:i+48000]; y=a[i-4000:i+52000]; n=len(x)+len(y); c=np.fft.irfft(np.fft.rfft(y,n)*np.conj(np.fft.rfft(x,n)),n)[:8000]; k=int(np.argmax(c)); print(f'{t:6.1f}s  {(k-4000)/16:+.1f} ms  match {c[k]/np.sqrt((x*x).sum()*(y[k:k+48000]**2).sum()):.2f}')
e=sp.run(['ffmpeg','-hide_banner','-i',M,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr[-900:]; print(re.findall(r'I:\s+(-?[\d.]+ LUFS)|Peak:\s+(-?[\d.]+ dBFS)|LRA:\s+([\d.]+ LU)',e))
