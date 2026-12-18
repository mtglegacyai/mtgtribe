"""Parity page artwork (mtgtribe.com/parity, MTG, 15 Dec 2026).

python3 tools/parity/covers.py              draws everything
python3 tools/parity/covers.py cover og     draws only those

Writes, in Parity's own look (the explainer video's deep navy, warm gold and teal, its "Same event. Two prices." example):
- parity/img/parity-explainer-cover-{640,768,960,1280}.webp: the 16:9 cover of Parity's 2:18 explainer in the hero laptop. The example
  from the video itself (Platform A YES 41c, Platform B NO 55c, together 96c, one side pays $1.00), the two cards left and right
  so the middle stays clear for the play button (standing rule, 16 Nov 2026).
- parity/img/parity-2fa-poster.webp: the first frame of Parity's 2FA tutorial (9:16), shown in the pop-up phone while it loads.
- parity/img/og-parity.jpg: the page's social preview, 1200x630, under 200 KB (tools/og/README.md).

MTG, 15 Dec 2026: no pictures on the page itself (his flyers were only for the content, logo and colours). The cover is the video's
own thumbnail. Needs Playwright (Chromium, node) and ffmpeg. No em or en dashes anywhere."""
import os, subprocess, sys, tempfile
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
IMG = os.path.join(REPO, 'parity', 'img')
FONT = 'file://' + os.path.join(REPO, 'prenet', 'fonts', 'manrope-latin.woff2')
PHOTO = 'file://' + os.path.join(REPO, 'assets', 'tribe', 'mtg-photo-720.jpg')
SRC_2FA = os.path.join(REPO, 'parity', 'media', 'parity-2fa-setup-1080p.mp4')

# Parity's mark: four rounded squares (navy, teal, sage, yellow): the navy and yellow ones with a big round inner corner, the teal
# and sage ones with a sharp one pointing to the middle, as in the video's end card (2:08). On dark grounds the navy is lifted a little so it stays visible.
def mark(navy='#173a60', stroke=True):
    s = ' stroke="rgba(255,255,255,.22)" stroke-width="1.2"' if stroke else ''
    return ('<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
            f'<path d="M13 0H34A13 13 0 0 1 47 13V23A24 24 0 0 1 23 47H13A13 13 0 0 1 0 34V13A13 13 0 0 1 13 0Z" fill="{navy}"{s}/>'
            '<path d="M66 0H87A13 13 0 0 1 100 13V34A13 13 0 0 1 87 47H56A3 3 0 0 1 53 44V13A13 13 0 0 1 66 0Z" fill="#5e9ba9"/>'
            '<path d="M13 53H44A3 3 0 0 1 47 56V87A13 13 0 0 1 34 100H13A13 13 0 0 1 0 87V66A13 13 0 0 1 13 53Z" fill="#99b79d"/>'
            '<path d="M77 53H87A13 13 0 0 1 100 66V87A13 13 0 0 1 87 100H66A13 13 0 0 1 53 87V77A24 24 0 0 1 77 53Z" fill="#e9bd66"/>'
            '</svg>')

