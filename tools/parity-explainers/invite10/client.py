"""The client cut of How To Invite Without Chasing (MTG, 29 Dec 2026: "Yes", to a version without his name and branding for the client pages).
The same film on the same clock, from FROM on: his recorded neutral greeting (the end of his first take for lead09, privately on R2: take_orig.wav and .json, copied into WORK) takes the place of "Hi, my
name is MTG ...", the board says WELCOME, the closing card has no signature, address or slogan, and no theme song plays. Only the first and the last
seconds are drawn again; every other picture is the one of his own film.   client.py voice WORK  |  client.py join WORK OUT.mp4   (between them: README, "The client cut")"""
import sys,os,json,subprocess as sp,numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__)); FROM=71/30; AT=2.75; A,B=7.6,283.0      # AT: his "Hi"; from A to B the frames are his film's own
VO=json.loads(open(H+'/words.js').read().split('=',1)[1].rstrip().rstrip(';')); W=sys.argv[2]
if sys.argv[1]=='voice':
    t,sr=sf.read(W+'/take_orig.wav'); ws=[w for w in json.load(open(W+'/take_orig.json'))['original_words'] if w['start_time']>199]; v,_=sf.read(W+'/voice-site.wav'); d=AT-ws[0]['start_time']
    s=VO['site']['words']; i=next(k for k,w in enumerate(s) if w[0]=='Have'); cut=int((s[i][1]-.25)*sr); out=v.copy(); out[:cut]=0
    x=t[int((ws[0]['start_time']+.08)*sr):int(min(len(t)/sr,ws[-1]['end_time']+.45)*sr)].copy(); f=int(.02*sr); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
    r=lambda y:np.sqrt((y[np.abs(y)>.02]**2).mean()); x*=min(1.4,max(.7,r(v[:int(6.4*sr)])/r(x))); a=int((AT+.08)*sr); assert a+len(x)<cut; out[a:a+len(x)]=x; sf.write(W+'/voice-client.wav',out,sr)
    txt="Hi, and thank you for taking the time to watch this video.".split()
    VO['client']=dict(words=[[q,round(w['start_time']+d,3),round(w['end_time']+d,3)] for q,w in zip(txt,ws)]+s[i:],end=VO['site']['end']); assert len(ws)==len(txt)
    open(H+'/words.js','w').write('/* every word of the narration and when it is said, in each cut (voice.py; client: client.py) */\nwindow.VOICE='+json.dumps(VO,ensure_ascii=False)+';\n'); print(VO['client']['words'][:13])
else:
    T=round((VO['client']['end']+VO['hold'])*30)/30; n0,n1,a,b=round(FROM*30),round(T*30),round(A*30),round(B*30); L=W+'/cl-all'; os.makedirs(L,exist_ok=True)
    for i in range(n0,n1):
        p=f"{W}/{'fr2' if a<=i<b else 'cl'}/f{i:05d}.jpg"; q=f'{L}/f{i-n0:05d}.jpg'; assert os.path.exists(p),p
        if not os.path.lexists(q): os.symlink(p,q)
    sp.run(['ffmpeg','-v','error','-y','-framerate','30','-i',L+'/f%05d.jpg','-ss',f'{FROM:.4f}','-i',W+'/mix-client.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,noise=alls=2:allf=t,format=yuv420p','-af','afade=t=in:d=0.35',
        '-c:v','libx264','-preset','medium','-crf','19','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',f'{T-FROM:.4f}',sys.argv[3]],check=True); print(n1-n0,'frames',T-FROM,'s')
