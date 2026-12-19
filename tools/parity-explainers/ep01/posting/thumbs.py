"""The six posting thumbnails for Parity explainer 1, "What Is A Prediction Market?" (MTG, 19 Dec 2026: "Make the posting pack for the TikTok
cut"), in his order: python3 tools/parity-explainers/ep01/posting/thumbs.py
1 TikTok cover 9:16 (his address, like every cover: never "link in bio", MTG 19 Dec 2026), 2 Pinterest pin 2:3 (1000 x 1500), 3 Facebook Reels cover 9:16, 4 Telegram status 9:16,
5 Instagram Reels cover 9:16 (the 3:4 grid middle, y 240 to 1680, holds everything that matters), 6 YouTube thumbnail 16:9 (1280 x 720).
The idea in one glance, drawn like the video: a question, its YES and NO prices, and the price read as a chance (70c = 70%). No em or en dashes."""
import os, subprocess, tempfile
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
f = lambda p: 'file://' + p
ANTON = f(os.path.join(REPO, 'tools', 'youtube-thumbnails', 'Anton-Regular.ttf'))
MANROPE = f(os.path.join(REPO, 'prenet', 'fonts', 'manrope-latin.woff2'))
P = ['M13 0H34A13 13 0 0 1 47 13V23A24 24 0 0 1 23 47H13A13 13 0 0 1 0 34V13A13 13 0 0 1 13 0Z',
     'M66 0H87A13 13 0 0 1 100 13V34A13 13 0 0 1 87 47H56A3 3 0 0 1 53 44V13A13 13 0 0 1 66 0Z',
     'M13 53H44A3 3 0 0 1 47 56V87A13 13 0 0 1 34 100H13A13 13 0 0 1 0 87V66A13 13 0 0 1 13 53Z',
     'M77 53H87A13 13 0 0 1 100 66V87A13 13 0 0 1 87 100H66A13 13 0 0 1 53 87V77A24 24 0 0 1 77 53Z']
MARK = lambda s: f'<svg viewBox="-4 -4 108 108" width="{s}" height="{s}">' + ''.join(
    f'<path d="{d}" fill="{c}"/>' for d, c in zip(P, ['#2a5c8f', '#5e9ba9', '#99b79d', '#e9bd66'])) + '</svg>'