BASE = """
@font-face{font-family:Manrope;font-weight:200 800;src:url(FONT) format('woff2')}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:WPX;height:HPX;overflow:hidden;background:#040e1d}
body{font-family:Manrope,sans-serif;color:#fff;-webkit-font-smoothing:antialiased}
.c{position:relative;width:WPX;height:HPX;overflow:hidden;
 background:radial-gradient(60% 70% at 80% 10%,rgba(94,155,169,.26),transparent 65%),radial-gradient(55% 60% at 8% 100%,rgba(233,189,102,.16),transparent 70%),
  linear-gradient(180deg,#071a2e 0%,#040e1d 60%,#030a15 100%)}
.c::before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(124,197,212,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(124,197,212,.05) 1px,transparent 1px);background-size:64px 64px}
.k{position:absolute;width:44px;height:44px;border:2px solid rgba(233,189,102,.7)}
.k.a{left:28px;top:28px;border-right:0;border-bottom:0}.k.b{right:28px;top:28px;border-left:0;border-bottom:0}
.k.c1{left:28px;bottom:28px;border-right:0;border-top:0}.k.d{right:28px;bottom:28px;border-left:0;border-top:0}
.g{color:#e9bd66}
.card{position:absolute;border-radius:26px;background:linear-gradient(180deg,rgba(22,40,66,.92),rgba(10,22,40,.95));
 box-shadow:inset 0 0 0 1.5px rgba(160,200,230,.22),0 30px 60px rgba(0,0,0,.5)}
.card .pf{font-weight:800;font-size:17px;letter-spacing:.16em;color:#a9bfd0}
.card .ch{position:absolute;right:22px;top:20px;padding:5px 12px;border-radius:9px;font-weight:800;font-size:16px;letter-spacing:.08em}
.yes{color:#46e0a8;box-shadow:inset 0 0 0 1.5px rgba(70,224,168,.6);background:rgba(70,224,168,.1)}
.no{color:#ff7b7b;box-shadow:inset 0 0 0 1.5px rgba(255,123,123,.6);background:rgba(255,123,123,.1)}
.card .pr{font-weight:800;letter-spacing:-.04em;line-height:1;font-variant-numeric:tabular-nums}
"""

COVER = """<div class="c">
<i class="k a"></i><i class="k b"></i><i class="k c1"></i><i class="k d"></i>
<div style="position:absolute;left:0;right:0;top:62px;text-align:center">
 <div style="display:inline-flex;align-items:center;gap:14px;font-weight:800;font-size:22px;letter-spacing:.2em;color:#a9bfd0">
  <span style="width:34px;height:34px;display:block">MARK</span>PARITY ARBITRAGE</div>
 <div style="margin-top:14px;font-weight:800;font-size:66px;letter-spacing:-.03em;line-height:1">Same event. <span class="g">Two prices.</span></div>
</div>
<div class="card" style="left:70px;top:258px;width:330px;height:220px;padding:28px 28px">
 <div class="pf">PLATFORM A</div><span class="ch yes">YES</span>
 <div class="pr" style="margin-top:40px;font-size:112px">41&cent;</div></div>
<div class="card" style="right:70px;top:258px;width:330px;height:220px;padding:28px 28px">
 <div class="pf">PLATFORM B</div><span class="ch no">NO</span>
 <div class="pr" style="margin-top:40px;font-size:112px">55&cent;</div></div>
<div style="position:absolute;left:50%;top:540px;transform:translateX(-50%);display:flex;align-items:center;gap:0;border-radius:20px;overflow:hidden;
 box-shadow:inset 0 0 0 2px rgba(233,189,102,.75),0 20px 50px rgba(0,0,0,.5);background:rgba(10,20,36,.92);white-space:nowrap">
 <div style="padding:18px 30px;font-weight:700;font-size:26px;color:#c7d6e2">Together <b style="color:#fff;font-weight:800">96&cent;</b></div>
 <div style="width:2px;align-self:stretch;background:rgba(233,189,102,.35)"></div>
 <div style="padding:18px 30px;font-weight:700;font-size:26px;color:#c7d6e2">Pays <b style="color:#7cc5d4;font-weight:800">$1.00</b></div>
 <div style="width:2px;align-self:stretch;background:rgba(233,189,102,.35)"></div>
 <div style="padding:18px 30px;font-weight:800;font-size:26px;color:#1d1400;background:linear-gradient(180deg,#ffe08a,#e9b04a)">The gap: 4&cent;</div>
</div>
</div>"""

