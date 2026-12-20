"""Standalone copies of MTG's Parity page, mtgtribe.com/parity (MTG, 18 Dec 2026: a friend asked for the page's HTML files to share on
GitHub; MTG: "Yes, make the standalone copy with his invitation link").

    python3 parity/_build/standalone.py <slug> [out_dir]

reads parity/_build/copies/<slug>.json and writes a folder that works on its own on any host (GitHub Pages, any web host, a sub-folder):
index.html, img/, media/, fonts/, assets/, manifest.webmanifest, README.md, .nojekyll. Default out_dir: /home/user/parity-<slug>
(outside this repo: the folder holds about 84 MB of video and becomes its own repository).

The json:
  name       the name shown on the page (first name or short name, 12 letters or less: it sits in the top bar)
  ref        their Parity invitation link, https://parity.club/join?ref=CODE
  whatsapp   their WhatsApp number with country code, digits only (27821234567)
  photo      optional: a picture file (square works best) for the top bar and the link preview; without it, their initial
  site       optional: the address the copy will live at (https://name.github.io/parity/), for the link preview picture

What changes against MTG's page: every Join button opens their link; their name (and photo or initial) where MTG's is; their WhatsApp on
every help button; the proof of payment video is the neutral cut (no MTG name, music or signature); the link preview shows their name and
no address; nothing of MTG anywhere (text, links, numbers, code notes, favicon); noindex, no structured data, canonical, keywords or sitemap,
so it never competes with MTG's page in search. Parity's explainer and 2FA tutorial are Parity's own videos and stay as they are.

Build MTG's page first (build.py): the copy is made from parity/index.html, so it always carries the latest version of the page.
Every swap is checked: the build stops when one finds nothing, or when MTG's name, link, number or addresses are left anywhere.
Needs Playwright (the link preview, through tools/parity/covers.py), Pillow and npx (terser, to drop the code notes and keep the code readable). No em or en dashes.
"""
import glob, hashlib, html, json, os, re, shutil, subprocess, sys, tempfile, urllib.parse
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'tools', 'parity'))
import covers  # noqa: E402  (the link preview is MTG's, redrawn with their name)

MTG_REF = 'https://parity.club/join?ref=64A37BC04B7F'
MTG_WA = '27721714626'
LEFT = [r'\bMTG\b', 'mtgtribe', 'musathegiant', MTG_WA, '64A37BC04B7F', 'Digital Architect', r'\bMusa', 'mtg-face', 'mtg-photo',
        'mtg-player', 'MTG TRIBE', '👑']

slug = sys.argv[1]
# a .json path works too (a copy whose settings stay out of this repository, e.g. one with the new owner's GitHub Pages address)
cfg_path = slug if slug.endswith('.json') else os.path.join(HERE, 'copies', slug + '.json')
slug = os.path.basename(slug)[:-5] if slug.endswith('.json') else slug
cfg = json.load(open(cfg_path, encoding='utf-8'))
# placeholder: true makes a copy for someone whose details are not known yet (MTG, 18 Dec 2026: "hand me something I can send to David,
# then he can take things from there"): name "Your Name", ref ...?ref=YOURCODE, whatsapp 10000000000; their own team swaps them with the
# README's find and replace table. The WhatsApp message carries no name and the link preview no "Invited by" block, so neither needs redrawing.
PH = bool(cfg.get('placeholder'))
OUT = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else os.path.join('/home/user', 'parity-' + slug))
name = cfg['name'].strip()
ref = cfg['ref'].strip()
wa = re.sub(r'\D', '', str(cfg['whatsapp']))
photo = cfg.get('photo')
site = (cfg.get('site') or '').strip()
if site and not site.endswith('/'): site += '/'
assert re.fullmatch(r'https://parity\.club/join\?ref=[A-Za-z0-9]+', ref), 'ref must look like https://parity.club/join?ref=CODE'
assert ref != MTG_REF and wa != MTG_WA, 'that is MTG\'s own link or number'
assert 8 <= len(wa) <= 15, 'whatsapp: digits with the country code'
assert 0 < len(name) <= 12, 'name: 12 letters or less (it sits in the top bar)'
N = html.escape(name, quote=True)
WA = 'https://wa.me/' + wa + '?text=' + urllib.parse.quote("Hi, I'm on your Parity page and I have a question." if PH
                                                             else f"Hi {name}, I'm on your Parity page and I have a question.")

