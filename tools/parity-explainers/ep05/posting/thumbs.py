"""The six posting thumbnails for Parity explainer 5, "This Is Not Crypto Trading" (MTG, 19 Dec 2026: "Make the posting pack"), in his order:
python3 tools/parity-explainers/ep05/posting/thumbs.py WORK
1 TikTok cover 9:16 (his address on every cover: never "link in bio"), 2 Pinterest pin 2:3 (1000 x 1500), 3 Facebook Reels cover 9:16,
4 Telegram status 9:16, 5 Instagram Reels cover 9:16 (the 3:4 grid middle, y 240 to 1680, holds everything that matters), 6 YouTube thumbnail 16:9,
7 X (Twitter) image 16:9, 1600 x 900 (MTG, 19 Dec 2026: "include twitter in the posting pack as well, from now going forward").
WORK holds keys/which.png (Papi holding the crystal ball and the tape measure on magenta; private bucket prenet-media,
parity-explainers/ep05/ep05-work.tgz). Papi is cut out here by a magenta key. Writes into this folder. No em or en dashes."""
import os, subprocess, sys, tempfile
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
W = os.path.abspath(sys.argv[1])
tmp = tempfile.mkdtemp()
f = lambda p: 'file://' + p
ANTON = f(os.path.join(REPO, 'tools', 'youtube-thumbnails', 'Anton-Regular.ttf'))
MANROPE = f(os.path.join(REPO, 'prenet', 'fonts', 'manrope-latin.woff2'))

# Papi, cut out of the key frame (magenta: min(R, B) - G is near 220 on the background, under 40 on him)
im = np.asarray(Image.open(os.path.join(W, 'keys', 'which.png')).convert('RGB')).astype(np.float32)
m = np.minimum(im[..., 0], im[..., 2]) - im[..., 1]
a = 1 - np.clip((m - 70) / 80, 0, 1)
M = np.array([255, 0, 255], np.float32)
F = np.where(a[..., None] > .05, (im - (1 - a[..., None]) * M) / np.maximum(a[..., None], .05), im)
rgba = np.dstack([np.clip(F, 0, 255), a * 255]).astype(np.uint8)
PAPI = os.path.join(tmp, 'papi.png'); Image.fromarray(rgba, 'RGBA').save(PAPI); PAPI = f(PAPI)

CSS = f"""
@font-face{{font-family:Anton;src:url({ANTON})}}
@font-face{{font-family:Manrope;font-weight:200 800;src:url({MANROPE}) format('woff2')}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:WPX;height:HPX;overflow:hidden;background:#041019}}
body{{position:relative;font-family:Manrope,sans-serif;color:#fff;-webkit-font-smoothing:antialiased;
  background:radial-gradient(110% 70% at 50% 40%,#16405a 0%,#0a2433 50%,#041019 100%)}}
.ab{{position:absolute}}
.mid{{position:absolute;left:0;right:0;text-align:center}}
.kick{{font:800 50px/1 Manrope;letter-spacing:.3em;color:#8fc9d6}}
.h1{{font:400 200px/.95 Anton;color:#fff;text-shadow:0 10px 40px rgba(0,0,0,.45)}}
.h2{{font:400 200px/.95 Anton;color:#ffd56b;text-shadow:0 0 60px rgba(255,213,107,.35)}}
.stamp{{display:inline-block;padding:12px 30px 6px;border-radius:18px;border:9px solid #ff5a5f;color:#ff5a5f;font:400 150px/1 Anton;
  background:rgba(20,6,8,.82);box-shadow:0 20px 60px rgba(0,0,0,.6);transform:rotate(-11deg)}}
.panel{{position:absolute;border-radius:44px;background:radial-gradient(85% 85% at 50% 30%,#2a7f8f 0%,#123c4f 55%,#071a24 100%);
  box-shadow:inset 0 0 0 6px #e9bd66,0 30px 80px rgba(0,0,0,.6),0 0 80px rgba(233,189,102,.25)}}
.papi{{position:absolute;filter:drop-shadow(0 24px 30px rgba(0,0,0,.45))}}
.badge{{position:absolute;display:flex;align-items:center;gap:14px;padding:14px 24px 14px 14px;border-radius:999px;font:800 44px/1 Manrope;
  background:rgba(4,16,25,.92);white-space:nowrap}}
.badge i{{font-style:normal;width:62px;height:62px;border-radius:50%;display:grid;place-items:center;font:800 40px/1 Manrope;color:#fff}}
.bad{{box-shadow:inset 0 0 0 4px #f05a5a;color:#ffb3b3}}.bad i{{background:#d8393b}}
.good{{box-shadow:inset 0 0 0 4px #3fd18d;color:#b9ffe0}}.good i{{background:#22b573}}
.url{{display:inline-block;padding:18px 34px;border-radius:999px;background:linear-gradient(180deg,#ffe08a,#e9b04a);color:#1d1400;
  font:800 50px/1 Manrope;box-shadow:0 16px 40px rgba(233,176,74,.5)}}
.sub{{font:800 44px/1.2 Manrope;color:#eef5f9}}
.sub b{{color:#ffd56b}}
"""