OG = """<div class="c">
<div style="position:absolute;left:56px;top:50px;display:inline-flex;align-items:center;gap:10px;padding:9px 18px;border-radius:999px;
 border:2px solid rgba(233,189,102,.8);background:rgba(4,14,29,.6);font-weight:800;font-size:19px;letter-spacing:.12em;color:#ffe3a3">
 <i style="width:10px;height:10px;border-radius:50%;background:#e9bd66;display:block"></i>PRE-LAUNCH &middot; BY INVITATION</div>
<div style="position:absolute;left:56px;top:122px;width:640px;font-weight:800;font-size:70px;line-height:1.02;letter-spacing:-.03em">
 Same Event.<br>Two Prices.<br><span class="g">Parity Finds<br>The Gap.</span></div>
<div style="position:absolute;left:56px;top:438px;width:600px;font-weight:600;font-size:25px;line-height:1.35;color:#c7d6e2">
 <b style="color:#fff">Not crypto trading. $1,000 to start today.</b> Expected to rise to <b style="color:#ffe08a">$5,000 to $10,000</b>.</div>
<div style="position:absolute;left:56px;bottom:44px;display:inline-flex;align-items:center;gap:12px;padding:14px 28px;border-radius:999px;
 background:linear-gradient(180deg,#ffe08a,#e9b04a);color:#1d1400;font-weight:800;font-size:30px;box-shadow:0 14px 30px rgba(233,176,74,.35)">
 <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#1d1400" stroke-width="2.6" stroke-linecap="round"><path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/></svg>
 mtgtribe.com/parity</div>
<div style="position:absolute;right:56px;top:46px;display:flex;align-items:center;gap:14px;font-weight:800;font-size:40px;letter-spacing:-.02em">
 <span style="width:52px;height:52px;display:block">MARK</span>Parity</div>
<div class="card" style="left:730px;top:150px;width:200px;height:150px;padding:20px 20px">
 <div class="pf" style="font-size:13px">PLATFORM A</div><span class="ch yes" style="font-size:12px;right:14px;top:16px;padding:3px 8px">YES</span>
 <div class="pr" style="margin-top:26px;font-size:72px">41&cent;</div></div>
<div class="card" style="left:950px;top:150px;width:200px;height:150px;padding:20px 20px">
 <div class="pf" style="font-size:13px">PLATFORM B</div><span class="ch no" style="font-size:12px;right:14px;top:16px;padding:3px 8px">NO</span>
 <div class="pr" style="margin-top:26px;font-size:72px">55&cent;</div></div>
<div style="position:absolute;left:730px;top:322px;width:420px;display:flex;justify-content:space-between;align-items:center;padding:16px 22px;border-radius:18px;
 box-shadow:inset 0 0 0 2px rgba(233,189,102,.75);background:rgba(10,20,36,.92);font-weight:700;font-size:21px;color:#c7d6e2">
 <span>Together <b style="color:#fff">96&cent;</b></span><span>Pays <b style="color:#7cc5d4">$1.00</b></span><span style="color:#ffe08a;font-weight:800">Gap 4&cent;</span></div>
<div style="position:absolute;right:56px;bottom:40px;display:flex;align-items:center;gap:16px">
 <div style="text-align:right"><div style="font-weight:800;font-size:16px;letter-spacing:.14em;color:#e9bd66">INVITED BY</div>
  <div style="font-weight:800;font-size:22px">MTG &#128081;</div></div>
 <div style="width:118px;height:118px;border-radius:50%;padding:5px;background:linear-gradient(140deg,#ffe08a,#b9832a 50%,#ffe08a);box-shadow:0 0 30px rgba(233,189,102,.45)">
  <div style="width:100%;height:100%;border-radius:50%;background:url(PHOTO) center/cover"></div></div>
</div>
</div>"""

NODE = r"""
const { chromium } = require('playwright');
(async () => {
  const [html, out, w, h, scale] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: +scale });
  await p.goto('file://' + html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: out }); await b.close();
})();
"""

def shoot(body, w, h, scale=1):
    css = BASE.replace('FONT', FONT).replace('WPX', f'{w}px').replace('HPX', f'{h}px')
    doc = f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{body.replace("MARK", mark()).replace("PHOTO", PHOTO)}</body></html>'
    tmp = tempfile.mkdtemp()
    hp, op, js = os.path.join(tmp, 'a.html'), os.path.join(tmp, 'a.png'), os.path.join(tmp, 'shot.js')
    open(hp, 'w').write(doc); open(js, 'w').write(NODE)
    env = dict(os.environ, NODE_PATH=subprocess.check_output(['npm', 'root', '-g'], text=True).strip())
    subprocess.run(['node', js, hp, op, str(w), str(h), str(scale)], check=True, env=env)
    return Image.open(op).convert('RGB')

