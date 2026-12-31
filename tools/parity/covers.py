"""Parity page artwork (mtgtribe.com/parity, MTG, 15 Dec 2026).

python3 tools/parity/covers.py              draws everything
python3 tools/parity/covers.py cover og     draws only those

Writes, in Parity's own look (the explainer video's deep navy, warm gold and teal, its "Same event. Two prices." example):
- parity/img/parity-arbitrage-explained-cover-{640,768,960,1280}.webp: the 16:9 cover of Parity's 2:16 explainer in the hero laptop. The example
  from the video itself (Platform A YES 41c, Platform B NO 55c, together 96c, one side pays $1.00), the two cards left and right
  so the middle stays clear for the play button (standing rule, 16 Nov 2026).
- parity/img/parity-arbitrage-2fa-setup-poster.webp: the first frame of Parity's 2FA tutorial (9:16), shown in the pop-up phone while it loads.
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
SRC_2FA = os.path.join(REPO, 'parity', 'media', 'parity-arbitrage-2fa-setup-google-authenticator-1080p.mp4')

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

# The social preview (MTG, 22 Dec 2026: "not compelling at all ... strong branding, strong hook, strong short description, and strong CTA";
# he chose "the Watches The Gap version"): the hook in the middle, the price example as a sum with the gold 4c gap, the description, the
# gold JOIN PARITY NOW button and the address, $1,000 to start, his face. copykit.og() redraws it for every client copy: keep the address
# text, "MTG &#128081;", the face block at right:56px;bottom:40px and the PHOTO div exactly as they are, or the copies stop.
OG = """<div class="c ogx"><style>
.ogx .eq{position:absolute;left:0;right:0;top:300px;display:flex;justify-content:center;align-items:center;gap:14px}
.ogx .pc{width:196px;height:96px;border-radius:20px;padding:14px 16px;background:linear-gradient(180deg,rgba(22,40,66,.95),rgba(10,22,40,.97));
 box-shadow:inset 0 0 0 1.5px rgba(160,200,230,.25),0 18px 40px rgba(0,0,0,.5);position:relative}
