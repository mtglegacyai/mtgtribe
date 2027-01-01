"""The wide (16:9) and WhatsApp status (4:5) frames around the vertical film: python3 posting/frames.py STILLS_DIR WORK_DIR. The film is never cropped.
Writes wide-XX.png and four.png (a clear window where the film plays) and wide.txt, the list ffmpeg reads (posting/shapes.sh)."""
import sys,os,base64,json,subprocess
from PIL import Image,ImageDraw,ImageFilter
S,O=sys.argv[1:3];os.makedirs(O,exist_ok=True);HERE=os.path.dirname(os.path.abspath(__file__))
CH=[(0,'Burned before?|g:Still here.'),(16,'Meet|g:MTG'),(28,'What the|g:Tribe Is'),(39,"What's|g:Inside"),(47,'What We Do|g:Together'),(71,'Not Just|g:One Program'),(85,'The|g:Honest Part'),(103,'Why Not|g:One Seed?'),(117,'Websites|g:And Traffic'),(130,'Your Wallet,|g:Your Keys'),(141,'Start Your|g:Own Tribe'),(155,'It Works|g:Like A Gym'),(166,'It Starts|g:With Respect'),(204,'Never|g:Give Up'),(230,'Join|g:The Tribe'),(247,'Thank You|g:For Watching')]
END=274.7333
def bg(src,w,h,dim):
    im=Image.open(f'{S}/{src}').convert('RGB').resize((w,h)).filter(ImageFilter.GaussianBlur(14));im=Image.blend(im,Image.new('RGB',(w,h),(14,8,4)),dim);p=f'{O}/bg-{src}';im.save(p);return 'file://'+os.path.abspath(p)
CSS='*{box-sizing:border-box;margin:0}body{color:#fff;font-family:Inter;overflow:hidden}.w{position:absolute;border:5px solid #d9a24a;box-shadow:0 0 90px rgba(255,190,90,.35)}.p{position:absolute;border-radius:99px;font-weight:800;color:#211303;background:linear-gradient(180deg,#ffe6ab,#eaa93c);white-space:nowrap;padding:.4em .9em;box-shadow:0 14px 44px rgba(0,0,0,.5),inset 0 3px 0 rgba(255,255,255,.6)}.k{position:absolute;font-weight:800;color:#ffe3a6;white-space:nowrap}.h{position:absolute;font-family:"Inter Display";font-weight:800;letter-spacing:-.035em;line-height:1.02;white-space:nowrap}.h b{color:#ffcf6b}.s{position:absolute;display:flex;gap:9px}.s i{height:9px;border-radius:9px;background:rgba(255,255,255,.22);flex:1}.s i.on{background:#ffcf6b}'
WV=(1256,36,567,1008);FV=(208,20,664,1180)     # where the film sits: x, y, width, height
jobs=[];wb=bg('wide.png',1920,1080,.62);fb=bg('four.png',1080,1350,.5)
def page(n,w,h,b,v,body):
    x,y,a,c=v;open(f'{O}/{n}.html','w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}body{{background:url({b})}}</style><div class=w style="left:{x-5}px;top:{y-5}px;width:{a+10}px;height:{c+10}px;border-radius:35px"></div>'+body);jobs.append([os.path.abspath(f'{O}/{n}.html'),os.path.abspath(f'{O}/{n}.png'),w,h])
for k,(t,s) in enumerate(CH):
    a,c=s.split('|');page(f'wide-{k:02d}',1920,1080,wb,WV,f'<div class=k style="left:110px;top:150px;font-size:44px">MTG TRIBE 👑 <span style="color:#fff;font-weight:600">An invite from MTG</span></div><div class=h style="left:104px;top:300px;font-size:148px">{a}<br><b>{c[2:]}</b></div><div class=s style="left:110px;top:668px;width:980px">'+''.join(f'<i class="{"on" if i<=k else ""}"></i>' for i in range(len(CH)))+'</div><div class=p style="left:104px;top:760px;font-size:76px">mtgtribe.com/group</div><div class=k style="left:116px;top:925px;font-size:42px">Free to join · on WhatsApp</div>')
page('four',1080,1350,fb,FV,'<div class=p style="left:50%;transform:translateX(-50%);top:1222px;font-size:55px">mtgtribe.com/group</div>')
json.dump(jobs,open(f'{O}/j.json','w'));subprocess.run(['node',f'{HERE}/shot.js',f'{O}/j.json'],check=True)
def hole(p,v):
    im=Image.open(p).convert('RGBA');m=Image.new('L',(im.width*3,im.height*3),255);x,y,a,c=v;ImageDraw.Draw(m).rounded_rectangle((x*3,y*3,(x+a)*3-1,(y+c)*3-1),90,fill=0);im.putalpha(m.resize(im.size,Image.LANCZOS));im.save(p);return im
P=[hole(f'{O}/wide-{k:02d}.png',WV) for k in range(len(CH))];hole(f'{O}/four.png',FV)
L=['ffconcat version 1.0'];N=8;F=1/30
for k,(t,_) in enumerate(CH):
    e=CH[k+1][0] if k+1<len(CH) else END+1;st=t
    if k:
        for i in range(N):
            f=f'{O}/x-{k:02d}-{i}.png';Image.blend(P[k-1],P[k],(i+1)/(N+1)).save(f);L+=[f"file '{os.path.abspath(f)}'",f'duration {F:.6f}']
        st=t+N*F
    L+=[f"file '{os.path.abspath(O)}/wide-{k:02d}.png'",f'duration {e-st:.6f}']
L.append(L[-2]);open(f'{O}/wide.txt','w').write('\n'.join(L)+'\n')
