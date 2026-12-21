"""The 16:9 cover of "Everybody Sees The Game" on mtgtribe.com/parity: python3 tools/parity-game/cover.py WORK
MTG, 18 Dec 2026: "the horizontal one will look perfect with a beautiful thumbnail". Shows the idea in one glance: the ball frozen over the
rim at 0.0 (left), Papi relaxed with his popcorn (right), the line in Parity's words on top, the two prices and the gap at the bottom, the
middle clear for the play button (standing rule, 16 Nov 2026). WORK holds the key frames (khoop.png, krelax.png, kwide-a.png; backed up in the
private R2 bucket prenet-media, parity-game/keys). Writes parity/img/parity-arbitrage-everybody-sees-the-game-cover-{640,768,960,1280}.webp. No em or en dashes."""
import os, subprocess, sys, tempfile
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
W = os.path.abspath(sys.argv[1])
OUT = os.path.join(REPO, 'parity', 'img')
f = lambda p: 'file://' + p

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Anton;src:url({f(os.path.join(REPO, 'tools', 'youtube-thumbnails', 'Anton-Regular.ttf'))})}}
@font-face{{font-family:Manrope;font-weight:200 800;src:url({f(os.path.join(REPO, 'prenet', 'fonts', 'manrope-latin.woff2'))}) format('woff2')}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1280px;height:720px;overflow:hidden;background:#040e1d}}
body{{position:relative;font-family:Manrope,sans-serif;color:#fff;-webkit-font-smoothing:antialiased}}
.bg{{position:absolute;inset:-20px;background:url({f(os.path.join(W, 'kwide-a.png'))}) center 42%/cover;filter:blur(7px) saturate(1.1) brightness(.55)}}
.sh{{position:absolute;inset:0;background:radial-gradient(60% 70% at 50% 55%,rgba(4,14,29,.25),rgba(4,14,29,.85)),linear-gradient(180deg,rgba(4,14,29,.88) 0,rgba(4,14,29,.2) 32%,rgba(4,14,29,.2) 70%,rgba(4,14,29,.92) 100%)}}
.card{{position:absolute;top:196px;width:372px;height:484px;border-radius:26px;overflow:hidden;box-shadow:0 0 0 3px rgba(255,213,107,.85),0 24px 60px rgba(0,0,0,.6),0 0 50px rgba(233,189,102,.25)}}
.card img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.l{{left:44px;transform:rotate(-2.5deg)}}.r{{right:44px;transform:rotate(2.5deg)}}
.l img{{object-position:38% 40%}}.r img{{object-position:22% 52%}}
.ring{{position:absolute;left:108px;top:340px;width:170px;height:170px;border-radius:50%;box-shadow:0 0 0 6px #ffd56b,0 0 34px 8px rgba(255,213,107,.8),inset 0 0 26px rgba(255,213,107,.6)}}
.lab{{position:absolute;left:16px;bottom:16px;padding:9px 16px;border-radius:12px;background:rgba(4,14,24,.88);box-shadow:inset 5px 0 0 #e9bd66;font:800 22px/1 Manrope;letter-spacing:.06em}}
.lab b{{color:#ffd56b;font-weight:800}}
h1{{position:absolute;left:0;right:0;top:26px;text-align:center;font:400 70px/1 Anton;letter-spacing:.005em;text-shadow:0 6px 24px rgba(0,0,0,.7)}}
h1 span{{display:block;color:#ffd56b;margin-top:10px}}
.px{{position:absolute;left:428px;width:424px;bottom:40px;display:grid;gap:10px;justify-items:center}}
.row{{display:flex;gap:10px}}
.c{{padding:12px 18px;border-radius:14px;background:rgba(4,14,24,.9);font:800 30px/1 Manrope;box-shadow:inset 0 0 0 2px rgba(255,255,255,.18)}}
.c i{{font-style:normal;font-size:20px;letter-spacing:.08em;margin-right:8px;opacity:.9}}
.yes{{box-shadow:inset 0 0 0 2.5px #46e0a8}}.yes i{{color:#46e0a8}}.no{{box-shadow:inset 0 0 0 2.5px #ff7a7a}}.no i{{color:#ff7a7a}}
.sum{{padding:11px 20px;border-radius:999px;background:linear-gradient(180deg,#ffe08a,#e9b04a);color:#1d1400;font:800 25px/1 Manrope;box-shadow:0 10px 30px rgba(233,176,74,.45)}}
</style></head><body>
<div class="bg"></div><div class="sh"></div>
<div class="card l"><img src="{f(os.path.join(W, 'khoop.png'))}" alt=""><div class="lab">THE <b>FINAL</b> SHOT</div></div>
<div class="ring"></div>
<div class="card r"><img src="{f(os.path.join(W, 'krelax.png'))}" alt=""><div class="lab"><b>PAPI</b> ENJOYS THE GAME</div></div>
<h1>Everybody Sees The Game.<span>Not Everybody Sees The Market.</span></h1>
<div class="px"><div class="row"><span class="c yes"><i>YES</i>41&cent;</span><span class="c no"><i>NO</i>55&cent;</span></div>
<span class="sum">Together 96&cent; &middot; Pays $1.00</span></div>
</body></html>"""

NODE = r"""
const { chromium } = require('playwright');
(async () => {
  const [html, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 2 });
  await p.goto('file://' + html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  await p.screenshot({ path: out }); await b.close();
})();
"""

tmp = tempfile.mkdtemp()
hp, op, js = os.path.join(tmp, 'c.html'), os.path.join(tmp, 'c.png'), os.path.join(tmp, 'shot.js')
open(hp, 'w').write(HTML); open(js, 'w').write(NODE)
env = dict(os.environ, NODE_PATH=subprocess.check_output(['npm', 'root', '-g'], text=True).strip())
subprocess.run(['node', js, hp, op], check=True, env=env)
im = Image.open(op).convert('RGB')
for wd in (1280, 960, 768, 640):
    p = os.path.join(OUT, f'parity-arbitrage-everybody-sees-the-game-cover-{wd}.webp')
    im.resize((wd, wd * 9 // 16), Image.LANCZOS).save(p, 'WEBP', quality=82, method=6)
    print(p, os.path.getsize(p) // 1024, 'KB')
im.save(os.path.join(tmp, 'full.png')); print(os.path.join(tmp, 'full.png'))