def tall():             # 1080 x 1920; everything that matters inside y 240 to 1680 (the Instagram grid)
    return f"""<div class="mid kick" style="top:262px">IS PARITY JUST</div>
<div class="mid h1" style="top:330px">CRYPTO</div>
<div class="mid h2" style="top:518px">TRADING?</div>
<div class="ab" style="left:640px;top:690px"><span class="stamp">NO.</span></div>
<div class="panel" style="left:90px;top:960px;width:900px;height:560px"></div>
<img class="papi" src="{PAPI}" style="left:92px;top:700px;width:896px;height:896px;clip-path:inset(0 0 72px 0 round 0 0 44px 44px)">
<div class="badge bad" style="left:60px;top:1370px"><i>&#10005;</i>GUESSES</div>
<div class="badge good" style="right:60px;top:1370px"><i>&#10003;</i>MEASURES</div>
<div class="mid" style="top:1560px"><span class="url">mtgtribe.com/parity</span></div>"""

def pin():              # 1000 x 1500
    return f"""<div class="mid kick" style="top:70px;font-size:44px">IS PARITY JUST</div>
<div class="mid h1" style="top:130px;font-size:176px">CRYPTO</div>
<div class="mid h2" style="top:296px;font-size:176px">TRADING?</div>
<div class="ab" style="left:600px;top:440px"><span class="stamp" style="font-size:128px">NO.</span></div>
<div class="panel" style="left:80px;top:690px;width:840px;height:520px"></div>
<img class="papi" src="{PAPI}" style="left:84px;top:446px;width:832px;height:832px;clip-path:inset(0 0 68px 0 round 0 0 44px 44px)">
<div class="badge bad" style="left:50px;top:1078px;font-size:40px"><i>&#10005;</i>GUESSES</div>
<div class="badge good" style="right:50px;top:1078px;font-size:40px"><i>&#10003;</i>MEASURES</div>
<div class="mid sub" style="top:1262px;font-size:40px">The crystal ball vs the <b>measuring tape</b></div>
<div class="mid" style="top:1344px"><span class="url" style="font-size:44px">mtgtribe.com/parity</span></div>"""

def yt():               # 1280 x 720
    return f"""<div class="panel" style="left:36px;top:250px;width:560px;height:430px"></div>
<img class="papi" src="{PAPI}" style="left:30px;top:96px;width:572px;height:572px;clip-path:inset(0 0 -4px 0 round 0 0 44px 44px)">
<div class="badge bad" style="left:24px;top:590px;font-size:34px;padding:10px 20px 10px 10px"><i style="width:48px;height:48px;font-size:30px">&#10005;</i>GUESSES</div>
<div class="badge good" style="left:356px;top:590px;font-size:34px;padding:10px 20px 10px 10px"><i style="width:48px;height:48px;font-size:30px">&#10003;</i>MEASURES</div>
<div class="ab" style="left:640px;right:30px;top:60px">
 <div class="kick" style="font-size:36px">IS PARITY JUST</div>
 <div class="h1" style="font-size:150px;margin-top:16px">CRYPTO</div>
 <div class="h2" style="font-size:150px">TRADING?</div>
</div>
<div class="ab" style="left:1040px;top:372px"><span class="stamp" style="font-size:96px">NO.</span></div>
<div class="ab sub" style="left:660px;top:520px;font-size:31px;white-space:nowrap">The crystal ball vs the <b>measuring tape</b></div>
<div class="ab" style="left:660px;top:582px"><span class="url" style="font-size:40px;padding:14px 28px">mtgtribe.com/parity</span></div>"""

NODE = r"""
const { chromium } = require('playwright');
(async () => {
  const [html, out, w, h] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 1 });
  await p.goto('file://' + html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  await p.screenshot({ path: out }); await b.close();
})();
"""
js = os.path.join(tmp, 'shot.js'); open(js, 'w').write(NODE)
env = dict(os.environ, NODE_PATH=subprocess.check_output(['npm', 'root', '-g'], text=True).strip())
def shoot(body, w, h, name):
    hp, op = os.path.join(tmp, name + '.html'), os.path.join(tmp, name + '.png')
    open(hp, 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS.replace("WPX", f"{w}px").replace("HPX", f"{h}px")}</style></head><body>{body}</body></html>')
    subprocess.run(['node', js, hp, op, str(w), str(h)], check=True, env=env)
    out = os.path.join(HERE, name + '.jpg'); q = 90
    while True:
        Image.open(op).convert('RGB').save(out, 'JPEG', quality=q, optimize=True, progressive=True)
        if os.path.getsize(out) < 230_000 or q <= 70: break
        q -= 4
    print(name, w, 'x', h, os.path.getsize(out) // 1024, 'KB')

N = 'Parity-Not-Crypto-Trading-'
shoot(tall(), 1080, 1920, N + '1-TikTok-cover-9x16')
shoot(pin(), 1000, 1500, N + '2-Pinterest-pin-2x3')
shoot(tall(), 1080, 1920, N + '3-Facebook-Reels-cover-9x16')
shoot(tall(), 1080, 1920, N + '4-Telegram-status-9x16')
shoot(tall(), 1080, 1920, N + '5-Instagram-Reels-cover-9x16')
shoot(yt(), 1280, 720, N + '6-YouTube-thumbnail-16x9')
shoot('<div style="position:absolute;left:0;top:0;width:1280px;height:720px;transform:scale(1.25);transform-origin:0 0">' + yt() + '</div>', 1600, 900, N + '7-X-Twitter-image-16x9')
