"""Inside The Gap 1: sound and joining. WORK is a folder outside the repo.
  mix.py voice WORK HERO SND    whole sentences of Parity's narrator, cut from the hero video (dry track, 0 credits), the series' music
                                (m_2143f.wav, joined on the bar) one level under him, and soft sounds -> WORK/mix.wav
  mix.py join  WORK FRAMES OUT  averages the 8 moments of each whip-pan frame and encodes
  mix.py srt   OUT.srt          his words as subtitles
Voice cuts and their places: SEG in stage/kit.js; the cues of the pictures: CUE there."""
import sys,os,re,json,subprocess as sp,glob
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); js=open(H+'/stage/kit.js').read()
SEG=json.loads(re.search(r'const SEG=(\[\[.*?\]\]);',js).group(1)); VEND=float(re.search(r'const VEND=([\d.]+)',js).group(1)); T=round((VEND+1.5)*30)/30
S=lambda x:next(x-a+o for a,b,o in SEG if a-.8<=x<=b+.8)
B=[S(x) for x in (17.95,39.0,47.0,69.75,86.95,98.1,118.95)]                # the scene borders of stage.js
if sys.argv[1]=='voice':
    W,V,D=os.path.abspath(sys.argv[2]),*sys.argv[3:5]; ins=[];fc=[];bus={'v':[],'m':[],'f':[]}
    def add(b,p,at,g,ss=None,d=None,fi=0,fo=0):
        i=len(ins); ins.append(p); f=f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo'
        if d: f+=f',atrim=start={ss or 0:.3f}:duration={d:.3f},asetpts=PTS-STARTPTS'
        if fi: f+=f',afade=t=in:d={fi}'
        if fo: f+=f',afade=t=out:st={d-fo:.3f}:d={fo}'
        fc.append(f+f',volume={g},adelay={int(max(0,at)*1000)}:all=1[a{i}]'); bus[b].append(f'[a{i}]')
    for a,b,o in SEG: add('v',V,o,1,a,b-a,.012,.03)
    M=D+'/m_2143f.wav'; bar=.71982*4; o=T-19; j=23*bar; st=6.6+(-(o+6.6-78))%bar
    add('m',M,0,1,st,j+.06,.5,.06); add('m',M,j,1,st+3*bar,o-j+.75,.06,.75); add('m',M,o,1.8,78,19,.75,.9)
    fx=lambda n,at,g:add('f',f'{D}/s_{n}.mp3',at,g)
    for x in B: fx('whoosh',x-.3,.085)
    fx('ding',.35,.1); fx('pop',S(.8),.14); fx('pop',S(1.15),.14); fx('sweep',S(4.6),.13)
    for i in range(6): fx('pop',S(5.0)+i*.3,.09)
    for x in (18.5,18.62,20.4,20.8,21.2,21.7,23.1,23.76,24.66,25.38): fx('pop',S(x),.12)
    fx('ding',S(26.3),.12)
    for i in range(5): fx('pop',S(28.4)+i*.2,.11)
    fx('ding',S(30.48),.2); fx('typing',S(32.75),.07); fx('ding',S(33.7),.14); fx('pop',S(34.8),.14); fx('ding',S(36.3),.15)
    fx('boom',S(40.3),.12); fx('swish',S(43.0),.14); fx('swish',S(43.8),.14); fx('sweep',S(44.6),.12); fx('ding',S(45.32),.18)
    for x in (47.4,50.35,54.7,58.85,59.2): fx('pop',S(x),.16)
    fx('sweep',S(57.95),.13); fx('ding',S(62.04),.14); fx('ding',S(62.26),.14); fx('ding',S(65.25),.19); fx('boom',S(66.5),.11)
    fx('zip',S(71.38),.15)
    for i in range(4): fx('pop',S(74.0)+i*.38,.09)
    fx('zip',S(75.5),.17); fx('boom',S(75.92),.15); fx('pop',S(76.35),.14)
    fx('boom',S(87.3),.13)
    for x in (90.42,92.5,94.5,95.98): fx('pop',S(x)-.05,.16)
    fx('ding',S(93.6),.16); fx('ding',S(96.8),.17)
    for x in (101.3,102.75,103.9,105.2): fx('ding',S(x),.15)
    fx('zip',S(106.9),.15); fx('swish',S(120.45),.14); fx('sweep',S(121.95),.14)
    for i in range(6): fx('ding',S(123.8)+i*.4,.1)
    for x in (127.8,128.8,130.1): fx('pop',S(x),.15)
    fx('ding',S(131.2),.17); fx('pop',S(133.6),.1)
    # a silent base under every layer: without it amix drops the silence before a layer's first sound and the layer slides early (found by sync.py)
    mixb=lambda k,x='':f'anullsrc=r=48000:cl=stereo,atrim=0:{T}[z{k}];[z{k}]'+''.join(bus[k])+f'amix=inputs={len(bus[k])+1}:normalize=0:duration=longest{x}[{k}]'
    gain=f'0.17+0.13*max(0,min(1,(t-{VEND-.25})/.5))'   # one level under the voice from start to finish, a little up on the last bar
    fc+=[mixb('v',f',highpass=f=60,apad=whole_dur={T}'),mixb('m',f",volume='{gain}':eval=frame"),mixb('f'),'[v]asplit=2[v1][k]','[m][k]sidechaincompress=threshold=0.03:ratio=3.5:attack=15:release=380:knee=4[md]',f'[v1][md][f]amix=inputs=3:normalize=0:duration=longest,apad=whole_dur={T},atrim=0:{T}[o]']
    cmd=['ffmpeg','-v','error','-y']+sum((['-i',p] for p in ins),[]); t=W+'/pre.wav'
    sp.run(cmd+['-filter_complex',';'.join(fc),'-map','[o]','-ar','48000',t],check=True)
    e=sp.run(['ffmpeg','-hide_banner','-i',t,'-af','loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(e[e.rindex('{'):e.rindex('}')+1])
    sp.run(['ffmpeg','-v','error','-y','-i',t,'-af',f"loudnorm=I=-15:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000',W+'/mix.wav'],check=True); print('mix.wav',T,'s from',j['input_i'],'LUFS')
elif sys.argv[1]=='srt':
    ws=json.loads(re.search(r'WORDS=(\[\[.*\]\]);',open(H+'/stage/words.js').read()).group(1)); w=[[t,max(o,x-a+o),y-a+o] for a,b,o in SEG for t,x,y in ws if x>=a-.45 and y<=b+.2]; g=[[]]
    for x in w:
        if g[-1] and (x[1]-g[-1][-1][2]>.5 or len(' '.join(q[0] for q in g[-1]))+len(x[0])>62 or re.search(r'[.?!]$',g[-1][-1][0])): g.append([])
        g[-1].append(x)
    f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000); open(sys.argv[2],'w').write('\n'.join(f"{i+1}\n{f(q[0][1])} --> {f(min(q[-1][2]+.25,g[i+1][0][1]-.02 if i+1<len(g) else 999))}\n{' '.join(z[0] for z in q)}\n" for i,q in enumerate(g))); print(len(g),'subtitles')
else:
    from PIL import Image; W,F,O=os.path.abspath(sys.argv[2]),*sys.argv[3:5]
    for f in sorted(glob.glob(F+'/f*_0.jpg')):
        b=f[:-6]
        if os.path.exists(b+'.jpg'): continue
        a=np.mean([np.asarray(Image.open(f'{b}_{k}.jpg'),float) for k in range(8)],0); Image.fromarray((a+.5).astype('uint8')).save(b+'.jpg',quality=96)
    n=len([1 for f in os.listdir(F) if '_' not in f]); assert n==round(T*30),(n,T*30)
    sp.run(['ffmpeg','-v','error','-y','-framerate','30','-i',F+'/f%05d.jpg','-i',W+'/mix.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,noise=alls=3:allf=t,format=yuv420p','-c:v','libx264','-preset','fast','-crf','19','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',f'{T:.4f}',O],check=True); print(O,n,'frames')
