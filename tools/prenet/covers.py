"""PRENET capture page artwork (mtgtribe.com/prenet, MTG, 2 Dec 2026).

python3 tools/prenet/covers.py            draws everything
python3 tools/prenet/covers.py teaser og  draws only those

Writes, in the PRENET look (deep ocean blue, white and gold headline, the gold "you" node of PRENET's own explainer):
- prenet/img/prenet-teaser-cover-1280.webp and -640.webp, prenet/img/prenet-intro-cover-1280.webp and -640.webp:
  the page's 16:9 video covers: the clean still with a soft vignette and a calm middle for the play button, no words
  (MTG, 2 Dec 2026: the page must be "clean, crystal clear"; the headline on the page carries the message).
- prenet/img/og-prenet.jpg: the page's social preview, 1200x630, under 200 KB (tools/og/README.md).

- prenet/img/prenet-howitworks-cover-1280.webp and -640.webp: the cover of PRENET's 4:12 "How It Works" explainer on the guide
  (mtgtribe.com/prenet/what-is-prenet/, MTG, 3 Dec 2026), its own frame at 0:47 ("One Registration. Four Positions.").
- prenet/img/og-prenet-guide.jpg: the guide's social preview (one registration, four structures, the address).

Stills: src/howitworks-still.jpg (the explainer at 0:47, 848x480 like the video itself), src/teaser-still.jpg (the teaser at 0:38, the globe of member cards) and src/intro-still.jpg (the intro at 2:17,
PRENET's terminal with NEX Generation, PAIOS and "?"). src/prenet-logo.png is the logo from PRENET's own presentation.
Needs Playwright (Chromium) and the Google font Manrope. No em or en dashes anywhere."""
import os, subprocess, sys, tempfile
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = os.path.join(HERE, 'src')
IMG = os.path.join(REPO, 'prenet', 'img')
PHOTO = os.path.join(REPO, 'assets', 'tribe', 'mtg-photo-720.jpg')

BASE_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:WPX;height:HPX;overflow:hidden;background:#041a38}
body{font-family:Manrope,sans-serif;color:#fff;-webkit-font-smoothing:antialiased}
.c{position:relative;width:WPX;height:HPX;overflow:hidden;
 background:
  radial-gradient(70% 90% at 92% 105%,rgba(255,138,36,.30),transparent 62%),
  radial-gradient(90% 110% at 22% 30%,#0e4f95 0%,#0a3d78 34%,#072d5c 62%,#041a38 100%)}
.c::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.022) 0 1px,transparent 1px 7px)}
.c::after{content:"";position:absolute;inset:0;background-image:
  radial-gradient(1.5px 1.5px at 12% 18%,rgba(255,255,255,.55),transparent 60%),radial-gradient(1.2px 1.2px at 38% 72%,rgba(255,255,255,.4),transparent 60%),
  radial-gradient(1.4px 1.4px at 61% 12%,rgba(255,255,255,.45),transparent 60%),radial-gradient(1.2px 1.2px at 83% 41%,rgba(255,255,255,.35),transparent 60%),
  radial-gradient(1.5px 1.5px at 7% 88%,rgba(255,255,255,.4),transparent 60%),radial-gradient(1.2px 1.2px at 52% 93%,rgba(255,255,255,.3),transparent 60%)}
