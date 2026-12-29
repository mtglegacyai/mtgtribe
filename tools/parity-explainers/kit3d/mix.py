"""Sound, joining, subtitles. mix.py FILM ...: FILM is a folder beside kit3d (its sfx.py says which soft sound falls on which word), WORK a folder outside the repo, VA site or mtg.
  mix.py FILM voice WORK VA SND       the narrator (voice-VA.wav), the series' music (m_2143f.wav, joined on the bar) under him, soft sounds on the pictures -> WORK/mix-VA.wav
  mix.py FILM join  WORK VA FRAMES OUT  averages the moments of each fast-travel frame and encodes
  mix.py FILM srt   VA OUT.srt        his words as subtitles"""
import sys,os,re,json,subprocess as sp,glob
import numpy as np
from concurrent.futures import ProcessPoolExecutor
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..',sys.argv.pop(1)) if len(sys.argv)>2 else None; VO=json.loads(open(H+'/words.js').read().split('=',1)[1].rstrip().rstrip(';'))
def setup(va):
    global W0,END,T
    W0=VO[va]['words']; END=VO[va]['end']; T=round((END+VO.get('hold',1.6 if va=='site' else 2.6))*30)/30
def w(k,a):
    c=[x for x in W0 if re.sub(r"[^a-z']",'',x[0].lower())==k]; b=min(c,key=lambda x:abs(x[1]-a)); assert abs(b[1]-a)<1.2,(k,a,b); return b[1]
