"""python3 sync.py VIDEO HERO.mp4: finds each narrator line in the finished video and compares it with the picture plan."""
import re,json,os,sys,subprocess as sp,numpy as np
from scipy.signal import fftconvolve
rd=lambda p:np.frombuffer(sp.run(['ffmpeg','-v','error','-i',p,'-vn','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True,check=True).stdout,'<i2').astype(float)
o,a=rd(sys.argv[1]),rd(sys.argv[2]); js=open(os.path.dirname(os.path.abspath(__file__))+'/stage/kit.js').read(); bad=0
for s,e,at in json.loads(re.search(r"const SEG=(\[\[.*?\]\]);",js).group(1)):
    for x in ((s+.2,e-1.4) if e-s>3 else (s+.1,)):
        f=fftconvolve(o,a[int(x*16000):int((x+1.2)*16000)][::-1],'valid').argmax()/16000; w=x-s+at; bad+=abs(f-w)>.02; print(f'{x:7.2f} expected {w:6.2f} found {f:6.2f}')
sys.exit(1 if bad else 0)
