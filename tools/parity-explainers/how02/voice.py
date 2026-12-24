"""How Does Arbitrage Work?: the voice. voice.py TAKE.wav take.json WORK
Cuts the one HeyGen reading only inside its silences, gives every sentence room to breathe (never longer than .75 s) and writes
WORK/voice-site.wav, WORK/voice-mtg.wav (48 kHz mono) and stage/words.js (every word and when it is said in each cut)."""
import sys,json,re,os,numpy as np,soundfile as sf
take,js,W=sys.argv[1:4]; H=os.path.dirname(os.path.abspath(__file__)); y,r=sf.read(take); assert r==48000
w=[[x['text'],x['start_time'],x['end_time']] for x in json.load(open(js))['original_words']]
text=open(H+'/script.txt').read(); paras=[re.sub(r'<[^>]+>','',p) for p in text.strip().split('\n\n')]
h=480; e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]); q=e<10**(-46/20)
def sil(a,b):                       # the longest silence between two words, in seconds of the take
    i,j=max(0,int(a*100)-4),int(b*100)+10; best=(0,0,0); k=i
    while k<j:
        if q[k]:
            n=k
            while n<len(q) and q[n]: n+=1
            if n-k>best[0]: best=(n-k,k/100,n/100)
            k=n
        k+=1
    return best[1:]
toks=[]; 
for pi,p in enumerate(paras):
    s=p.split()
    for i,t in enumerate(s): toks.append((t,pi,i==len(s)-1))
assert len(toks)==len(w),(len(toks),len(w))
for t,x in zip(toks,w): assert re.sub(r'\W','',t[0]).lower()==re.sub(r'\W','',x[0]).lower(),(t,x)
SLOW=range(3,7)                     # the worked example gets a little more air
def cut(ids,lead=.3):
    seg=[];t=lead;own=[]
    idx=[i for i,k in enumerate(toks) if k[1] in ids]
    start=sil(w[idx[0]-1][2],w[idx[0]][1])[1]-.05 if idx[0] else 0.2
    a=start
    for n,i in enumerate(idx):
        own.append(len(seg))
        if n==len(idx)-1: b=sil(w[i][2],w[i+1][1] if i+1<len(w) else len(y)/r-.2)[0]+.06 if i+1<len(w) else len(y)/r-.02; seg.append((a,b,t)); break
        j=idx[n+1]; end=toks[i][0][-1] in '.?!'; last=toks[i][2]
        if not end and j==i+1: continue
        s0=sil(w[i][2],w[i+1][1]); s1=s0 if j==i+1 else sil(w[j-1][2],w[j][1]); have=s0[1]-s0[0]
        want=.72 if last else (.58 if toks[i][1] in SLOW else .44); want=max(want,have) if j==i+1 else .72
        m0,m1=s0[0]+min(.09,have/2),s1[1]-min(.09,have/2); seg.append((a,m0,t)); t+=m0-a+want-min(.09,have/2)*2; a=m1
    T=seg[-1][2]+seg[-1][1]-seg[-1][0]; z=np.zeros(int((T+.5)*r))
    for a,b,o in seg:
        x=y[int(a*r):int(b*r)].copy(); f=int(.006*r); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); k=int(o*r); z[k:k+len(x)]+=x
    ws=[]
    for i,k in zip(idx,own):
        a,b,o=seg[k]; s0=max(o,w[i][1]-a+o); ws.append([toks[i][0],round(s0,3),round(max(s0+.1,min(w[i][2]-a+o,b-a+o)),3)])
    return z,ws,T
n=len(paras); res={}
for v,ids in (('site',[*range(n-2),n-2]),('mtg',[*range(n-2),n-1])):
    z,ws,T=cut(ids); sf.write(f'{W}/voice-{v}.wav',z,r); res[v]=dict(words=ws,end=round(T,3)); g=[(round(b[1]-a[2],2),a[0]) for a,b in zip(ws,ws[1:])]; print(v,round(T,2),'longest pauses',sorted(g)[-4:])
open(H+'/stage/words.js','w').write('/* every word of the narration and when it is said, in each cut (voice.py) */\nwindow.VOICE='+json.dumps(res,ensure_ascii=False)+';\n')