def blur(b):   # the moments of one fast frame, averaged, then smeared sideways by the step between two of them so no ghosts show; what stands still (headline, labels) stays sharp
    from PIL import Image; from scipy.ndimage import uniform_filter1d as uf,gaussian_filter as gf,maximum_filter as mx
    f=sorted(glob.glob(b+'_?.jpg')); I=np.stack([np.asarray(Image.open(x),np.float32) for x in f]); a=I.mean(0); g=I[...,1][:,int(I.shape[1]*.35):int(I.shape[1]*.95):6]; g=g-g.mean((1,2),keepdims=True); n=g.shape[2]; L=0
    p,q=g[0],g[-1]; R=range(0,min(n//2,420),2); e=[min(np.abs(p[:,d:]-q[:,:n-d]).mean(),np.abs(q[:,d:]-p[:,:n-d]).mean()) for d in R]; L=int(R[int(np.argmin(e))]/(len(f)-1)*1.25)
    if L>2:
        m=gf(np.clip((I.std(0).max(2)-2)/6,0,1),3)[...,None]; h=int(I.shape[1]*.2); tx=(I[:,:h].std(0).max(2)<7)&(I[:,:h].min(0).mean(2)>95); m[:h]*=(1-gf(mx(tx.astype('f4'),9),1.5))[...,None]; k=lambda x:uf(uf(x,L,axis=1),max(2,L//3),axis=1); s=k(a*m)/np.maximum(k(m),.02); m=np.clip(m*1.6,0,1); a=a*(1-m)+s*m
    Image.fromarray((np.clip(a,0,255)+.5).astype('uint8')).save(b+'.jpg',quality=96,subsampling=0); return L
if __name__=='__main__' and sys.argv[1]=='voice':
    W,va,D=os.path.abspath(sys.argv[2]),*sys.argv[3:5]; setup(va); ins=[];fc=[];bus={'v':[],'m':[],'f':[]}
    def add(b,p,at,g,ss=None,d=None,fi=0,fo=0):
        i=len(ins); ins.append(p); f=f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo'
        if d: f+=f',atrim=start={ss or 0:.3f}:duration={d:.3f},asetpts=PTS-STARTPTS'
        if fi: f+=f',afade=t=in:d={fi}'
        if fo: f+=f',afade=t=out:st={d-fo:.3f}:d={fo}'
        fc.append(f+f',volume={g},adelay={int(max(0,at)*1000)}:all=1[a{i}]'); bus[b].append(f'[a{i}]')
    add('v',f'{W}/voice-{va}.wav',0,1)
    M=D+'/m_2143f.wav'; bar=.71982*4; th=None if va=='client' else VO.get('theme'); o=T-19 if not th else T-51.36+.6; n=23*bar; st=6.6+(-(o+6.6-78))%bar        # joined on the bar; the last piece ends the tune with the film
    pos=0; s0=st
    while pos<o-.01:
        d=min(n,o-pos); add('m',M,pos,1,s0,d+.06,.5 if pos==0 else .06,.06); pos+=d; s0=st+3*bar if s0==st else st
    if th: add('m',W+'/theme.wav',T-51.36,th,0,51.36,.8,0)      # MTG's own films: his closing track is the last 51.36 seconds
    else: add('m',M,o,1.8,78,19,.75,.9)
    fx=lambda n,at,g:add('f',f'{D}/s_{n}.mp3',at,g)
    exec(open(H+'/sfx.py').read(),dict(fx=fx,w=w,va=va,T=T,END=END,add=add,W=W,D=D))
    mixb=lambda k,x='':f'anullsrc=r=48000:cl=stereo,atrim=0:{T}[z{k}];[z{k}]'+''.join(bus[k])+f'amix=inputs={len(bus[k])+1}:normalize=0:duration=longest{x}[{k}]'   # a silent base, or amix slides the layer early
    gain=f'0.17+{.46 if th else .13}*max(0,min(1,(t-{END-.1})/.5))'
    fc+=[mixb('v',f',highpass=f=60,apad=whole_dur={T}'),mixb('m',f",volume='{gain}':eval=frame"),mixb('f'),'[v]asplit=2[v1][k]','[m][k]sidechaincompress=threshold=0.03:ratio=3.5:attack=15:release=380:knee=4[md]',f'[v1][md][f]amix=inputs=3:normalize=0:duration=longest,apad=whole_dur={T},atrim=0:{T}[o]']
    t=f'{W}/pre-{va}.wav'; sp.run(['ffmpeg','-v','error','-y']+sum((['-i',p] for p in ins),[])+['-filter_complex',';'.join(fc),'-map','[o]','-ar','48000',t],check=True)
    e=sp.run(['ffmpeg','-hide_banner','-i',t,'-af','loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(e[e.rindex('{'):e.rindex('}')+1])
    sp.run(['ffmpeg','-v','error','-y','-i',t,'-af',f"loudnorm=I=-15:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,alimiter=limit=.8:attack=2:release=60:level=disabled",'-ar','48000',f'{W}/mix-{va}.wav'],check=True); print('mix',va,T,'s from',j['input_i'],'LUFS')
elif __name__=='__main__' and sys.argv[1]=='srt':
    setup(sys.argv[2]); g=[[]]
    for x in W0:
        if g[-1] and (x[1]-g[-1][-1][2]>.5 or len(' '.join(q[0] for q in g[-1]))+len(x[0])>62 or re.search(r'[.?!]$',g[-1][-1][0])): g.append([])
        g[-1].append(x)
    f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000); open(sys.argv[3],'w').write('\n'.join(f"{i+1}\n{f(q[0][1])} --> {f(min(q[-1][2]+.25,g[i+1][0][1]-.02 if i+1<len(g) else 999))}\n{' '.join(z[0] for z in q)}\n" for i,q in enumerate(g))); print(len(g),'subtitles')
elif __name__=='__main__':
    W,va,F,O=os.path.abspath(sys.argv[2]),*sys.argv[3:6]; setup(va)
    todo=[f[:-6] for f in sorted(glob.glob(F+'/f*_0.jpg')) if not os.path.exists(f[:-6]+'.jpg')]
    with ProcessPoolExecutor(4) as P: list(P.map(blur,todo))
    n=len([1 for f in os.listdir(F) if '_' not in f]); assert n==round(T*30),(n,T*30)
    sp.run(['ffmpeg','-v','error','-y','-framerate','30','-i',F+'/f%05d.jpg','-i',f'{W}/mix-{va}.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,noise=alls=2:allf=t,format=yuv420p','-c:v','libx264','-preset','medium','-crf','19','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',f'{T:.4f}',O],check=True); print(O,n,'frames')
