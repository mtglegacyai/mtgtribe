"""The six posting thumbnails for "Everybody Sees The Game" (MTG, 18 Dec 2026: "Create the posting pack for the TikTok cut"), in his order:
python3 tools/parity-game/posting/thumbs.py WORK
1 TikTok cover 9:16 (his address, like every cover: never "link in bio", MTG 19 Dec 2026), 2 Pinterest pin 2:3 (1000 x 1500), 3 Facebook Reels cover 9:16,
4 Telegram status 9:16, 5 Instagram Reels cover 9:16 (the 3:4 grid middle, y 240 to 1680, holds everything that matters), 6 YouTube thumbnail 16:9.
WORK holds the key frames (khoop.png, krelax.png, kwide-a.png; private bucket prenet-media, parity-game/keys). Writes into this folder.
No em or en dashes."""
import os, subprocess, sys, tempfile
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
W = os.path.abspath(sys.argv[1])
f = lambda p: 'file://' + p
ANTON = f(os.path.join(REPO, 'tools', 'youtube-thumbnails', 'Anton-Regular.ttf'))
MANROPE = f(os.path.join(REPO, 'prenet', 'fonts', 'manrope-latin.woff2'))
HOOP, RELAX, WIDE = (f(os.path.join(W, n)) for n in ('khoop.png', 'krelax.png', 'kwide-a.png'))

CSS = f"""
@font-face{{font-family:Anton;src:url({ANTON})}}
@font-face{{font-family:Manrope;font-weight:200 800;src:url({MANROPE}) format('woff2')}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:WPX;height:HPX;overflow:hidden;background:#040e1d}}
body{{position:relative;font-family:Manrope,sans-serif;color:#fff;-webkit-font-smoothing:antialiased}}
.bg{{position:absolute;inset:-30px;background:url({WIDE}) center 40%/cover;filter:blur(9px) saturate(1.15) brightness(.5)}}
.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(4,14,29,.92) 0,rgba(4,14,29,.35) 30%,rgba(4,14,29,.35) 62%,rgba(4,14,29,.95) 100%)}}
.card{{position:absolute;border-radius:30px;overflow:hidden;box-shadow:0 0 0 4px rgba(255,213,107,.9),0 30px 70px rgba(0,0,0,.65),0 0 60px rgba(233,189,102,.3)}}
.card img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.ring{{position:absolute;border-radius:50%;box-shadow:0 0 0 7px #ffd56b,0 0 40px 10px rgba(255,213,107,.85),inset 0 0 30px rgba(255,213,107,.6)}}
.lab{{position:absolute;left:18px;bottom:18px;padding:10px 18px;border-radius:14px;background:rgba(4,14,24,.9);box-shadow:inset 6px 0 0 #e9bd66;font:800 26px/1 Manrope;letter-spacing:.06em}}
.lab b{{color:#ffd56b}}
.k{{font:800 40px/1 Manrope;letter-spacing:.02em;color:#e7eef4;text-shadow:0 4px 18px rgba(0,0,0,.8)}}
.h{{font:400 120px/.98 Anton;color:#ffd56b;text-shadow:0 8px 30px rgba(0,0,0,.75)}}
.chips{{display:flex;gap:14px;justify-content:center}}
.c{{padding:14px 22px;border-radius:16px;background:rgba(4,14,24,.92);font:800 40px/1 Manrope;box-shadow:inset 0 0 0 3px rgba(255,255,255,.2)}}
.c i{{font-style:normal;font-size:26px;letter-spacing:.08em;margin-right:10px}}
.yes{{box-shadow:inset 0 0 0 3px #46e0a8}}.yes i{{color:#46e0a8}}.no{{box-shadow:inset 0 0 0 3px #ff7a7a}}.no i{{color:#ff7a7a}}
.sum{{display:inline-block;padding:14px 26px;border-radius:999px;background:linear-gradient(180deg,#ffe08a,#e9b04a);color:#1d1400;font:800 34px/1 Manrope;box-shadow:0 12px 34px rgba(233,176,74,.5)}}
.url{{display:inline-block;padding:16px 30px;border-radius:999px;background:rgba(4,14,24,.92);box-shadow:inset 0 0 0 3px #ffd56b,0 0 30px rgba(255,213,107,.35);font:800 40px/1 Manrope;color:#fff}}
.url b{{color:#ffd56b}}
.mid{{position:absolute;left:0;right:0;text-align:center}}
"""