def cover():
    im = shoot(COVER, 1280, 720, 2)
    for wd in (1280, 960, 768, 640):
        p = os.path.join(IMG, f'parity-explainer-cover-{wd}.webp')
        im.resize((wd, wd * 9 // 16), Image.LANCZOS).save(p, 'WEBP', quality=86, method=6)
        print(p, os.path.getsize(p) // 1024, 'KB')

def poster():
    p = os.path.join(IMG, 'parity-2fa-poster.webp')
    tmp = os.path.join(tempfile.mkdtemp(), 'f.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '1.2', '-i', SRC_2FA, '-frames:v', '1', '-vf', 'scale=540:960', tmp], check=True)
    Image.open(tmp).convert('RGB').save(p, 'WEBP', quality=84, method=6)
    print(p, os.path.getsize(p) // 1024, 'KB')

def og():
    im = shoot(OG, 1200, 630, 1)
    p = os.path.join(IMG, 'og-parity.jpg')
    for q in (88, 84, 80, 76):
        im.save(p, 'JPEG', quality=q, optimize=True, progressive=True)
        if os.path.getsize(p) < 200 * 1024: break
    print(p, os.path.getsize(p) // 1024, 'KB')

# The tile for MTG's income streams on the ClickBaitPays guide (MTG, 15 Dec 2026: Parity Arbitrage is his #2 stream): the gold style of the
# PRENET tile there (Anton, a gold frame), Parity's mark where PRENET has its sparkle. Written to cbp/assets/s/ and tools/cbp/brand/streams/.
ANTON = 'file://' + os.path.join(REPO, 'tools', 'youtube-thumbnails', 'Anton-Regular.ttf')
TILE = """<div style="position:absolute;inset:0;border-radius:40px;padding:4px;background:linear-gradient(140deg,#c98f2c,#ffe08a 30%,#7a531c 60%,#e9bd66)">
<div style="position:relative;width:100%;height:100%;border-radius:36px;overflow:hidden;background:radial-gradient(70% 90% at 85% 10%,rgba(94,155,169,.22),transparent 60%),linear-gradient(160deg,#141008,#050403 70%)">
 <span style="position:absolute;right:70px;top:64px;width:150px;height:150px;display:block;filter:drop-shadow(0 0 22px rgba(233,189,102,.45))">MARK</span>
 <div style="position:absolute;left:96px;top:150px;font:400 300px/1 'Anton';letter-spacing:.01em;background:linear-gradient(180deg,#ffe9a8 0%,#f2b23a 55%,#b9781c 100%);-webkit-background-clip:text;background-clip:text;color:transparent">PARITY</div>
 <div style="position:absolute;left:104px;bottom:96px;font:700 60px/1 Manrope;color:#f3d9a0">AI arbitrage, by invitation</div>
</div></div>"""

def tile():
    css = '@font-face{font-family:Anton;src:url(ANTON)}'.replace('ANTON', ANTON)
    im = shoot('<style>' + css + '</style>' + TILE, 1280, 764, 1)
    im = im.resize((640, 382), Image.LANCZOS)
    for d in (os.path.join(REPO, 'cbp', 'assets', 's'), os.path.join(REPO, 'tools', 'cbp', 'brand', 'streams')):
        p = os.path.join(d, 'parity-tile.webp'); im.save(p, 'WEBP', quality=88, method=6); print(p, os.path.getsize(p) // 1024, 'KB')

if __name__ == '__main__':
    os.makedirs(IMG, exist_ok=True)
    want = sys.argv[1:] or ['cover', 'poster', 'og']
    for k in want: globals()[k]()
