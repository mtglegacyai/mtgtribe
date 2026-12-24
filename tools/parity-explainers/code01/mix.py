"""The hero-style explainer: sound and joining. WORK is a folder outside the repo.
  mix.py voice WORK VIDEO SND   the narrator's own lines cut from Parity's 2:18 explainer (his track is dry: nothing under it), a soft bed
                                (m_2143f.wav, the Parity series' music) and soft sounds, all files we already have -> WORK/mix.wav
  mix.py join  WORK FRAMES OUT  averages the 8 moments of each whip-pan frame and encodes 1080p"""
import sys,os,re,json,subprocess as sp,glob
import numpy as np
W=os.path.abspath(sys.argv[2]); H=os.path.dirname(os.path.abspath(__file__)); js=open(H+'/stage/stage.js').read()
SEG=json.loads(re.search(r'const SEG=(\[\[.*?\]\]);',js).group(1).replace(',.',',0.')); T=float(re.search(r'const T=([\d.]+)',js).group(1))
S=lambda x:next(x-a+o for a,b,o in SEG if a-.3<=x<=b+.3)
if sys.argv[1]=='voice':
    V,D=sys.argv[3:5]; ins=[];fc=[];bus={'v':[],'m':[],'f':[]}
    def add(b,p,at,g,ss=None,d=None,fi=0,fo=0):
        i=len(ins); ins.append(p); f=f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo'
        if d: f+=f',atrim=start={ss or 0:.3f}:duration={d:.3f},asetpts=PTS-STARTPTS'
        if fi: f+=f',afade=t=in:d={fi}'
        if fo: f+=f',afade=t=out:st={d-fo:.3f}:d={fo}'
        fc.append(f+f',volume={g},adelay={int(max(0,at)*1000)}:all=1[a{i}]'); bus[b].append(f'[a{i}]')
    for a,b,o in SEG: add('v',V,o,1,a,b-a,.01,.02)
    M=D+'/m_2143f.wav'; o=T-19; st=6.6+((78-o-6.6)%.71982)
    add('m',M,0,.17,st,o+.75,.4,.75); add('m',M,o,.34,78,19,.75,.9)
    fx=lambda n,at,g:add('f',f'{D}/s_{n}.mp3',at,g)
    for x in (39.0,42.0,47.22,98.1): fx('whoosh',S(x)-.3,.085)
    fx('whoosh',S(108.0)-.1,.09)
    for x in (36.3,36.62,37.6,47.35,49.3,53.9,59.0,64.3,68.35,127.9,128.9,130.2): fx('pop',S(x)-.03,.17)
    for x in (62.1,62.3,101.38,102.48,103.83,105.18,106.75): fx('ding',S(x),.17)
    fx('boom',S(40.4)-.04,.13); fx('sweep',S(45.15)-.1,.15); fx('zip',S(45.55),.18); fx('sweep',S(51.15),.14); fx('sweep',S(55.45),.14); fx('sweep',S(64.6),.14)
    fx('ding',S(66.85),.24); fx('boom',S(77.05),.1); fx('ding',S(131.1),.2)
    for i in range(4): fx('swish',S(75.5)+i*.42,.14)
    # a silent base under every layer: without it amix drops the silence before a layer's first sound and the layer slides early (found by sync.py)
    mixb=lambda k,x='':f'anullsrc=r=48000:cl=stereo,atrim=0:{T}[z{k}];[z{k}]'+''.join(bus[k])+f'amix=inputs={len(bus[k])+1}:normalize=0:duration=longest{x}[{k}]'
    fc+=[mixb('v',f',highpass=f=60,apad=whole_dur={T}'),mixb('m'),mixb('f'),'[v]asplit=2[v1][k]','[m][k]sidechaincompress=threshold=0.03:ratio=3.5:attack=15:release=380:knee=4[md]',f'[v1][md][f]amix=inputs=3:normalize=0:duration=longest,apad=whole_dur={T},atrim=0:{T}[o]']
    cmd=['ffmpeg','-v','error','-y']+sum((['-i',p] for p in ins),[]); t=W+'/pre.wav'
    sp.run(cmd+['-filter_complex',';'.join(fc),'-map','[o]','-ar','48000',t],check=True)
    e=sp.run(['ffmpeg','-hide_banner','-i',t,'-af','loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(e[e.rindex('{'):e.rindex('}')+1])
    sp.run(['ffmpeg','-v','error','-y','-i',t,'-af',f"loudnorm=I=-15:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000',W+'/mix.wav'],check=True); print('mix.wav',T,'s from',j['input_i'],'LUFS')
else:
    from PIL import Image; F,O=sys.argv[3:5]
    for f in sorted(glob.glob(F+'/f*_0.jpg')):
        b=f[:-6]; a=np.mean([np.asarray(Image.open(f'{b}_{k}.jpg'),float) for k in range(8)],0); Image.fromarray((a+.5).astype('uint8')).save(b+'.jpg',quality=96)
    n=len([1 for f in os.listdir(F) if '_' not in f]); assert n==round(T*30),(n,T*30)
    sp.run(['ffmpeg','-v','error','-y','-framerate','30','-i',F+'/f%05d.jpg','-i',W+'/mix.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,noise=alls=3:allf=t,format=yuv420p','-c:v','libx264','-preset','fast','-crf','19','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(T),O],check=True); print(O,n,'frames')