def tall(url):          # 1080 x 1920: TikTok (url=False), Facebook, Telegram, Instagram (url=True); the key parts inside y 240 to 1680
    low = (f'<div class="mid" style="top:1418px"><div class="chips"><span class="c yes"><i>YES</i>41&cent;</span><span class="c no"><i>NO</i>55&cent;</span></div></div>'
           + (f'<div class="mid" style="top:1512px"><span class="sum">Together 96&cent; &middot; Pays $1.00</span></div>'
              f'<div class="mid" style="top:1600px"><span class="url">mtgtribe.com<b>/parity</b></span></div>' if url else
              f'<div class="mid k" style="top:1530px;font-size:44px">Same event. <b style="color:#ffd56b">Two prices.</b></div>'))
    return f"""<div class="bg"></div><div class="sh"></div>
<div class="mid k" style="top:262px">Everybody sees the game.</div>
<div class="mid h" style="top:322px">Not Everybody<br>Sees The Market.</div>
<div class="card" style="left:70px;top:600px;width:620px;height:760px;transform:rotate(-3deg)"><img src="{HOOP}" style="object-position:38% 38%"><div class="lab">THE <b>FINAL</b> SHOT</div></div>
<div class="ring" style="left:192px;top:858px;width:250px;height:250px"></div>
<div class="card" style="left:600px;top:770px;width:420px;height:560px;transform:rotate(4deg)"><img src="{RELAX}" style="object-position:22% 52%"><div class="lab"><b>PAPI</b></div></div>
{low}"""

def pin():              # 1000 x 1500
    return f"""<div class="bg"></div><div class="sh"></div>
<div class="mid k" style="top:70px;font-size:36px">Everybody sees the game.</div>
<div class="mid h" style="top:122px;font-size:112px">Not Everybody<br>Sees The Market.</div>
<div class="card" style="left:56px;top:390px;width:540px;height:660px;transform:rotate(-3deg)"><img src="{HOOP}" style="object-position:38% 38%"><div class="lab">THE <b>FINAL</b> SHOT</div></div>
<div class="ring" style="left:166px;top:616px;width:220px;height:220px"></div>
<div class="card" style="left:560px;top:560px;width:390px;height:520px;transform:rotate(4deg)"><img src="{RELAX}" style="object-position:22% 52%"><div class="lab"><b>PAPI</b></div></div>
<div class="mid" style="top:1112px"><div class="chips"><span class="c yes"><i>YES</i>41&cent;</span><span class="c no"><i>NO</i>55&cent;</span></div></div>
<div class="mid" style="top:1200px"><span class="sum" style="font-size:30px">Prediction Market Arbitrage, In One Shot</span></div>
<div class="mid" style="top:1290px"><span class="url" style="font-size:36px">mtgtribe.com<b>/parity</b></span></div>
<div class="mid" style="top:1392px;font:700 26px/1.3 Manrope;color:#cfe0ea">Same event. Two prices. Parity finds the gap.</div>"""

def yt():               # 1280 x 720
    return f"""<div class="bg"></div><div class="sh" style="background:linear-gradient(90deg,rgba(4,14,29,.35) 0,rgba(4,14,29,.6) 45%,rgba(4,14,29,.92) 100%)"></div>
<div class="card" style="left:40px;top:60px;width:470px;height:600px;transform:rotate(-3deg)"><img src="{HOOP}" style="object-position:38% 38%"></div>
<div class="ring" style="left:118px;top:252px;width:200px;height:200px"></div>
<div class="card" style="left:380px;top:400px;width:230px;height:290px;transform:rotate(5deg)"><img src="{RELAX}" style="object-position:22% 52%"><div class="lab" style="font-size:20px;left:12px;bottom:12px;padding:8px 12px"><b>PAPI</b></div></div>
<div style="position:absolute;left:640px;right:30px;top:58px">
 <div class="k" style="font-size:38px">Everybody sees the game.</div>
 <div class="h" style="font-size:132px;margin-top:14px">Not Everybody<br>Sees The<br>Market.</div>
 <div class="chips" style="justify-content:flex-start;margin-top:22px"><span class="c yes" style="font-size:34px"><i>YES</i>41&cent;</span><span class="c no" style="font-size:34px"><i>NO</i>55&cent;</span><span class="c" style="font-size:34px;color:#ffd56b">= 96&cent;</span></div>
</div>"""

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
tmp = tempfile.mkdtemp(); js = os.path.join(tmp, 'shot.js'); open(js, 'w').write(NODE)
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

shoot(tall(True), 1080, 1920, 'Parity-Game-1-TikTok-cover-9x16')
shoot(pin(), 1000, 1500, 'Parity-Game-2-Pinterest-pin-2x3')
shoot(tall(True), 1080, 1920, 'Parity-Game-3-Facebook-Reels-cover-9x16')
shoot(tall(True), 1080, 1920, 'Parity-Game-4-Telegram-status-9x16')
shoot(tall(True), 1080, 1920, 'Parity-Game-5-Instagram-Reels-cover-9x16')
shoot(yt(), 1280, 720, 'Parity-Game-6-YouTube-thumbnail-16x9')
