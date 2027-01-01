"""The longer film's words and voice, joined from the first film and the new take. make.py OLD_WORK NEW_WORK: writes words.js here and NEW_WORK/w/voice-site.wav"""
import sys,json,os
import numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__)); J=lambda p:json.loads(open(p).read().split('=',1)[1].rstrip().rstrip(';'))
SEG=[('o',0,1414),('n',238,951),('o',1414,1830),('n',951,1508),('o',1830,3310),('o',3385,3789),('n',1508,2635),('n',2635,3411),('o',3789,5144)]
if __name__=='__main__':
    O,N=J(H+'/../words.js')['site'],J(H+'/../more/words.js')['site']; W=[]; f=0; r=48000; out=[]
    vo,_=sf.read(sys.argv[1]+'/voice-site.wav'); vn,_=sf.read(sys.argv[2]+'/voice-site.wav'); vo=vo if vo.ndim==1 else vo[:,0]; vn=vn if vn.ndim==1 else vn[:,0]; g=10**(.4/20)
    for k,a,b in SEG:
        for w in (O if k=='o' else N)['words']:
            if a/30<=w[1]<b/30: W.append([w[0],round(w[1]-a/30+f/30,3),round(w[2]-a/30+f/30,3)])
        x=(vo if k=='o' else vn*g); x=np.pad(x,(0,max(0,int(b*1600-len(x)))))[a*1600:b*1600].copy(); q=480; print(k,a,b,'edges',*['%.4f'%np.sqrt((y**2).mean()) for y in(x[:4800],x[-4800:])])
        x[:q]*=np.linspace(0,1,q); x[-q:]*=np.linspace(1,0,q); out.append(x); f+=b-a
    os.makedirs(sys.argv[2]+'/w',exist_ok=True); sf.write(sys.argv[2]+'/w/voice-site.wav',np.concatenate(out).astype('f4'),r)
    json_={'site':{'words':W,'end':round(O['end']-3789/30+6887/30,3)},'hold':5.2,'theme':.85}; open(H+'/words.js','w').write('window.VOICE='+json.dumps(json_,ensure_ascii=False)+';\n'); print(len(W),'words, end',json_['site']['end'],f,'frames')
