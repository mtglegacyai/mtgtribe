"""Covers for the longer MTG TRIBE invite: python3 posting/thumbs.py STILLS_DIR OUT_DIR. Backgrounds come from still.js (the long table, one golden chair free)."""
import sys,os,base64,io
import json,subprocess,tempfile
from PIL import Image
S,O=sys.argv[1:3];R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..');os.makedirs(O,exist_ok=True)
b=lambda p:'data:image/%s;base64,'%p.rsplit('.',1)[1].replace('jpg','jpeg')+base64.b64encode(open(p,'rb').read()).decode()
FACE=b(R+'/assets/tribe/mtg-photo-720.jpg')
CSS='''*{box-sizing:border-box;margin:0}body{font-family:Inter,sans-serif;color:#fff;overflow:hidden;background:#120b06}#b{position:absolute;inset:0;background-size:cover}#s{position:absolute;inset:0}
.h{position:absolute;font-family:"Inter Display",Inter;font-weight:800;letter-spacing:-.035em;line-height:.98;text-shadow:0 .05em .2em rgba(0,0,0,.75)}.h b{color:#ffcf6b;font-weight:800}
.f{position:absolute;border-radius:50%;padding:.9%;background:linear-gradient(160deg,#fff0c4,#d9962c 45%,#7a4a12);box-shadow:0 20px 60px rgba(0,0,0,.6),0 0 80px rgba(255,190,90,.45)}.f img{width:100%;height:100%;border-radius:50%;display:block}
.k{position:absolute;font-weight:800;color:#ffe3a6;text-shadow:0 3px 14px #000;white-space:nowrap}.p{position:absolute;border-radius:99px;font-weight:800;color:#211303;background:linear-gradient(180deg,#ffe6ab,#eaa93c);white-space:nowrap;padding:.42em .9em;box-shadow:0 14px 44px rgba(0,0,0,.55),inset 0 3px 0 rgba(255,255,255,.6)}
.c{left:50%;transform:translateX(-50%);text-align:center}'''
def page(bg,w,h,body,shade): return f'<style>{CSS}</style><div id=b style="background-image:url({b(S+"/"+bg)})"></div><div id=s style="background:{shade}"></div>'+body
VSH='linear-gradient(180deg,rgba(14,8,4,.82),rgba(14,8,4,.55) 26%,rgba(14,8,4,0) 42%,rgba(14,8,4,0) 78%,rgba(14,8,4,.72))'
def tall(w,h,bg,top,fs,face,addr=True,ky=None,pb=90,sub='Free to join · on WhatsApp'):
    return page(bg,w,h,f'''<div class="f c" style="top:{top}px;width:{face}px;height:{face}px"><img src="{FACE}"></div>
<div class="h c" style="top:{top+face+26}px;font-size:{fs}px;width:{w}px">I Saved<br>You <b>A Seat.</b></div>'''+(f'<div class="p c" style="bottom:{pb}px;font-size:{fs*.4:.0f}px">mtgtribe.com/group</div><div class="k c" style="bottom:{pb+fs*.4*1.84+22:.0f}px;font-size:{fs*.29:.0f}px">{sub}</div>' if addr else ''),VSH)
def wide(addr=True,play=False):
    return page('wide.png',1920,1080,f'''<div class="k" style="left:90px;top:84px;font-size:46px">MTG TRIBE <i class=e style="font-style:normal">👑</i></div><div class="h" style="left:84px;top:{170}px;font-size:{184}px">I Saved<br>You <b>A Seat.</b></div>
<div class="f" style="left:90px;bottom:84px;width:330px;height:330px"><img src="{FACE}"></div><div class="k" style="left:462px;bottom:{268 if addr else 232}px;font-size:54px;color:#fff">An invite from MTG</div>'''+(f'<div class="p" style="left:456px;bottom:140px;font-size:60px">mtgtribe.com/group</div>' if addr else '<div class="k" style="left:462px;bottom:160px;font-size:46px">Free to join · on WhatsApp</div>'),
'linear-gradient(90deg,rgba(14,8,4,.9),rgba(14,8,4,.72) 38%,rgba(14,8,4,.12) 62%,rgba(14,8,4,0))')
J=[('1-Pinterest-pin-2x3',1000,1500,tall(1000,1500,'pin.png',52,172,232,pb=56)),
 ('2-Facebook-Reels-cover-9x16',1080,1920,tall(1080,1920,'tall.png',150,196,270,pb=225)),
 ('3-Telegram-status-9x16',1080,1920,tall(1080,1920,'tall.png',150,196,270,pb=225)),
 ('4-Instagram-Reels-cover-9x16',1080,1920,tall(1080,1920,'insta.png',285,176,230,pb=275)),
 ('5-YouTube-thumbnail-16x9',1280,720,wide()),('6-X-image-16x9',1600,900,wide()),
 ('7-WhatsApp-status-4x5',1080,1350,tall(1080,1350,'four.png',34,158,196,pb=44)),
 ('site-cover',1080,1920,tall(1080,1920,'site.png',110,190,280,False))]
T=tempfile.mkdtemp();L=[]
for n,w,h,html in J:
    open(f'{T}/{n}.html','w').write('<!doctype html><meta charset=utf-8>'+html);L.append([f'{T}/{n}.html',f'{T}/{n}.png']+([1920,1080] if w>h else [w,h]))
json.dump(L,open(T+'/j.json','w'));subprocess.run(['node',os.path.join(os.path.dirname(os.path.abspath(__file__)),'shot.js'),T+'/j.json'],check=True)
for n,w,h,_ in J:
    im=Image.open(f'{T}/{n}.png').convert('RGB')
    if im.size!=(w,h):im=im.resize((w,h),Image.LANCZOS)
    if n=='site-cover':im.resize((720,1280),Image.LANCZOS).save(O+'/mtg-tribe-whatsapp-community-invite-cover.webp',quality=82,method=6)
    else:im.save(f'{O}/MTG-TRIBE-invite-{n}.jpg',quality=92)