CSS = f"""
@font-face{{font-family:Anton;src:url({ANTON})}}
@font-face{{font-family:Manrope;font-weight:200 800;src:url({MANROPE}) format('woff2')}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:WPX;height:HPX;overflow:hidden}}
body{{position:relative;font-family:Manrope,sans-serif;color:#fff;-webkit-font-smoothing:antialiased;
  background:radial-gradient(110% 70% at 50% 40%,#1a4a66 0%,#0a2433 50%,#041019 100%)}}
.grid{{position:absolute;inset:0;opacity:.18;background-image:linear-gradient(rgba(127,211,224,.35) 1px,transparent 1px),linear-gradient(90deg,rgba(127,211,224,.35) 1px,transparent 1px);background-size:90px 90px;
  -webkit-mask-image:radial-gradient(70% 60% at 50% 50%,#000 30%,transparent 80%)}}
.mid{{position:absolute;left:0;right:0;text-align:center}}
.kick{{display:inline-flex;align-items:center;gap:16px;padding:12px 22px 12px 14px;border-radius:999px;background:rgba(4,16,25,.8);box-shadow:inset 0 0 0 2px rgba(127,211,224,.45);
  font:800 28px/1 Manrope;letter-spacing:.18em;color:#bfe3ea}}
.kick b{{padding:6px 11px;border-radius:9px;color:#1d1400;background:linear-gradient(180deg,#ffe08a,#e9b04a);letter-spacing:.02em}}
.h1{{font:400 110px/1 Anton;text-shadow:0 8px 30px rgba(0,0,0,.5)}}
.h2{{font:400 172px/.95 Anton;color:#ffd56b;text-shadow:0 0 60px rgba(255,213,107,.35),0 10px 30px rgba(0,0,0,.5)}}
.card{{position:absolute;border-radius:34px;padding:34px 38px;background:linear-gradient(180deg,rgba(16,44,62,.97),rgba(6,22,33,.98));
  box-shadow:inset 0 0 0 4px rgba(233,189,102,.85),0 30px 70px rgba(0,0,0,.55),0 0 60px rgba(233,189,102,.2)}}
.lab{{font:800 26px/1 Manrope;letter-spacing:.18em;color:#8fc9d6}}
.q{{margin-top:16px;font:400 76px/1.02 Anton;display:flex;align-items:center;gap:20px}}
.q .em{{font:80px/1 'Noto Color Emoji'}}
.btns{{display:flex;gap:24px;margin-top:26px}}
.btn{{flex:1;display:flex;align-items:center;justify-content:space-between;padding:26px 30px;border-radius:24px;font:800 62px/1 Manrope}}
.btn span{{color:#fff}}
.yes{{background:rgba(52,199,128,.16);box-shadow:inset 0 0 0 4px #3fd18d,0 0 40px rgba(63,209,141,.25);color:#5be3a0}}
.no{{background:rgba(240,84,84,.13);box-shadow:inset 0 0 0 4px #f05a5a;color:#ff8a8a}}
.gauge{{position:absolute}}
.gauge .v{{position:absolute;left:0;right:0;text-align:center;font:400 150px/1 Anton;color:#ffd56b}}
.gauge .s{{position:absolute;left:0;right:0;text-align:center;font:800 32px/1 Manrope;letter-spacing:.16em;color:#dbe6ee}}
.eq{{position:absolute;font:400 130px/1 Anton;color:#7fd3e0}}
.note{{position:absolute;font:700 44px/1.2 Manrope;color:#e7eef4}}
.note b{{color:#ffd56b}}
.pill{{display:inline-block;padding:18px 32px;border-radius:999px;background:rgba(4,14,24,.92);box-shadow:inset 0 0 0 3px #ffd56b,0 0 30px rgba(255,213,107,.35);font:800 44px/1 Manrope}}
.pill b{{color:#ffd56b}}
.gold{{display:inline-block;padding:18px 32px;border-radius:999px;background:linear-gradient(180deg,#ffe08a,#e9b04a);color:#1d1400;font:800 40px/1 Manrope;box-shadow:0 14px 36px rgba(233,176,74,.45)}}
"""
def gauge(x, y, d, pct=70):
    r = d / 2 - 22; c = 2 * 3.14159 * r
    return (f'<svg class="gauge" style="left:{x}px;top:{y}px" width="{d}" height="{d}" viewBox="0 0 {d} {d}">'
            f'<circle cx="{d/2}" cy="{d/2}" r="{r}" fill="rgba(4,16,25,.88)" stroke="rgba(255,255,255,.13)" stroke-width="30"/>'
            f'<circle cx="{d/2}" cy="{d/2}" r="{r}" fill="none" stroke="#e9bd66" stroke-width="30" stroke-linecap="round" stroke-dasharray="{c*pct/100:.1f} {c:.1f}" transform="rotate(-90 {d/2} {d/2})"/></svg>'
            f'<div class="gauge" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px"><div class="v" style="top:{d*0.27:.0f}px;font-size:{d*0.34:.0f}px">{pct}%</div>'
            f'<div class="s" style="top:{d*0.66:.0f}px;font-size:{d*0.075:.0f}px">CHANCE</div></div>')

def tall(url):          # 1080 x 1920; everything that matters inside y 240 to 1680
    low = (f'<div class="mid" style="top:1560px"><span class="pill">mtgtribe.com<b>/parity</b></span></div>' if url else
           f'<div class="mid" style="top:1560px"><span class="gold">Explained In 3 Minutes</span></div>')
    return f"""<div class="grid"></div>
<div class="mid" style="top:250px"><span class="kick">{MARK(44)}PARITY EXPLAINED <b>01</b></span></div>
<div class="mid h1" style="top:352px">What Is A</div>
<div class="mid h2" style="top:470px">PREDICTION<br>MARKET?</div>
<div class="card" style="left:70px;top:830px;width:940px;height:330px"><div class="lab">THE PRICE OF A QUESTION</div>
 <div class="q"><span class="em">🌧️</span>Will it rain tomorrow?</div>
 <div class="btns"><div class="btn yes">YES<span>70&cent;</span></div><div class="btn no">NO<span>30&cent;</span></div></div></div>
{gauge(560, 1190, 330)}
<div class="eq" style="left:478px;top:1290px">=</div>
<div class="note" style="left:80px;top:1250px;width:380px;text-align:right">YES at <b>70&cent;</b><br>means about<br>a <b>70% chance</b></div>
{low}"""