.ogx .pc .t{font-weight:800;font-size:13px;letter-spacing:.14em;color:#a9bfd0}
.ogx .pc .v{margin-top:8px;font-weight:800;font-size:48px;line-height:1;letter-spacing:-.04em}
.ogx .pc .ch{position:absolute;right:12px;top:12px;padding:3px 8px;border-radius:7px;font-weight:800;font-size:12px;letter-spacing:.08em}
.ogx .op{font-weight:800;font-size:40px;color:#7f97a8}
.c.ogx::after{content:'';position:absolute;left:50%;top:330px;width:900px;height:360px;transform:translate(-50%,-50%);background:radial-gradient(closest-side,rgba(233,189,102,.13),transparent);pointer-events:none}
.ogx .gap{height:96px;display:grid;place-items:center;align-content:center;padding:0 22px;border-radius:20px;background:linear-gradient(180deg,#ffe08a,#e9b04a);
 color:#1d1400;box-shadow:0 18px 40px rgba(233,176,74,.35)}
.ogx .gap b{font-weight:800;font-size:48px;line-height:1;letter-spacing:-.04em}
.ogx .gap span{font-weight:800;font-size:13px;letter-spacing:.14em}
</style>
<div style="position:absolute;left:0;right:0;top:36px;display:flex;justify-content:center;align-items:center;gap:14px;font-weight:800;font-size:20px;letter-spacing:.2em;color:#cfdde8">
 <span style="width:40px;height:40px;display:block">MARK</span>PARITY ARBITRAGE<i style="width:6px;height:6px;border-radius:50%;background:#e9bd66;display:block"></i><span style="color:#ffe3a3">BY INVITATION</span></div>
<div style="position:absolute;left:0;right:0;top:100px;text-align:center;font-weight:800;letter-spacing:-.03em;line-height:1.04">
 <div style="font-size:60px">Everyone Watches The Game.</div><div style="font-size:72px;color:#e9bd66">Parity Watches The Gap.</div></div>
<div class="eq">
 <div class="pc"><div class="t">PLATFORM A</div><span class="ch yes">YES</span><div class="v">41&cent;</div></div>
 <span class="op">+</span>
 <div class="pc"><div class="t">PLATFORM B</div><span class="ch no">NO</span><div class="v">55&cent;</div></div>
 <span class="op">=</span>
 <div class="pc" style="width:176px"><div class="t">PAYS</div><div class="v" style="color:#7cc5d4">$1.00</div></div>
 <div class="gap"><span>THE GAP</span><b>4&cent;</b></div>
</div>
<div style="position:absolute;left:0;right:0;top:418px;text-align:center;font-weight:600;font-size:24px;color:#c7d6e2">
 AI that spots price gaps between prediction markets. <b style="color:#fff">Not crypto trading.</b></div>
<div style="position:absolute;left:0;right:0;top:474px;display:flex;flex-direction:column;align-items:center;gap:10px">
 <div style="display:inline-flex;align-items:center;gap:14px;padding:0 38px;height:68px;border-radius:999px;background:linear-gradient(180deg,#ffe08a,#e9b04a);
  color:#1d1400;font-weight:800;font-size:28px;letter-spacing:.08em;box-shadow:inset 0 1px 0 rgba(255,255,255,.6),0 16px 36px rgba(233,176,74,.45)">
  JOIN PARITY NOW<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#1d1400" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg></div>
 <div style="display:inline-flex;align-items:center;gap:9px;font-weight:800;font-size:22px;color:#fff">
  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#e9bd66" stroke-width="2.6" stroke-linecap="round"><path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/></svg>
  <div>mtgtribe.com/parity</div></div>
</div>
<div style="position:absolute;left:56px;bottom:44px;padding:12px 20px;border-radius:18px;box-shadow:inset 0 0 0 2px rgba(233,189,102,.7);background:rgba(4,14,29,.7);text-align:center">
 <div style="font-weight:800;font-size:13px;letter-spacing:.16em;color:#a9bfd0">MINIMUM TO START</div>
 <div style="font-weight:800;font-size:34px;line-height:1.1;color:#ffe08a">$1,000</div></div>
<div style="position:absolute;right:56px;bottom:40px;display:flex;align-items:center;gap:14px">
 <div style="text-align:right"><div style="font-weight:800;font-size:13px;letter-spacing:.16em;color:#e9bd66">INVITED BY</div>
  <div style="font-weight:800;font-size:22px">MTG &#128081;</div></div>
 <div style="width:100px;height:100px;border-radius:50%;padding:4px;background:linear-gradient(140deg,#ffe08a,#b9832a 50%,#ffe08a);box-shadow:0 0 30px rgba(233,189,102,.45)">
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
        p = os.path.join(IMG, f'parity-arbitrage-explained-cover-{wd}.webp')
        im.resize((wd, wd * 9 // 16), Image.LANCZOS).save(p, 'WEBP', quality=86, method=6)
        print(p, os.path.getsize(p) // 1024, 'KB')

def poster():
    p = os.path.join(IMG, 'parity-arbitrage-2fa-setup-poster.webp')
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

# The Parity app's link preview (mtgtribe.com/parity/app/, 24 Dec 2026): the app itself on a phone, taken from the real page.
# Build first, and run the local server (npx -y http-server . -p 8765 -c-1 -s).
def appog():
    tmp = tempfile.mkdtemp(); shot, js = os.path.join(tmp, 'app.png'), os.path.join(tmp, 'app.js')
    open(js, 'w').write("""const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),c=await b.newContext({viewport:{width:390,height:800},deviceScaleFactor:2,serviceWorkers:'block'}),p=await c.newPage();
await p.goto('http://localhost:8765/parity/app/');await p.evaluate(()=>{document.getElementById('greet').textContent='Welcome'});await p.addStyleTag({content:'.mtg-ud{display:none!important}'});await p.waitForTimeout(1500);
await p.screenshot({path:process.argv[2]});await b.close()})()""")
    subprocess.run(['node', js, shot], check=True, env=dict(os.environ, NODE_PATH=subprocess.check_output(['npm', 'root', '-g'], text=True).strip()))
    shot = 'file://' + shot
    body = """<div class="c"><div style="position:absolute;left:64px;top:56px;display:flex;align-items:center;gap:14px;font-weight:800;font-size:20px;letter-spacing:.2em;color:#cfdde8">
 <span style="width:44px;height:44px;display:block">MARK</span>PARITY ARBITRAGE</div>
<div style="position:absolute;left:64px;top:146px;width:690px;font-weight:800;letter-spacing:-.035em;line-height:1.02;font-size:80px">Parity Explained,<br><span style="color:#e9bd66">In One App.</span></div>
<div style="position:absolute;left:64px;top:348px;width:640px;font-weight:600;font-size:29px;line-height:1.35;color:#d5e3ec">The videos, the steps and every answer,<br>one tap from your home screen.</div>
<div style="position:absolute;left:64px;bottom:62px;display:flex;align-items:center;gap:24px"><div style="display:inline-flex;align-items:center;padding:0 34px;height:70px;border-radius:999px;background:linear-gradient(180deg,#ffe08a,#e9b04a);
 color:#1d1400;font-weight:800;font-size:27px;letter-spacing:.06em;box-shadow:0 16px 36px rgba(233,176,74,.4)">GET IT FREE</div>
 <div style="font-weight:800;font-size:25px;line-height:1.3">mtgtribe.com/parity/app<div style="font-weight:600;font-size:19px;color:#a9bfd0">No app store. By MTG &#128081;, independent member</div></div></div>
<div style="position:absolute;right:84px;top:44px;width:330px;height:677px;padding:9px;border-radius:54px;background:linear-gradient(140deg,#ffe08a,#8a6322 40%,#e9bd66);box-shadow:0 40px 90px rgba(0,0,0,.7);transform:rotate(3deg)">
 <div style="width:100%;height:100%;border-radius:46px;background:url(SHOT) top center/cover;box-shadow:0 0 0 5px #04111a"></div></div></div>""".replace('SHOT', shot)
    im = shoot(body, 1200, 630, 1); p = os.path.join(IMG, 'og-parity-app.jpg')
    for q in (88, 84, 80, 76):
        im.save(p, 'JPEG', quality=q, optimize=True, progressive=True)
        if os.path.getsize(p) < 200 * 1024: break
    print(p, os.path.getsize(p) // 1024, 'KB')

# The dashboard's link preview (mtgtribe.com/parity/dashboard/, 29 Dec 2026): the real page in a laptop. copykit.dashboard draws a client's with it too.
# Build first, and run the local server (npx -y http-server . -p 8765 -c-1 -s). python3 tools/parity/covers.py boardog
def boardog(url='http://localhost:8765/parity/dashboard/', out=None, label='mtgtribe.com/parity/dashboard'):
    tmp = tempfile.mkdtemp(); shot, js = os.path.join(tmp, 'd.png'), os.path.join(tmp, 'd.js')
    open(js, 'w').write("""const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1180,height:738},deviceScaleFactor:1.5});
await p.goto(process.argv[2]);await p.evaluate(()=>{document.getElementById('greet').textContent='Good Morning'});await p.addStyleTag({content:'.mtg-ud,.hnd{display:none!important}'});await p.waitForTimeout(1200);
await p.screenshot({path:process.argv[3]});await b.close()})()""")
    subprocess.run(['node', js, url, shot], check=True, env=dict(os.environ, NODE_PATH=subprocess.check_output(['npm', 'root', '-g'], text=True).strip()))
    body = """<div class="c"><div style="position:absolute;left:56px;top:52px;display:flex;align-items:center;gap:14px;font-weight:800;font-size:20px;letter-spacing:.2em;color:#cfdde8">
 <span style="width:44px;height:44px;display:block">MARK</span>PARITY ARBITRAGE</div>
<div style="position:absolute;left:56px;top:158px;width:540px;font-weight:800;letter-spacing:-.04em;line-height:1.02;font-size:76px">Everything<br>Parity. <span style="color:#e9bd66">In One<br>Place.</span></div>
<div style="position:absolute;left:56px;top:414px;width:480px;font-weight:600;font-size:27px;line-height:1.35;color:#d5e3ec">Every topic, video and answer,<br>one tap away.</div>
<div style="position:absolute;left:56px;bottom:52px;display:inline-flex;align-items:center;padding:0 28px;height:62px;border-radius:999px;background:linear-gradient(180deg,#ffe08a,#e9b04a);color:#1d1400;font-weight:800;font-size:24px;box-shadow:0 16px 36px rgba(233,176,74,.4)">LABEL</div>
<div style="position:absolute;left:600px;top:92px;width:680px;height:425px;padding:11px;border-radius:26px 26px 6px 6px;background:#05090c;box-shadow:0 0 0 2px #b98a3e,0 40px 90px rgba(0,0,0,.75)">
 <div style="width:100%;height:100%;border-radius:16px 16px 3px 3px;background:url(SHOT) top left/100% auto"></div></div>
<div style="position:absolute;left:566px;top:539px;width:760px;height:17px;border-radius:2px 2px 16px 16px;background:linear-gradient(180deg,#e2b264,#7d5a22)"></div></div>""".replace('SHOT', 'file://' + shot).replace('LABEL', label)
    im = shoot(body, 1200, 630, 1); p = out or os.path.join(IMG, 'og-parity-dashboard.jpg')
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

# Private Alpha's tile, MTG's #1 stream since 31 Dec 2026, in the same gold style: python3 tools/parity/covers.py tile_alpha
ALPHA = TILE.replace('MARK</span>', '<img src="LOGO" style="width:100%;display:block"></span>').replace('width:150px;height:150px;', 'width:300px;').replace('top:64px', 'top:84px').replace(
    "top:150px;font:400 300px/1 'Anton'", "top:246px;white-space:nowrap;font:400 194px/1.1 'Anton'").replace('>PARITY</div>', '>PRIVATE ALPHA</div>').replace('AI arbitrage, by invitation', 'Become a Beta Tester')
ALPHA = ALPHA.replace('LOGO', 'file://' + os.path.join(REPO, 'tools', 'cbp', 'brand', 'streams', 'private-alpha-mark.png'))

def tile_alpha():
    im = shoot('<style>@font-face{font-family:Anton;src:url(' + ANTON + ')}</style>' + ALPHA, 1280, 764, 1).resize((640, 382), Image.LANCZOS)
    for d in (os.path.join(REPO, 'cbp', 'assets', 's'), os.path.join(REPO, 'tools', 'cbp', 'brand', 'streams')):
        p = os.path.join(d, 'private-alpha-tile.webp'); im.save(p, 'WEBP', quality=88, method=6); print(p, os.path.getsize(p) // 1024, 'KB')

# ---- the video pages (mtgtribe.com/parity/videos/<slug>/, MTG, 19 Dec 2026: "name all the videos accordingly ... so that ... search engine can
# rank them"): a 16:9 laptop cover for each vertical video (the middle clear for the play button, standing rule 16 Nov 2026) and a 1200x630
# social preview for every video page and the videos hub. The words and slugs come from parity/_build/watch.py (ART).
JD = 'file://' + os.path.join(IMG, 'parity-arbitrage-founder-ceo-jd-osorio.jpg')
PLAY = '<svg width="22" height="22" viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z" fill="#1d1400"/></svg>'
TICK = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#071821" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
WCSS = """<style>
.ph{position:absolute;border-radius:34px;padding:8px;background:linear-gradient(140deg,#ffe08a,#9c6c22 45%,#ffe08a 70%,#b9832a);box-shadow:0 30px 70px rgba(0,0,0,.6),0 0 40px rgba(233,189,102,.18)}
.ph>div{width:100%;height:100%;border-radius:27px;overflow:hidden;background:#000 center/cover;box-shadow:inset 0 0 0 3px #05080d}
.pt{display:flex;align-items:center;gap:14px;padding:16px 20px;border-radius:18px;background:rgba(10,22,40,.9);box-shadow:inset 0 0 0 1.5px rgba(160,200,230,.22);font-weight:800;font-size:25px;line-height:1.15}
.pt i{flex:none;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(180deg,#ffe08a,#e9b04a)}
.face{position:absolute;border-radius:50%;padding:9px;background:conic-gradient(from 200deg,#ffe08a,#e9b04a,#fff1c2,#c98d2e,#ffe08a);box-shadow:0 0 60px rgba(233,189,102,.45),0 30px 60px rgba(0,0,0,.5)}
.face>div{width:100%;height:100%;border-radius:50%;background:url(JDPHOTO) center/cover}
.eye{display:inline-flex;align-items:center;gap:12px;font-weight:800;font-size:21px;letter-spacing:.2em;color:#a9bfd0}
.pill{position:absolute;display:inline-flex;align-items:center;gap:12px;padding:13px 26px;border-radius:999px;background:linear-gradient(180deg,#ffe08a,#e9b04a);color:#1d1400;font-weight:800;box-shadow:0 14px 30px rgba(233,176,74,.35);white-space:nowrap}
.dur{position:absolute;left:50%;transform:translateX(-50%);display:inline-flex;align-items:center;gap:10px;padding:10px 22px;border-radius:999px;background:rgba(4,14,29,.75);box-shadow:inset 0 0 0 2px rgba(233,189,102,.7);font-weight:800;font-size:24px;color:#ffe3a3;white-space:nowrap}
.dur b{width:30px;height:30px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(180deg,#ffe08a,#e9b04a)}
.frame{position:absolute;border-radius:18px;padding:6px;background:linear-gradient(140deg,#ffe08a,#9c6c22 45%,#ffe08a 70%,#b9832a);box-shadow:0 30px 60px rgba(0,0,0,.55)}
.frame>div{width:100%;height:100%;border-radius:13px;background:#000 center/cover}
</style>"""

def _img(name): return 'file://' + os.path.join(IMG, name)

def wide_cover(a):
    """1280x720: the title on top, the phone with the video's first frame on the left, three points (or JD's photo) on the right, the middle clear."""
    right = (f'<div class="face" style="left:885px;top:250px;width:300px;height:300px"><div></div></div>'
             f'<div style="position:absolute;left:820px;width:430px;top:572px;text-align:center"><div style="font-weight:800;font-size:44px;letter-spacing:-.02em">JD Osorio</div>'
             f'<div style="margin-top:6px;font-weight:800;font-size:20px;letter-spacing:.16em;color:#e9bd66">FOUNDER &amp; CEO</div></div>') if a.get('face') else (
             '<div style="position:absolute;left:840px;top:282px;width:380px;display:grid;gap:18px">' +
             ''.join(f'<div class="pt"><i>{TICK}</i><span>{t}</span></div>' for t in a['pts']) + '</div>')
    body = (WCSS + '<div class="c"><i class="k a"></i><i class="k b"></i><i class="k c1"></i><i class="k d"></i>'
            '<div style="position:absolute;left:0;right:0;top:58px;text-align:center"><div class="eye"><span style="width:32px;height:32px;display:block">MARK</span>PARITY ARBITRAGE &middot; VIDEO</div>'
            f'<div style="margin-top:16px;font-weight:800;font-size:{a.get("ts", 62)}px;letter-spacing:-.03em;line-height:1">{a["title"]}</div></div>'
            f'<div class="ph" style="left:118px;top:236px;width:250px;height:444px;transform:rotate(-6deg)"><div style="background-image:url({_img(a["poster"])})"></div></div>'
            + right + f'<div class="dur" style="top:628px"><b>{PLAY}</b>{a["d"]}</div></div>')
    return body

def og_card(a, url):
    """1200x630: the eyebrow, the headline and one line on the left, the page's exact address in the gold pill, the visual on the right."""
    if a.get('face'):
        vis = ('<div class="face" style="left:812px;top:70px;width:320px;height:320px"><div></div></div>'
               '<div style="position:absolute;left:760px;width:424px;top:410px;text-align:center"><div style="font-weight:800;font-size:40px">JD Osorio</div>'
               '<div style="margin-top:4px;font-weight:800;font-size:18px;letter-spacing:.16em;color:#e9bd66">FOUNDER &amp; CEO</div></div>')
    elif a.get('wide'):
        vis = (f'<div class="frame" style="left:700px;top:120px;width:450px;height:265px"><div style="background-image:url({_img(a["wide"])})"></div></div>'
               + ('' if a.get('nopl') else f'<div style="position:absolute;left:888px;top:216px;width:74px;height:74px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(180deg,#ffe08a,#e9b04a);box-shadow:0 0 0 10px rgba(233,189,102,.25)">'
               '<svg width="34" height="34" viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z" fill="#1d1400"/></svg></div>'))
    elif a.get('fan'):
        vis = ''.join(f'<div class="ph" style="left:{x}px;top:{y}px;width:200px;height:356px;transform:rotate({r}deg);padding:6px;border-radius:28px"><div style="border-radius:22px;background-image:url({_img(p)})"></div></div>'
                      for (x, y, r), p in zip([(700, 92, -9), (980, 92, 9), (842, 64, 0)], a['fan']))
    else:
        vis = f'<div class="ph" style="left:850px;top:44px;width:260px;height:462px;transform:rotate(5deg)"><div style="background-image:url({_img(a["poster"])})"></div></div>'
    head = '<br>'.join(a['og'])
    return (WCSS + '<div class="c">'
            f'<div style="position:absolute;left:56px;top:48px;display:inline-flex;align-items:center;gap:10px;padding:9px 18px;border-radius:999px;border:2px solid rgba(233,189,102,.8);'
            f'background:rgba(4,14,29,.6);font-weight:800;font-size:18px;letter-spacing:.12em;color:#ffe3a3"><span style="width:24px;height:24px;display:block">MARK</span>{a["eye"]}</div>'
            f'<div style="position:absolute;left:56px;top:116px;width:680px;font-weight:800;font-size:{a.get("os", 64)}px;line-height:1.03;letter-spacing:-.03em">{head}</div>'
            f'<div style="position:absolute;left:56px;top:{a.get("subtop", 352)}px;width:620px;font-weight:600;font-size:24px;line-height:1.35;color:#c7d6e2">{a["sub"]}</div>'
            + vis +
            '<div class="pill" style="left:56px;bottom:40px;font-size:26px"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#1d1400" stroke-width="2.6" stroke-linecap="round"><path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/></svg>'
            f'{url}</div></div>')

def watch(only=None):
    sys.path.insert(0, os.path.join(REPO, 'parity', '_build'))
    import watch as W
    for key, a in W.ART.items():
        if only and key not in only: continue
        if a.get('poster') and not a.get('wide'):
            im = shoot(wide_cover(a).replace('JDPHOTO', JD), 1280, 720, 2)
            for wd in (1280, 960, 768, 640):
                p = os.path.join(IMG, f'{a["cover"]}-{wd}.webp'); im.resize((wd, wd * 9 // 16), Image.LANCZOS).save(p, 'WEBP', quality=86, method=6)
            print(a['cover'], 'cover')
        im = shoot(og_card(a, a['url']).replace('JDPHOTO', JD), 1200, 630, 1)
        p = os.path.join(IMG, a['og_file'])
        for q in (88, 84, 80, 76):
            im.save(p, 'JPEG', quality=q, optimize=True, progressive=True)
            if os.path.getsize(p) < 200 * 1024: break
        print(p, os.path.getsize(p) // 1024, 'KB')

# The rows of the video dashboard (dash.py, 23 Dec 2026): a picture per video that the eye can tell apart at 118 pixels, two things from the video itself left
# and right, the middle clear for the play button. The pieces in tools/parity/dash-art/ are cut from the videos.
def _art(name): return 'file://' + os.path.join(REPO, 'tools', 'parity', 'dash-art', name + '.webp')
def _pc(name, x, y, w, h): return f'<i class="pc" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background-image:url({_art(name)})"></i>'
SCENES = {
 'explainer': '<i class="tk2" style="left:46px"><u>41&#162;</u><b class="y">YES</b></i><i class="tk2" style="left:530px"><u>55&#162;</u><b class="n">NO</b></i><i class="gp2"></i>',
 'predict': _pc('jar', 24, 24, 331, 402) + '<b class="yn y" style="top:88px">YES</b><b class="yn n" style="top:242px">NO</b>',
 'arb': _pc('stall-a', 4, 38, 335, 374) + _pc('stall-b', 461, 38, 335, 374),
 'twofa': '<i class="ph2"><u></u><b>482 913</b><i class="cd"></i></i><i class="shd">SHIELD</i>',
 'diff': _pc('rider', 6, 34, 331, 382) + _pc('engineer', 463, 34, 331, 382),
 'luck': _pc('wheel', 2, 114, 352, 220) + _pc('towers', 463, 34, 326, 382),
 'lead': _pc('watering', 0, 92, 352, 247) + _pc('forest', 452, 92, 346, 262),
 'invite': _pc('invite-letter', 0, 92, 346, 262) + _pc('knock', 454, 92, 346, 262),
 'game': f'<i class="full" style="background-image:url({_art("court")})"></i>',
 'whynow': '<i class="jdr" style="background-image:url(JDPHOTO)"></i><i class="bars">' + ''.join(f'<u style="height:{h}px"></u>' for h in (70, 96, 150, 205, 300)) + '</i>',
 'week': _pc('traveller', 14, 30, 336, 388) + _pc('takeoff', 436, 116, 366, 175),
 'timing': _pc('clock7', 38, 92, 266, 266).replace('"pc"', '"pc rd"') + _pc('shelf', 452, 108, 346, 238),
 'plan': _pc('singer', 6, 38, 326, 376) + _pc('choir', 452, 92, 346, 239),
 'deposit': '<i class="coin" style="left:58px">&#8366;</i><i class="dots"></i><i class="pm" style="left:528px">MARK</i>',
 'proof': '<i class="slip"><u></u><u></u><u class="s"></u><b>SENT</b></i><i class="okc">&#10003;</i>',
}
SCENE_CSS = """<style>
.sc{position:relative;width:800px;height:450px;overflow:hidden;font-family:Manrope;background:radial-gradient(70% 90% at 50% 40%,#0d3448,#071d2b 78%)}
.sc i,.sc b,.sc u{font-style:normal;text-decoration:none;position:absolute;display:block}
.sc.predict{background:radial-gradient(80% 100% at 26% 40%,#25628f,#0a2336 75%)}.sc.deposit{background:radial-gradient(80% 100% at 24% 45%,#0f6b57,#06251f 78%)}.sc.proof{background:radial-gradient(80% 100% at 78% 45%,#5b4516,#1a1408 80%)}.sc.week{background:radial-gradient(80% 100% at 74% 42%,#3f8fb0,#0a2c3c 80%)}.sc.timing{background:radial-gradient(80% 100% at 74% 50%,#1c5247,#0a1f22 80%)}.sc.whynow{background:radial-gradient(80% 100% at 78% 60%,#4d3c18,#0b1a22 78%)}
.pc{background-size:100% 100%;-webkit-mask-image:linear-gradient(90deg,transparent,#000 9%,#000 91%,transparent),linear-gradient(transparent,#000 9%,#000 92%,transparent);-webkit-mask-composite:source-in}
.pc.rd{-webkit-mask-image:radial-gradient(circle,#000 62%,transparent 69%);-webkit-mask-composite:add}
.full{inset:0;background-size:cover;background-position:center}
.yn{left:528px;width:226px;height:122px;border-radius:26px;display:grid!important;place-items:center;font-weight:800;font-size:76px;letter-spacing:.02em}
.y{color:#04261a;background:linear-gradient(180deg,#7df5c6,#2fcf93)}.n{color:#3a0708;background:linear-gradient(180deg,#ffb0a8,#ff7b7b)}
.jdr{left:36px;top:85px;width:280px;height:280px;border-radius:50%;background-size:cover;box-shadow:0 0 0 9px #e9bd66,0 24px 40px rgba(0,0,0,.5)}
.bars{left:500px;bottom:70px;width:262px;height:310px;display:flex!important;align-items:flex-end;gap:13px}.bars u{position:static;flex:1;border-radius:9px 9px 3px 3px;background:linear-gradient(180deg,#ffe08a,#d2953a)}
.coin{top:118px;width:214px;height:214px;border-radius:50%;display:grid!important;place-items:center;font-weight:800;font-size:138px;color:#fff;background:radial-gradient(circle at 34% 26%,#6fe3c2,#26a17b 62%);box-shadow:0 0 0 9px rgba(255,255,255,.22),0 24px 40px rgba(0,0,0,.5)}
.dots{left:286px;top:221px;width:228px;height:8px;background:repeating-linear-gradient(90deg,#fff 0 16px,transparent 16px 34px);opacity:.75}
.pm{top:118px;width:214px;height:214px;border-radius:50px;display:grid!important;place-items:center;background:#0b2430;box-shadow:0 0 0 7px #e9bd66,0 24px 40px rgba(0,0,0,.5)}.pm svg{width:138px;height:138px}
.slip{left:62px;top:62px;width:220px;height:326px;border-radius:18px;background:#f6fbfd;transform:rotate(-6deg);box-shadow:0 26px 44px rgba(0,0,0,.55)}.slip u{left:26px;height:22px;border-radius:9px;background:#c4d3db}.slip u:nth-child(1){top:36px;width:120px;background:#0b2430}.slip u:nth-child(2){top:88px;width:168px}.slip u.s{top:126px;width:140px}.slip b{left:26px;right:26px;bottom:34px;height:76px;border-radius:16px;display:grid!important;place-items:center;font-size:38px;font-weight:800;color:#fff;background:#1f9d57}
.okc{left:532px;top:118px;width:214px;height:214px;border-radius:50%;display:grid!important;place-items:center;font-weight:800;font-size:140px;color:#04261a;background:linear-gradient(180deg,#8df7cf,#2fcf93);box-shadow:0 24px 40px rgba(0,0,0,.5)}
.tk2{top:88px;width:224px;height:274px;border-radius:34px;background:linear-gradient(180deg,#17465a,#0a2532);box-shadow:inset 0 0 0 3px rgba(124,197,212,.6),0 26px 44px rgba(0,0,0,.55)}.tk2 u{left:0;right:0;top:44px;text-align:center;font-size:92px;font-weight:800;letter-spacing:-.04em;color:#fff}.tk2 b{left:40px;right:40px;bottom:34px;height:66px;border-radius:18px;display:grid!important;place-items:center;font-size:42px;font-weight:800}
.gp2{left:270px;top:219px;width:260px;height:12px;background:linear-gradient(90deg,#ffe08a,#e9b04a);box-shadow:0 0 34px rgba(233,189,102,.8)}
.sc.twofa{background:radial-gradient(80% 100% at 76% 45%,#1d5f74,#08202b 78%)}
.ph2{left:80px;top:34px;width:214px;height:382px;border-radius:38px;background:linear-gradient(180deg,#103141,#071a23);box-shadow:0 0 0 8px #05090c,0 0 0 11px #e9bd66,0 26px 44px rgba(0,0,0,.6)}.ph2 u{left:74px;top:18px;width:66px;height:16px;border-radius:9px;background:#05090c}.ph2 b{left:0;right:0;top:112px;text-align:center;font-size:47px;font-weight:800;letter-spacing:-.01em;color:#fff}.ph2 .cd{left:63px;top:206px;width:88px;height:88px;border-radius:50%;background:conic-gradient(#7cc5d4 0 68%,rgba(255,255,255,.14) 0);-webkit-mask:radial-gradient(circle,transparent 54%,#000 56%)}
.shd{left:486px;top:78px;width:270px;height:290px}.shd svg{width:100%;height:100%;filter:drop-shadow(0 22px 30px rgba(0,0,0,.55))}
</style>"""

SHIELD = ('<svg viewBox="0 0 100 108"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#ffe9a6"/><stop offset=".55" stop-color="#e9b04a"/><stop offset="1" stop-color="#b97c22"/></linearGradient></defs>'
          '<path d="M50 3 92 18v32c0 27-18 46-42 55C26 96 8 77 8 50V18z" fill="url(#g)"/><path d="M50 13 83 25v25c0 21-14 36-33 44-19-8-33-23-33-44V25z" fill="#0c2a38"/><path d="m33 52 13 13 23-26" fill="none" stroke="#8df7cf" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def small(*only):
    """The video dashboard's small pictures (dash.py): the scenes above for its rows, and a 171 wide phone screen of the vertical videos on its two doors."""
    sys.path.insert(0, os.path.join(REPO, 'parity', '_build'))
    import watch as W, dash
    for k, sc in ((k, s) for k, s in SCENES.items() if k in W.THUMBS):          # 'invite' waits here until its video is published
        if only and k not in only: continue
        im = shoot(SCENE_CSS + f'<div class="sc {k}">' + sc.replace('JDPHOTO', JD).replace('MARK', mark()).replace('SHIELD', SHIELD) + '</div>', 800, 450, 1)
        im.convert('RGB').resize((400, 225), Image.LANCZOS).save(os.path.join(IMG, W.THUMBS[k]), 'WEBP', quality=82, method=6)
    for k in [] if only else [k for s in dash.SECTIONS for k in s['fan']]:
        im = Image.open(os.path.join(IMG, W.ART[k]['poster'])).convert('RGB')
        im.resize((171, 304), Image.LANCZOS).save(os.path.join(IMG, W.FANS[k]), 'WEBP', quality=82, method=6)

if __name__ == '__main__':
    os.makedirs(IMG, exist_ok=True)
    want = sys.argv[1:] or ['cover', 'poster', 'og']
    if want[:1] == ['small']: small(*want[1:]); sys.exit()
    if want[:1] == ['watch']: watch(want[1:]); sys.exit()
    for k in want: globals()[k]()