def sub(s, old, new, n=None):
    c = s.count(old)
    assert c and (n is None or c == n), f'expected {n or "some"} of {old[:90]!r}, found {c}'
    return s.replace(old, new)
def rsub(s, pat, new, n=None, flags=0):
    s2, c = re.subn(pat, new, s, flags=flags)
    assert c and (n is None or c == n), f'expected {n or "some"} of /{pat[:90]}/, found {c}'
    return s2
def terser(js):
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as f: f.write(js)
    # readable, not squeezed: their team edits this code (David, 18 Dec 2026: "make our own modifications"); only MTG's notes go
    r = subprocess.run(['npx', '-y', 'terser@5', f.name, '-f', 'beautify=true,comments=false'], capture_output=True, text=True, check=True)
    os.unlink(f.name)
    return r.stdout.strip()

s = open(os.path.join(REPO, 'parity', 'index.html'), encoding='utf-8').read()

# ---- head: their page, hidden from search
s = rsub(s, r'<script type="application/ld\+json">.*?</script>\n?', '', flags=re.S)
s = sub(s, 'Join Parity Club With MTG ($1,000 To Start)</title>', f'Join Parity Club With {N} ($1,000 To Start)</title>', 1)
s = rsub(s, r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex, nofollow">', 1)
s = rsub(s, r'<meta name="keywords" content="[^"]*">\n', '', 1)
s = sub(s, '<meta name="author" content="MTG">', f'<meta name="author" content="{N}">', 1)
s = rsub(s, r'<link rel="canonical"[^>]*>\n', '', 1)
s = rsub(s, r'<link rel="alternate" hreflang[^\n]*\n', '', 1)
s = sub(s, 'href="/parity/manifest.webmanifest"', 'href="manifest.webmanifest"', 1)
s = sub(s, '<meta property="og:site_name" content="MTG TRIBE">', '<meta property="og:site_name" content="Parity Arbitrage">', 1)
s = rsub(s, r'<meta property="og:url" content="[^"]*">\n', f'<meta property="og:url" content="{site}">\n' if site else '', 1)
s = rsub(s, r'https://mtgtribe\.com/parity/img/og-parity\.jpg\?v=\w+', (site or '') + 'img/og-parity.jpg', 3)
s = rsub(s, r'<meta property="og:image:alt" content="[^"]*">',
         f'<meta property="og:image:alt" content="Same event, two prices, Parity finds the gap: {N}&#x27;s Parity page">', 1)
s = sub(s, '<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png?v=2">',
        '<link rel="icon" type="image/png" sizes="192x192" href="img/app-192.png">', 1)
s = sub(s, '<link rel="preconnect" href="https://media.mtgtribe.com">\n', '', 1)
s = sub(s, "if(location.protocol==='http:'&&location.hostname==='mtgtribe.com')location.replace('https:'+location.href.slice(5));", '', 1)

# ---- files: everything from the copy's own folders
s = sub(s, '/parity/img/', 'img/')
s = sub(s, 'https://media.mtgtribe.com/parity/media/', 'media/')
s = sub(s, '/prenet/fonts/', 'fonts/')
s = rsub(s, r'/assets/tribe/mtg-player\.js\?v=\w+', 'assets/player.js', 1)
s = rsub(s, r'/assets/video-return\.js\?v=\w+', 'assets/video-return.js', 1)
s = rsub(s, r'/assets/updown\.js\?v=\w+', 'assets/updown.js', 1)
# the 2FA tutorial: MTG's page plays his own (2:35, his voice, name and theme song); every copy keeps Parity's own 0:53 video and its poster
s = sub(s, 'media/parity-arbitrage-2fa-setup-tutorial', 'media/parity-arbitrage-2fa-setup-google-authenticator')
_p2fa = 'parity/img/parity-arbitrage-2fa-setup-poster.webp'
s = rsub(s, r'img/parity-arbitrage-2fa-setup-tutorial-poster\.webp(\?v=\w+)?', lambda m: 'img/parity-arbitrage-2fa-setup-poster.webp'
         + ('?v=' + hashlib.md5(open(os.path.join(REPO, _p2fa), 'rb').read()).hexdigest()[:8] if m.group(1) else ''))
s = sub(s, 'Watch How (2:35)', 'Watch How (0:53)', 1)
s = sub(s, 'Watch The 2FA Video (2:35)', 'Watch The 2FA Video (0:53)', 1)
s = sub(s, '"d":"2:35"', '"d":"0:53"', 1)
s = sub(s, "MTG&#x27;s step-by-step video shows every tap.", "Parity&#x27;s 53 second video shows every tap.")
s = s.replace("MTG's step-by-step video shows every tap.", "Parity's 53 second video shows every tap.")
# the proof of payment tutorial is the neutral cut (2:06, the same take without MTG's name, theme song or signature)
s = sub(s, 'Watch How (2:11)', 'Watch How (2:06)')
s = sub(s, '"d":"2:11"', '"d":"2:06"', 1)
# Everybody Sees The Game: MTG's page plays his own cut (his address on the end card); every copy plays the neutral cut (1:50, "Ask the
# person who shared this video for your invitation", Leo's voice, 1:57; MTG, 18 Dec 2026: "I will use the rest of the videos for other people")
s = sub(s, 'parity-arbitrage-everybody-sees-the-game-9x16', 'parity-everybody-sees-the-game-story-9x16')   # the vertical cut, in the pop-up phone
s = sub(s, '<span class="pl-tx">2:08</span>', '<span class="pl-tx">1:57</span>', 1)
s = sub(s, '"d":"2:08"', '"d":"1:57"', 1)
s = sub(s, 'Everybody Sees The Game (2:08)', 'Everybody Sees The Game (1:57)', 1)
# explainer 1, What Is A Prediction Market?: MTG's page plays its own cut ("tap any gold Join button"); every copy plays the neutral cut (2:56, "Ask the
# person who shared this video to show you, step by step"), the same take (tools/parity-explainers/README.md)
s = sub(s, 'what-is-a-prediction-market-parity-arbitrage-9x16', 'parity-what-is-a-prediction-market-story-9x16')
s = sub(s, 'Watch This First (3:02)', 'Watch This First (2:56)', 1)
s = sub(s, 'What Is A Prediction Market? (3:02)', 'What Is A Prediction Market? (2:56)', 1)
s = sub(s, '"d":"3:02"', '"d":"2:56"', 1)
# explainer 4, the compensation plan: MTG's page plays its own cut (4:46, "tap any gold Join button"); every copy plays the neutral cut (4:43,
# "Ask the person who shared this video to help you start"), the same take
s = sub(s, 'parity-arbitrage-compensation-plan-explained-9x16', 'parity-arbitrage-compensation-plan-story-9x16')
s = sub(s, 'Watch The Compensation Plan (4:46)', 'Watch The Compensation Plan (4:43)', 1)
s = sub(s, '"d":"4:46"', '"d":"4:43"', 1)

# the video pages (mtgtribe.com/parity/videos/) are MTG's own: the copy is one page, so the footer's links to them go
s = rsub(s, r'<p class="vids">.*?</p>', '', 1)

# ---- their name, photo or initial, and WhatsApp
face = (f'<img src="img/inviter-96.webp" width="28" height="28" alt="">' if photo
        else f'<span class="ini" aria-hidden="true">{html.escape(name[0].upper())}</span>')
s = rsub(s, r'<img src="img/mtg-face-96\.webp\?v=\w+" width="28" height="28" alt="">', face, 1)
s = sub(s, '<span class="it">Invited By </span><b>MTG</b>', f'<span class="it">Invited By </span><b>{N}</b>', 1)
s = rsub(s, r'https://wa\.me/' + MTG_WA + r'\?text=[^"]*', WA.replace('\\', '\\\\'))
for old, new, n in [
        ('WhatsApp MTG', f'WhatsApp {N}', 2),
        ('<b>MTG Helps You</b>', f'<b>{N} Helps You</b>', 1),
        ('Questions? Chat With MTG', f'Questions? Chat With {N}', 2),
        ("MTG's link is your invitation", f"{N}'s link is your invitation", None),
        ('MTG is one message away', f'{N} is one message away', 1),
        ('with MTG as your inviter', f'with {N} as your inviter', None),
        ('ask MTG anything before you start', f'ask {N} anything before you start', None),
        ('Message MTG on WhatsApp and he will walk you through it, step by step.',
         f'Message {N} on WhatsApp, and you&#x27;ll be guided through it, step by step.', 1),
        ('and MTG is with you every step of the way.', f'and {N} is with you every step of the way.', 1),
        ("<footer class=\"foot\"><p>MTG's own page", f"<footer class=\"foot\"><p>{N}'s own page", 1),
        (' <a href="https://www.musathegiant.com/privacy-policy.html" target="_blank" rel="noopener">Privacy Policy</a>', '', 1),
        ('<p class="mtg">MTG 👑 | Your Digital Architect</p>', f'<p class="mtg">{N}</p>', 1)]:
    s = sub(s, old, new, n)
s = sub(s, MTG_REF, ref)

# ---- code notes out: CSS comments, and every inline script through terser (the tiny head script and the data block stay)
s = re.sub(r'<style>(.*?)</style>', lambda m: '<style>' + re.sub(r'/\*.*?\*/', '', m.group(1), flags=re.S) + '</style>', s, flags=re.S)
def mini(m):
    js = m.group(1)
    return '<script>' + (terser(js) if len(js) > 1000 else js) + '</script>'
s = re.sub(r'<script>(.*?)</script>', mini, s, flags=re.S)
# their initial, styled like MTG's photo ring
s = s.replace('.inv img{', '.inv .ini{flex:none;display:grid;place-items:center;width:28px;height:28px;border-radius:50%;'
        'background:linear-gradient(180deg,#ffe08a,#e9b04a);color:#1d1400;font:800 .82rem/1 var(--font);box-shadow:0 0 0 2px var(--gold)}.inv img{', 1)  # the first rule (a phone rule repeats the selector)
s = sub(s, '.inv img{width:26px;height:26px}', '.inv img,.inv .ini{width:26px;height:26px}', 1)
s = sub(s, '.mk{width:34px;height:34px}', '.mk{flex:none;width:34px;height:34px}', 1)  # a name longer than MTG's must not squeeze the logo
s = re.sub(r'\n{3,}', '\n\n', s)

# ---- write the folder
if os.path.isdir(OUT):
    for p in os.listdir(OUT):
        if p == '.git': continue
        q = os.path.join(OUT, p)
        shutil.rmtree(q) if os.path.isdir(q) else os.remove(q)
for d in ('img', 'media', 'fonts', 'assets'): os.makedirs(os.path.join(OUT, d), exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(s)
# the top bar: MTG's page shows "MTG" next to his photo down to 360 px; a longer name would cover the word Parity, so the builder measures
# the widest screen where the name does not fit beside the logo (5 px steps, 320 to 640) and shows only the photo or initial below it
FIT = r'''const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:640,height:700}});await p.goto(process.argv[2]);let worst=0;
 for(let w=320;w<=640;w+=5){await p.setViewportSize({width:w,height:700});
  const bad=await p.evaluate(()=>{const n=document.querySelector('.inv b');const bn=document.querySelector('.bn'),inv=document.querySelector('.inv');
   const r=document.createRange();r.selectNodeContents(bn);const t=r.getBoundingClientRect();
   return (getComputedStyle(n).display!=='none'&&t.right+8>inv.getBoundingClientRect().left)||document.documentElement.scrollWidth>innerWidth});
  if(bad)worst=w;}
 console.log(worst);await b.close();})();'''
def worst():
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False) as f: f.write(FIT)
    r = subprocess.run(['node', f.name, 'file://' + os.path.join(OUT, 'index.html')], capture_output=True, text=True, check=True)
    os.unlink(f.name)
    return int(r.stdout.strip().splitlines()[-1])
w = worst()
if w:
    s = sub(s, '</head>', f'<style>@media (max-width:{w}px){{.inv b{{display:none}}.inv{{padding:3px}}}}</style>\n</head>', 1)
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(s)
    assert worst() == 0, 'the top bar still does not fit'
print(f'top bar: {name} shown from {w + 1 if w else 320} px wide' + (f', initial or photo only below' if w else ''))
open(os.path.join(OUT, '.nojekyll'), 'w').write('')
P = lambda *a: os.path.join(REPO, *a)
for f in ['parity-arbitrage-explained-cover-640.webp', 'parity-arbitrage-explained-cover-768.webp', 'parity-arbitrage-explained-cover-960.webp',
          'parity-arbitrage-explained-cover-1280.webp', 'parity-arbitrage-2fa-setup-poster.webp', 'parity-arbitrage-everybody-sees-the-game-cover-640.webp', 'parity-arbitrage-everybody-sees-the-game-cover-768.webp',
          'parity-arbitrage-everybody-sees-the-game-cover-960.webp', 'parity-arbitrage-everybody-sees-the-game-cover-1280.webp', 'parity-arbitrage-everybody-sees-the-game-poster.webp', 'what-is-a-prediction-market-parity-arbitrage-poster.webp', 'parity-arbitrage-why-now-founder-ceo-jd-osorio-poster.webp', 'parity-arbitrage-compensation-plan-poster.webp', 'is-parity-arbitrage-crypto-trading-poster.webp', 'how-to-start-parity-arbitrage-first-week-poster.webp', 'parity-arbitrage-founder-ceo-jd-osorio-96.webp', 'parity-arbitrage-founder-ceo-jd-osorio-192.webp', 'app-192.png', 'app-512.png', 'app-maskable-512.png', 'app-apple-180.png']:
    shutil.copy2(P('parity', 'img', f), os.path.join(OUT, 'img', f))
shutil.copy2(P('parity', 'img', 'parity-proof-neutral-poster.webp'), os.path.join(OUT, 'img', 'parity-arbitrage-proof-of-payment-poster.webp'))
for f, src in [('parity-arbitrage-explained.mp4', None), ('parity-arbitrage-explained-1080p.mp4', None), ('parity-arbitrage-2fa-setup-google-authenticator.mp4', None),
               ('parity-arbitrage-2fa-setup-google-authenticator-1080p.mp4', None), ('parity-arbitrage-proof-of-payment-deposit-tutorial.mp4', 'parity-proof-of-payment-neutral.mp4'),
               ('parity-arbitrage-proof-of-payment-deposit-tutorial-1080p.mp4', 'parity-proof-of-payment-neutral-1080p.mp4'),
               ('parity-everybody-sees-the-game-story-9x16.mp4', 'parity-everybody-sees-the-game-9x16-720p.mp4'),
               ('parity-everybody-sees-the-game-story-9x16-1080p.mp4', 'parity-everybody-sees-the-game-9x16.mp4'),
               ('parity-what-is-a-prediction-market-story-9x16.mp4', 'parity-what-is-a-prediction-market-9x16-720p.mp4'),
               ('parity-what-is-a-prediction-market-story-9x16-1080p.mp4', 'parity-what-is-a-prediction-market-9x16.mp4'),
               ('parity-arbitrage-compensation-plan-story-9x16.mp4', 'parity-arbitrage-compensation-plan-9x16-720p.mp4'),
               ('parity-arbitrage-compensation-plan-story-9x16-1080p.mp4', 'parity-arbitrage-compensation-plan-9x16.mp4'),
               ('parity-arbitrage-why-now-founder-ceo-jd-osorio-9x16.mp4', None), ('parity-arbitrage-why-now-founder-ceo-jd-osorio-9x16-1080p.mp4', None),
               ('is-parity-arbitrage-crypto-trading-9x16.mp4', None), ('is-parity-arbitrage-crypto-trading-9x16-1080p.mp4', None),   # explainer 5: the page cut, nothing of MTG in it
               ('how-to-start-parity-arbitrage-first-week-9x16.mp4', None), ('how-to-start-parity-arbitrage-first-week-9x16-1080p.mp4', None)]:   # explainer 6: the page cut, the same
    shutil.copy2(P('parity', 'media', src or f), os.path.join(OUT, 'media', f))
shutil.copy2(P('prenet', 'fonts', 'manrope-latin.woff2'), os.path.join(OUT, 'fonts', 'manrope-latin.woff2'))
player = open(P('assets', 'tribe', 'mtg-player.js'), encoding='utf-8').read()
player = sub(player, 'On mtgtribe.com it plays right here, in this laptop.', 'On the live page it plays right here, in this laptop.', 1)
vr = open(P('assets', 'video-return.js'), encoding='utf-8').read()
vr = sub(vr, 's.src="/assets/updown.js?v=1"', 's.src="assets/updown.js"', 1)
for f, js in [('player.js', player), ('video-return.js', vr), ('updown.js', open(P('assets', 'updown.js'), encoding='utf-8').read())]:
    open(os.path.join(OUT, 'assets', f), 'w', encoding='utf-8').write(terser(js) + '\n')
json.dump({'name': 'Parity Arbitrage', 'short_name': 'Parity', 'description': 'Same event. Two prices. Parity finds the gap.',
           'start_url': './?app=1', 'scope': './', 'display': 'standalone', 'background_color': '#06141b', 'theme_color': '#071821',
           'icons': [{'src': 'img/app-192.png', 'sizes': '192x192', 'type': 'image/png'},
                     {'src': 'img/app-512.png', 'sizes': '512x512', 'type': 'image/png'},
                     {'src': 'img/app-maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]},
          open(os.path.join(OUT, 'manifest.webmanifest'), 'w'), indent=1)

# their photo (top bar) and the link preview with their name
if photo:
    im = ImageOps.fit(Image.open(photo).convert('RGB'), (96, 96), Image.LANCZOS)
    im.save(os.path.join(OUT, 'img', 'inviter-96.webp'), 'WEBP', quality=84, method=6)
og = covers.OG
og = sub(og, 'mtgtribe.com/parity</div>', html.escape(re.sub(r'^https?://|/$', '', site) if site and not PH else 'Join Parity Today') + '</div>', 1)
og = sub(og, 'MTG &#128081;', N, 1)
if PH:
    og = rsub(og, r'<div style="position:absolute;right:56px;bottom:40px.*?\n</div>\n', '', 1, flags=re.S)
elif photo:
    covers.PHOTO = 'file://' + os.path.abspath(photo)
else:
    og = sub(og, '<div style="width:100%;height:100%;border-radius:50%;background:url(PHOTO) center/cover"></div>',
             '<div style="width:100%;height:100%;border-radius:50%;display:grid;place-items:center;background:#0b2230;color:#ffe08a;'
             f'font-weight:800;font-size:56px">{html.escape(name[0].upper())}</div>', 1)
im = covers.shoot(og, 1200, 630, 1)
for q in (88, 84, 80, 76):
    im.save(os.path.join(OUT, 'img', 'og-parity.jpg'), 'JPEG', quality=q, optimize=True, progressive=True)
    if os.path.getsize(os.path.join(OUT, 'img', 'og-parity.jpg')) < 200 * 1024: break

PH_README = f"""# Parity Arbitrage: a one-page website, ready to publish

A one-page website for Parity Arbitrage (parity.club). It works on its own: every picture, video, font and script is in this
repository. It comes with placeholders: put in your own invitation link, WhatsApp number and name before you share it.

## 1. Put in your details (about 5 minutes)

On this repository's page on GitHub, press the **.** key (full stop): GitHub opens its editor in the browser. Open `index.html`,
open **Find and Replace** (Ctrl+H on Windows, Cmd+Option+F on a Mac), and replace each placeholder with **Replace All**:

| Find | Replace with | Example |
|---|---|---|
| `YOURCODE` | your Parity invitation code: the part after `ref=` in your invitation link | `ABC123DEF456` |
| `10000000000` | your WhatsApp number: country code and number, digits only | `447700900123` |
| `Your Name` | the name visitors see (a first name works best) | `David` |
| `aria-hidden="true">Y</span>` | the same, with your first initial in place of Y (the round badge in the top bar) | `aria-hidden="true">D</span>` |

Then open **Source Control** (the branch icon on the left), type a short message and tap **Commit and Push**.

Optional, a photo instead of the initial: upload a small square picture as `img/photo.webp`, then replace
`<span class="ini" aria-hidden="true">D</span>` with `<img src="img/photo.webp" width="28" height="28" alt="">`.

## 2. Publish it free on GitHub Pages

1. GitHub Pages is free for **public** repositories: **Settings**, **General**, scroll to **Danger Zone**, **Change visibility**, **Public**.
2. **Settings**, then **Pages** (in the menu on the left).
3. Under **Build and deployment**, set **Source** to **Deploy from a branch**, **Branch** to **main** and the folder to **/ (root)**. Tap **Save**.
4. Wait a minute or two and refresh: the page's address appears at the top of that screen.

The link preview (the picture people see when the link is pasted on WhatsApp or Facebook) is set for {site or 'this repository on GitHub Pages'}.
If the page lives at another address, replace `{site or 'img/og-parity.jpg'}` in `index.html` with the new address (keep the ending slash).
You can also upload everything to any other web host.

## Good to know

- The page tells search engines not to list it (noindex), on purpose.
- The videos: Parity's own explainer (2:18) and 2FA tutorial (0:53), a step by step proof of payment tutorial (2:06), and Everybody Sees The Game (1:50), Parity's story told as one basketball shot.
- The words make no income promises and show no returns. Keep it that way if you edit them.
"""
open(os.path.join(OUT, 'README.md'), 'w', encoding='utf-8').write(PH_README if PH else f"""# Parity Arbitrage page: {name}

A one-page website for Parity Arbitrage (parity.club), ready to publish. Every Join button opens {name}'s Parity invitation link,
and every help button opens {name}'s WhatsApp. It works on its own: every picture, video, font and script is in this folder.

## Publish it free on GitHub Pages

1. Open this repository on GitHub.
2. Tap **Settings**, then **Pages** (in the menu on the left).
3. Under **Build and deployment**, set **Source** to **Deploy from a branch**, **Branch** to **main** and the folder to **/ (root)**. Tap **Save**.
4. Wait a minute or two and refresh: the page's address appears at the top of that screen.

GitHub Pages is free for public repositories. You can also upload the whole folder to any other web host.

## Change your details

- Invitation link: in `index.html`, search for `{ref}` and replace every match with the new link.
- WhatsApp number: search for `wa.me/{wa}` and replace the number (country code, digits only).
- Name: search for `{name}`.

## Good to know

- The page tells search engines not to list it (noindex), on purpose.
- The videos are Parity's explainer and 2FA tutorial, a step by step proof of payment tutorial, and Everybody Sees The Game.
- The words make no income promises. Keep it that way if you edit them.
""")

# ---- nothing of MTG may be left, and no address may point at the site root
bad = []
for f in glob.glob(os.path.join(OUT, '**', '*'), recursive=True):
    if not re.search(r'\.(html|js|css|json|webmanifest|md)$', f): continue
    t = open(f, encoding='utf-8').read()
    for pat in LEFT:
        for m in re.finditer(pat, t): bad.append(f'{os.path.relpath(f, OUT)}: {pat}: {t[max(0, m.start() - 50):m.end() + 30]!r}')
    if f.endswith('.html'):
        for m in re.finditer(r'(?:src|href|srcset|imagesrcset|"p")\s*[=:]\s*"/(?!/)', t): bad.append(f'{os.path.relpath(f, OUT)}: root path {t[m.start():m.end() + 40]!r}')
        for m in re.finditer(r'[\u2013\u2014]', t): bad.append(f'{os.path.relpath(f, OUT)}: a dash')
if bad:
    print('\n'.join(bad[:40])); sys.exit(f'STOPPED: {len(bad)} traces of MTG or root paths left in {OUT}')
size = sum(os.path.getsize(f) for f in glob.glob(os.path.join(OUT, '**', '*'), recursive=True) if os.path.isfile(f))
print(f'{OUT}: {name}, {ref}, WhatsApp +{wa}; {size / 1e6:.1f} MB; nothing of MTG left')