.pill{display:inline-flex;align-items:center;gap:10px;height:40px;padding:0 18px;border-radius:999px;border:1.5px solid rgba(245,192,42,.85);
 background:rgba(4,22,48,.72);font-weight:800;font-size:17px;letter-spacing:.14em;text-transform:uppercase;color:#ffe29a}
.pill i{width:9px;height:9px;border-radius:50%;background:#f5c02a;box-shadow:0 0 12px rgba(245,192,42,.9)}
h1{font-weight:800;letter-spacing:-.02em;line-height:1.02}
h1 em{font-style:normal;color:#f5c02a}
.chips{display:flex;flex-wrap:wrap;gap:10px}
.chips span{display:inline-flex;align-items:center;gap:8px;height:40px;padding:0 16px;border-radius:12px;background:rgba(255,255,255,.08);
 border:1px solid rgba(160,205,255,.28);font-weight:700;font-size:18px;color:#e6f0ff}
.chips span b{color:#f5c02a}
.brand{font-weight:800;font-size:16px;letter-spacing:.16em;text-transform:uppercase;color:rgba(214,230,255,.85)}
"""

NET_NODE = ('<g transform="translate({x},{y})" class="{cls}"><circle r="{r}" class="nd"/>'
            '<circle cy="{hy}" r="{hr}" class="hd"/><path d="M{bx1} {by} a{br} {br} 0 0 1 {bw} 0" class="bd"/></g>')

def node(x, y, r=17, cls=''):
    return NET_NODE.format(x=x, y=y, r=r, cls=cls, hy=-r * .22, hr=r * .26, bx1=-r * .46, by=r * .5, br=r * .46, bw=r * .92)

def network(w=420, h=330):
    """The PRENET explainer's picture of position by order of registration: two earlier members above, YOU in gold,
    later registrations added below. Used on the social preview."""
    top = [(150, 46), (270, 46)]
    you = (210, 128)
    mid = [(110, 214), (210, 214), (310, 214)]
    low = [(50, 296), (130, 296), (210, 296), (290, 296), (370, 296)]
    L = []
    for p in top: L.append(f'<line x1="{p[0]}" y1="{p[1]}" x2="{you[0]}" y2="{you[1]}" class="ln"/>')
    for p in mid: L.append(f'<line x1="{you[0]}" y1="{you[1]}" x2="{p[0]}" y2="{p[1]}" class="lg"/>')
    for i, p in enumerate(low):
        m = mid[min(2, i * 3 // 5)]
        L.append(f'<line x1="{m[0]}" y1="{m[1]}" x2="{p[0]}" y2="{p[1]}" class="ln"/>')
    N = [node(*p, r=16, cls='dim') for p in top] + [node(*p, r=17) for p in mid] + [node(*p, r=15) for p in low]
    youg = (f'<g transform="translate({you[0]},{you[1]})" class="you"><circle r="40" class="halo"/><circle r="26" class="nd"/>'
            f'<circle cy="-6" r="7" class="hd"/><path d="M-12 13 a12 12 0 0 1 24 0" class="bd"/></g>')
    return (f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">'
            '<defs><radialGradient id="hl"><stop offset="0" stop-color="#f5c02a" stop-opacity=".55"/><stop offset="1" stop-color="#f5c02a" stop-opacity="0"/></radialGradient></defs>'
            '<style>.ln{stroke:rgba(140,195,255,.55);stroke-width:2}.lg{stroke:#f5c02a;stroke-width:2.6}'
            '.nd{fill:#0b2c57;stroke:rgba(170,212,255,.95);stroke-width:2.4}.hd,.bd{fill:none;stroke:#eaf3ff;stroke-width:2.4;stroke-linecap:round}'
            '.dim{opacity:.55}.you .nd{fill:#1d2a10;stroke:#f5c02a;stroke-width:3.4}.you .hd,.you .bd{stroke:#ffe08a}.halo{fill:url(#hl)}</style>'
            + ''.join(L) + ''.join(N) + youg + '</svg>')

def cover_html(kind):
    if kind == 'teaser':
        pill, h1, chips, dur, pos = 'Official Teaser · 1:33', 'When Will<br><em>You Join?</em>', ['Free To Join', 'Pre-Launch', '<b>4</b> Structures'], '1:33', '58% 42%'
        still = 'teaser-still.jpg'
    else:
        pill, h1, chips, dur, pos = 'Official Intro · 2:54', 'What Is<br><em>PRENET?</em>', ['<b>4</b> Structures', '<b>32</b> Languages', 'New Projects'], '2:54', '32% 50%'
        still = 'intro-still.jpg'
    css = BASE_CSS.replace('WPX', '1280px').replace('HPX', '720px') + f"""
.left{{position:absolute;left:64px;top:0;bottom:0;width:500px;display:flex;flex-direction:column;justify-content:center;gap:26px;z-index:2}}
.logo{{width:196px;height:auto;margin-bottom:6px}}
h1{{font-size:88px}}
.brand{{position:absolute;left:64px;bottom:42px;z-index:2}}
.pic{{position:absolute;right:64px;top:132px;width:452px;height:456px;border-radius:22px;overflow:hidden;z-index:2;
 border:2.5px solid rgba(245,192,42,.9);box-shadow:0 30px 60px rgba(0,8,30,.55),0 0 0 8px rgba(245,192,42,.10)}}
.pic img{{width:100%;height:100%;object-fit:cover;object-position:{pos}}}
.dur{{position:absolute;right:14px;bottom:14px;height:34px;padding:0 12px;border-radius:9px;background:rgba(3,14,32,.82);
 display:flex;align-items:center;font-weight:800;font-size:18px;letter-spacing:.04em}}
"""
    chips_html = ''.join(f'<span>{c}</span>' for c in chips)
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@600;700;800&display=swap"><style>{css}</style></head>
<body><div class="c"><div class="left"><img class="logo" src="file://{SRC}/prenet-logo.png" alt=""><span class="pill" style="align-self:flex-start"><i></i>{pill}</span>
<h1>{h1}</h1><div class="chips">{chips_html}</div></div>
<p class="brand">MTG 👑 | Your Digital Architect</p>
<figure class="pic"><img src="file://{SRC}/{still}" alt=""><span class="dur">{dur}</span></figure></div></body></html>"""

def og_html():
    css = BASE_CSS.replace('WPX', '1200px').replace('HPX', '630px') + """
.left{position:absolute;left:56px;top:50px;width:660px;display:flex;flex-direction:column;gap:22px;z-index:2}
h1{font-size:72px}
.sub{font-weight:600;font-size:25px;line-height:1.35;color:#d6e6ff;max-width:600px}
.addr{position:absolute;left:56px;bottom:46px;display:inline-flex;align-items:center;gap:12px;height:60px;padding:0 26px;border-radius:999px;z-index:2;
 background:linear-gradient(180deg,#ffd451,#f5b60f);color:#1b1300;font-weight:800;font-size:29px;box-shadow:0 12px 30px rgba(245,182,15,.35)}
.addr svg{width:26px;height:26px}
.right{position:absolute;right:40px;top:34px;width:430px;height:562px;z-index:2}
.right .logo{position:absolute;right:6px;top:4px;width:250px}
.right svg.net{position:absolute;left:0;top:92px;width:430px;height:338px}
.me{position:absolute;right:0;bottom:0;display:flex;align-items:center;gap:14px}
.me img{width:104px;height:104px;border-radius:50%;object-fit:cover;border:4px solid #f5c02a;box-shadow:0 0 0 6px rgba(245,192,42,.18),0 0 26px rgba(245,192,42,.45)}
.me span{font-weight:800;font-size:21px;line-height:1.2;text-align:right;color:#fff}
.me span small{display:block;font-weight:700;font-size:15px;letter-spacing:.12em;text-transform:uppercase;color:#ffd978}
.youtag{position:absolute;left:262px;top:200px;height:30px;padding:0 12px;border-radius:8px;background:#f5c02a;color:#1b1300;font-weight:800;font-size:17px;display:flex;align-items:center}
"""
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@600;700;800&display=swap"><style>{css}</style></head>
<body><div class="c"><div class="left"><span class="pill" style="align-self:flex-start"><i></i>Pre-Launch · Free Registration</span>
<h1>Get Your Free Place<br>Before PRENET<br><em>Launches.</em></h1>
<p class="sub">Watch the 1:33 teaser and the 2:54 intro, then claim your place with MTG.</p></div>
<span class="addr"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>mtgtribe.com/prenet</span>
<div class="right"><img class="logo" src="file://{SRC}/prenet-logo.png" alt="">{network().replace('<svg ', '<svg class="net" ', 1)}<span class="youtag">You</span>
<div class="me"><span><small>Invited by</small>MTG 👑</span><img src="file://{PHOTO}" alt=""></div></div></div></body></html>"""

def og_guide_html():
    """The guide's social preview: the question as the headline, and the idea in one glance: one gold YOU, four structures."""
    css = BASE_CSS.replace('WPX', '1200px').replace('HPX', '630px') + """
.left{position:absolute;left:56px;top:46px;width:600px;display:flex;flex-direction:column;gap:20px;z-index:2}
.logo{width:178px;height:auto}
h1{font-size:84px}
.sub{font-weight:700;font-size:27px;line-height:1.32;color:#d6e6ff;max-width:560px}
.addr{position:absolute;left:56px;bottom:44px;display:inline-flex;align-items:center;gap:12px;height:58px;padding:0 24px;border-radius:999px;z-index:2;
 background:linear-gradient(180deg,#ffd451,#f5b60f);color:#1b1300;font-weight:800;font-size:26px;box-shadow:0 12px 30px rgba(245,182,15,.35)}
.addr svg{width:24px;height:24px}
.grid{position:absolute;right:46px;top:52px;width:476px;height:526px;z-index:2}
.grid svg{width:100%;height:100%}
"""
    W, H = 476, 526
    cards = [(0, 0, 'Matrix'), (248, 0, 'Global Line'), (0, 296, 'Unilevel'), (248, 296, 'Binary')]
    def nd(x, y, r=9, g=False):
        return f'<circle cx="{x}" cy="{y}" r="{r}" class="{"ng" if g else "n"}"/>'
    def tree(kind, ox, oy):
        cx, top = ox + 114, oy + 78
        L, N = [], [nd(cx, top, 11, True)]
        if kind == 'Matrix':
            kids = [cx - 66, cx, cx + 66]
            for k in kids:
                L.append(f'<line x1="{cx}" y1="{top}" x2="{k}" y2="{top + 56}"/>'); N.append(nd(k, top + 56))
                for j in (-20, 0, 20):
                    L.append(f'<line x1="{k}" y1="{top + 56}" x2="{k + j}" y2="{top + 106}"/>'); N.append(nd(k + j, top + 106, 6))
        elif kind == 'Global Line':
            for i in range(1, 6):
                y = top + i * 25; L.append(f'<line x1="{cx}" y1="{y - 25}" x2="{cx}" y2="{y}"/>'); N.append(nd(cx, y, 7))
        elif kind == 'Unilevel':
            kids = [cx - 78, cx - 39, cx, cx + 39, cx + 78]
            for i, k in enumerate(kids):
                L.append(f'<line x1="{cx}" y1="{top}" x2="{k}" y2="{top + 56}"/>'); N.append(nd(k, top + 56, 8))
                if i in (1, 3):
                    for j in (-14, 14):
                        L.append(f'<line x1="{k}" y1="{top + 56}" x2="{k + j}" y2="{top + 104}"/>'); N.append(nd(k + j, top + 104, 6))
        else:
            for k in (cx - 56, cx + 56):
                L.append(f'<line x1="{cx}" y1="{top}" x2="{k}" y2="{top + 56}"/>'); N.append(nd(k, top + 56))
                for j in (-28, 28):
                    L.append(f'<line x1="{k}" y1="{top + 56}" x2="{k + j}" y2="{top + 106}"/>'); N.append(nd(k + j, top + 106, 7))
        return ''.join(L), ''.join(N)
    body = []
    for ox, oy, name in cards:
        l, n = tree(name, ox, oy)
        body.append(f'<rect x="{ox}" y="{oy}" width="228" height="230" rx="20" class="card"/><text x="{ox + 20}" y="{oy + 38}" class="lb">{name.upper()}</text>{l}{n}')
    # one registration: the gold YOU in the middle, joined to each card's own gold node
    yx, yy = 238, 263
    joins = ''.join(f'<path d="M{yx} {yy} L{ox + 114} {oy + 78}" class="j"/>' for ox, oy, _ in cards)
    you = (f'<circle cx="{yx}" cy="{yy}" r="44" class="halo"/><circle cx="{yx}" cy="{yy}" r="30" class="you"/>'
           f'<text x="{yx}" y="{yy + 7}" class="yt">YOU</text>')
    svg = (f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg"><defs><radialGradient id="hl"><stop offset="0" stop-color="#f5c02a" stop-opacity=".6"/>'
           '<stop offset="1" stop-color="#f5c02a" stop-opacity="0"/></radialGradient></defs><style>'
           '.card{fill:rgba(6,28,62,.82);stroke:rgba(160,205,255,.34);stroke-width:1.6}.lb{font:800 17px Manrope;letter-spacing:.12em;fill:#ffe29a}'
           'line{stroke:rgba(140,195,255,.6);stroke-width:2}.n{fill:#0b2c57;stroke:rgba(190,222,255,.95);stroke-width:2.2}'
           '.ng{fill:#2a2a0e;stroke:#f5c02a;stroke-width:3}.j{stroke:#f5c02a;stroke-width:2.4;stroke-dasharray:5 6;opacity:.75}'
           '.halo{fill:url(#hl)}.you{fill:#f5c02a;stroke:#fff3c4;stroke-width:3}.yt{font:800 17px Manrope;fill:#1b1300;text-anchor:middle;letter-spacing:.04em}'
           '</style>' + joins + ''.join(body) + you + '</svg>')
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@600;700;800&display=swap"><style>{css}</style></head>
<body><div class="c"><div class="left"><img class="logo" src="file://{SRC}/prenet-logo.png" alt=""><span class="pill" style="align-self:flex-start"><i></i>Independent Guide</span>
<h1>What Is<br><em>PRENET?</em></h1>
<p class="sub">How it works, is it legit, and how to join free, in plain words.</p></div>
<span class="addr"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>mtgtribe.com/prenet/what-is-prenet</span>
<div class="grid">{svg}</div></div></body></html>"""

SHOOT = r"""const { chromium } = require('playwright');
(async () => { const [dir, ...jobs] = process.argv.slice(2); const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
 for (const j of jobs) { const [n, w, h, s] = j.split(':'); const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: +s });
  await p.goto('file://' + dir + '/' + n + '.html', { waitUntil: 'networkidle' });
  for (const f of ['800 40px Manrope', '700 40px Manrope', '600 40px Manrope', '40px "Noto Color Emoji"']) await p.evaluate(f => document.fonts.load(f), f);
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200); await p.screenshot({ path: dir + '/' + n + '.png' }); await p.close(); }
 await b.close(); })();"""

def clean_cover(kind):
    """A clean 16:9 cover: the still itself, a soft vignette, and a calmer middle so the gold play button stands out."""
    from PIL import ImageDraw, ImageFilter
    src = Image.open(os.path.join(SRC, kind + '-still.jpg')).convert('RGB')
    w, h = 1280, 720
    s = max(w / src.width, h / src.height)
    im = src.resize((round(src.width * s), round(src.height * s)), Image.LANCZOS)
    im = im.crop(((im.width - w) // 2, (im.height - h) // 2, (im.width - w) // 2 + w, (im.height - h) // 2 + h))
    shade = Image.new('L', (w, h), 0); d = ImageDraw.Draw(shade)
    for i in range(60):                                   # vignette: darker towards the edges
        f = i / 60
        d.rectangle((int(f * w * .5), int(f * h * .5), int(w - f * w * .5), int(h - f * h * .5)), fill=int(120 * (1 - f) ** 2.2))
    spot = Image.new('L', (w, h), 0); ImageDraw.Draw(spot).ellipse((w // 2 - 190, h // 2 - 150, w // 2 + 190, h // 2 + 150), fill=70)
    shade = Image.composite(Image.new('L', (w, h), 255), shade, Image.new('L', (w, h), 0))
    mask = Image.eval(Image.blend(shade, spot.filter(ImageFilter.GaussianBlur(70)), .5), lambda v: min(150, v * 2))
    out = Image.composite(Image.new('RGB', (w, h), (2, 10, 26)), im, mask)
    for wd in (1280, 640):
        dst = os.path.join(IMG, f'prenet-{kind}-cover-{wd}.webp')
        out.resize((wd, wd * 9 // 16), Image.LANCZOS).save(dst, 'WEBP', quality=86, method=6)
        print(dst, os.path.getsize(dst) // 1024, 'KB')

def main(which):
    tmp = tempfile.mkdtemp(prefix='prenet-art-')
    open(os.path.join(tmp, 'shoot.js'), 'w').write(SHOOT)
    jobs = []
    for k in which:
        if k in ('teaser', 'intro', 'howitworks'):
            clean_cover(k)
        elif k == 'og-guide':
            open(os.path.join(tmp, 'og-guide.html'), 'w').write(og_guide_html()); jobs.append('og-guide:1200:630:1')
        elif k == 'og':
            open(os.path.join(tmp, 'og.html'), 'w').write(og_html()); jobs.append('og:1200:630:1')
    if not jobs: return
    env = dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
    subprocess.run(['node', os.path.join(tmp, 'shoot.js'), tmp] + jobs, check=True, env=env)
    if not jobs: return
    for k in [k for k in which if k in ('og', 'og-guide')]:
        im = Image.open(os.path.join(tmp, k + '.png')).convert('RGB')
        if k in ('og', 'og-guide'):
            out = os.path.join(IMG, 'og-prenet.jpg' if k == 'og' else 'og-prenet-guide.jpg')
            for q in (88, 84, 80, 76, 72):
                im.save(out, 'JPEG', quality=q, optimize=True, progressive=True)
                if os.path.getsize(out) < 190_000: break
            print(out, im.size, os.path.getsize(out) // 1024, 'KB')
        else:
            for wd in (1280, 640):
                out = os.path.join(IMG, f'prenet-{k}-cover-{wd}.webp')
                im.resize((wd, wd * 9 // 16), Image.LANCZOS).save(out, 'WEBP', quality=86, method=6)
                print(out, os.path.getsize(out) // 1024, 'KB')
    print('sources in', tmp)

if __name__ == '__main__':
    main(sys.argv[1:] or ['teaser', 'intro', 'howitworks', 'og', 'og-guide'])