def pin():              # 1000 x 1500
    return f"""<div class="grid"></div>
<div class="mid" style="top:60px"><span class="kick">{MARK(40)}PARITY EXPLAINED <b>01</b></span></div>
<div class="mid h1" style="top:150px;font-size:100px">What Is A</div>
<div class="mid h2" style="top:258px;font-size:150px">PREDICTION<br>MARKET?</div>
<div class="card" style="left:60px;top:580px;width:880px;height:310px"><div class="lab">THE PRICE OF A QUESTION</div>
 <div class="q" style="font-size:70px"><span class="em" style="font-size:72px">🌧️</span>Will it rain tomorrow?</div>
 <div class="btns"><div class="btn yes" style="font-size:56px">YES<span>70&cent;</span></div><div class="btn no" style="font-size:56px">NO<span>30&cent;</span></div></div></div>
{gauge(540, 920, 300)}
<div class="eq" style="left:450px;top:1010px;font-size:110px">=</div>
<div class="note" style="left:60px;top:970px;width:360px;text-align:right;font-size:40px">YES at <b>70&cent;</b><br>means about<br>a <b>70% chance</b></div>
<div class="mid" style="top:1260px;font:700 32px/1.3 Manrope;color:#dbe6ee">How it works, Kalshi, Polymarket, and the price gap</div>
<div class="mid" style="top:1340px"><span class="pill" style="font-size:40px">mtgtribe.com<b>/parity</b></span></div>"""

def yt():               # 1280 x 720
    return f"""<div class="grid"></div>
<div style="position:absolute;left:50px;top:78px;width:600px">
 <span class="kick" style="font-size:22px">{MARK(34)}PARITY EXPLAINED <b>01</b></span>
 <div class="h1" style="font-size:88px;margin-top:26px">What Is A</div>
 <div class="h2" style="font-size:140px;margin-top:6px">PREDICTION<br>MARKET?</div>
 <div style="margin-top:26px;font:800 46px/1.15 Manrope;color:#dbe6ee">The price <span style="color:#ffd56b">is the chance.</span></div></div>
<div class="card" style="left:660px;top:56px;width:570px;height:268px;padding:24px 26px"><div class="lab" style="font-size:19px">THE PRICE OF A QUESTION</div>
 <div class="q" style="font-size:50px;margin-top:12px;white-space:nowrap"><span class="em" style="font-size:50px">🌧️</span>Will it rain tomorrow?</div>
 <div class="btns" style="margin-top:20px;gap:16px"><div class="btn yes" style="font-size:44px;padding:18px 22px">YES<span>70&cent;</span></div><div class="btn no" style="font-size:44px;padding:18px 22px">NO<span>30&cent;</span></div></div></div>
{gauge(870, 350, 320)}
<div class="eq" style="left:770px;top:440px;font-size:120px">=</div>"""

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
    out = os.path.join(HERE, name + '.jpg'); q = 92
    while True:
        Image.open(op).convert('RGB').save(out, 'JPEG', quality=q, optimize=True, progressive=True)
        if os.path.getsize(out) < 230_000 or q <= 70: break
        q -= 4
    print(name, w, 'x', h, os.path.getsize(out) // 1024, 'KB')

shoot(tall(True), 1080, 1920, 'Parity-Explained-01-1-TikTok-cover-9x16')
shoot(pin(), 1000, 1500, 'Parity-Explained-01-2-Pinterest-pin-2x3')
shoot(tall(True), 1080, 1920, 'Parity-Explained-01-3-Facebook-Reels-cover-9x16')
shoot(tall(True), 1080, 1920, 'Parity-Explained-01-4-Telegram-status-9x16')
shoot(tall(True), 1080, 1920, 'Parity-Explained-01-5-Instagram-Reels-cover-9x16')
shoot(yt(), 1280, 720, 'Parity-Explained-01-6-YouTube-thumbnail-16x9')
