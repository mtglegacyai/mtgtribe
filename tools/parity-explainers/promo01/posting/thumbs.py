"""The six posting pictures for Parity promo 1, "Spot The Difference", in MTG's order (never TikTok): python3 tools/parity-explainers/promo01/posting/thumbs.py WORK
1 Pinterest pin 2:3 (1000 x 1500), 2 Facebook Reels 9:16, 3 Telegram status 9:16, 4 Instagram Reels 9:16 (the 3:4 grid middle, y 240 to 1680, holds
everything), 5 YouTube 16:9, 6 X 1600 x 900. The cover plays the game: it never gives the answer away. No em or en dashes."""
import os, subprocess, sys, tempfile
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..')); W = os.path.abspath(sys.argv[1]); tmp = tempfile.mkdtemp()
f = lambda *p: 'file://' + os.path.join(*p)
CIN = f(W, 'clips', 'cover-frame.png'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(W, 'clips', 'cinema.mp4'), '-frames:v', '1', os.path.join(W, 'clips', 'cover-frame.png')], check=True)
PAPI = f(W, 'pf', 'find', '0004.webp'); BG = f(REPO, 'parity', 'img', 'parity-background.webp')
CSS = f"""
@font-face{{font-family:Anton;src:url({f(REPO, 'tools/youtube-thumbnails/Anton-Regular.ttf')})}}
@font-face{{font-family:Manrope;font-weight:200 800;src:url({f(REPO, 'prenet/fonts/manrope-latin.woff2')}) format('woff2')}}
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:WPX;height:HPX;overflow:hidden;background:#040b17}}
body{{position:relative;font-family:Manrope,sans-serif;color:#fff}}body:before{{content:"";position:absolute;inset:0;background:linear-gradient(rgba(4,11,23,.35),rgba(4,11,23,.6)),url({BG}) center/cover}}
.ab{{position:absolute}}.mid{{position:absolute;left:0;right:0;text-align:center}}.an{{font-family:Anton;font-weight:400;line-height:1;text-shadow:0 10px 34px rgba(0,0,0,.7);white-space:nowrap}}.g{{color:#ffd56b}}
.scr{{position:absolute;width:1000px;height:556px;border-radius:30px;overflow:hidden;box-shadow:0 26px 60px rgba(0,0,0,.6),0 0 0 5px rgba(127,211,224,.5);transform-origin:0 0}}
.scr img{{position:absolute;width:1280px;height:960px;left:-140px;top:-258px}}
.board{{position:absolute;left:108px;top:19px;width:791px;height:153px;background:linear-gradient(180deg,#081a35,#0a2145);display:flex;align-items:center;justify-content:space-between;padding:0 26px 0 30px}}
.q{{font:400 45px/1.14 Anton;color:#fff7df}}.pr{{display:flex;align-items:center;gap:18px;font:400 116px/1 Anton;color:#ffd56b}}.pr small{{font:800 40px/1 Manrope;padding:10px 14px;border-radius:12px;color:#04271a;background:#5be3a0}}
.papi{{position:absolute;filter:drop-shadow(0 22px 24px rgba(0,0,0,.6))}}
.cd{{position:absolute;border-radius:50%;background:#040b17;box-shadow:0 0 0 10px #ffd56b,0 0 0 20px #7fe3e0,0 16px 50px rgba(0,0,0,.7);font-family:Anton;text-align:center;color:#ffd56b}}
.url{{display:inline-block;border-radius:999px;background:linear-gradient(180deg,#ffe08a,#e9b04a);color:#1d1400;font-weight:800;line-height:1;box-shadow:0 16px 44px rgba(233,176,74,.5)}}"""
def scr(x, y, k, p): return f'<div class="scr" style="left:{x}px;top:{y}px;transform:scale({k})"><img src="{CIN}"><div class="board"><div class="q">WILL THIS MOVIE<br>BREAK THE RECORD?</div><div class="pr"><small>YES</small>{p}¢</div></div></div>'
T = 'SPOT THE <span class="g">DIFFERENCE</span>'
def tall(): return f"""<div class="mid an" style="top:262px;font-size:129px">{T}</div>{scr(40, 424, 1, 46)}{scr(40, 1000, 1, 48)}
<div class="cd" style="left:440px;top:776px;width:200px;height:200px;font-size:140px;line-height:196px">3</div><img class="papi" src="{PAPI}" style="left:650px;top:1186px;width:410px">
<div class="mid" style="top:1584px"><span class="url" style="font-size:54px;padding:20px 40px">mtgtribe.com/parity</span></div>"""
def pin(): return f"""<div class="mid an" style="top:50px;font-size:120px">{T}</div>{scr(50, 200, .9, 46)}{scr(50, 722, .9, 48)}
<div class="cd" style="left:408px;top:518px;width:184px;height:184px;font-size:130px;line-height:180px">3</div><img class="papi" src="{PAPI}" style="left:610px;top:886px;width:360px">
<div class="mid" style="top:1248px;font:800 42px/1.2 Manrope">Same question. Same night. <span class="g">What changed?</span></div><div class="mid" style="top:1344px"><span class="url" style="font-size:54px;padding:22px 44px">mtgtribe.com/parity</span></div>"""
def yt(): return f"""<div class="mid an" style="top:26px;font-size:150px">{T}</div>{scr(22, 214, .608, 46)}{scr(650, 214, .608, 48)}
<div class="cd" style="left:555px;top:300px;width:170px;height:170px;font-size:120px;line-height:166px">3</div><img class="papi" src="{PAPI}" style="left:905px;top:318px;width:400px">
<div class="ab an" style="left:34px;top:566px;font-size:70px">YOU'VE GOT <span class="g">3 SECONDS</span></div><div class="ab" style="left:34px;top:646px"><span class="url" style="font-size:42px;padding:12px 28px 14px">mtgtribe.com/parity</span></div>"""
JS = "const {chromium}=require('playwright');(async()=>{const [h,o,w,g]=process.argv.slice(2);const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:+w,height:+g}});await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:o});await b.close()})()"
js = os.path.join(tmp, 's.js'); open(js, 'w').write(JS); env = dict(os.environ, NODE_PATH=subprocess.check_output(['npm', 'root', '-g'], text=True).strip())
def shoot(body, w, h, name):
    hp, op = os.path.join(tmp, name + '.html'), os.path.join(tmp, name + '.png'); open(hp, 'w').write(f'<!doctype html><meta charset="utf-8"><style>{CSS.replace("WPX", f"{w}px").replace("HPX", f"{h}px")}</style><body>{body}</body>')
    subprocess.run(['node', js, hp, op, str(w), str(h)], check=True, env=env); out = os.path.join(HERE, name + '.jpg'); q = 90
    while True:
        Image.open(op).convert('RGB').save(out, 'JPEG', quality=q, optimize=True, progressive=True)
        if os.path.getsize(out) < 400_000 or q <= 74: break
        q -= 4
    print(name, w, 'x', h, os.path.getsize(out) // 1024, 'KB')
N = 'Parity-Spot-The-Difference-'
shoot(pin(), 1000, 1500, N + '1-Pinterest-pin-2x3')
for n in ('2-Facebook-Reels-cover-9x16', '3-Telegram-status-9x16', '4-Instagram-Reels-cover-9x16'): shoot(tall(), 1080, 1920, N + n)
shoot(yt(), 1280, 720, N + '5-YouTube-thumbnail-16x9')
shoot('<div style="position:absolute;left:0;top:0;width:1280px;height:720px;transform:scale(1.25);transform-origin:0 0">' + yt() + '</div>', 1600, 900, N + '6-X-Twitter-image-16x9')
