"""The template for copies of MTG's Parity page (MTG, 20 Dec 2026: "create a template for the copies of my clients, of my Parity clients ...
I want the template to have everything, all the videos, and get updated accordingly when I update my original page ... whenever I'm making the
video and posting it on my website ... those my client copies also get updated, but with a video that is ... done in my voice, but ... mustn't
introduce me ... mustn't have my theme music ... mustn't have my signature ... Just remove my personal branding, my links, and all that").

Two kinds of copy, one template:

  hosted      mtgtribe.com/parity/<slug>/, from parity/_build/clients/<slug>.json. build.py rebuilds every one of them each time it builds
              MTG's page, so a change to his page (a new section, a new video, new words) reaches every client copy on the next publish.
              The videos play from media.mtgtribe.com like his; nothing is copied.
  standalone  a folder that works on any host (parity/_build/standalone.py <slug> with parity/_build/copies/<slug>.json): everything in it.
              It is a snapshot: make it again after a change.

How a copy is made: base() builds MTG's page once more with every video in build.COPY swapped for its copy cut (so every button, label and
the player's data say the copy cut's length), every video in build.CLEAN as it is, and stops when a video is in neither. Then personalise()
puts in the client: their invitation link on every Join button, their WhatsApp on every help button, their name, photo or initial, and takes
out everything of MTG (his name, number, link, photo, rank, privacy page, the video pages, the structured data); noindex, never in a sitemap.
check() stops the build if anything of MTG is left.

A client json: name (12 letters or less), ref (https://parity.club/join?ref=CODE), whatsapp (digits with the country code), optional photo
(a picture file, square works best; kept outside the website) and team (who sent them, for MTG's records). No em or en dashes."""
import contextlib, glob, hashlib, html, http.server, json, os, re, shutil, socketserver, subprocess, sys, tempfile, threading, urllib.parse
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(REPO, 'tools', 'parity'))
MTG_REF = 'https://parity.club/join?ref=64A37BC04B7F'
MTG_WA = '27721714626'
LEFT = [r'\bMTG\b', 'mtgtribe', 'musathegiant', MTG_WA, '64A37BC04B7F', 'Digital Architect', r'\bMusa', 'mtg-face', 'mtg-photo',
        'mtg-player', 'MTG TRIBE', '👑']
# the folders of /parity/ that are not client copies (a client's slug can never be one of these)
RESERVED = {'videos', 'downloads', 'img', 'media', 'fonts', 'pdf', 'assets', 'app', 'join', 'login', 'copy', 'copies', 'clients', 'demo', 'parity', 'team-room', 'dashboard'}
SLUG_RX = re.compile(r'[a-z0-9]{3,24}')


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
    # readable, not squeezed: builders edit this code (David, 18 Dec 2026: "make our own modifications"); only MTG's notes go
    r = subprocess.run(['npx', '-y', 'terser@5', f.name, '-f', 'beautify=true,comments=false'], capture_output=True, text=True, check=True)
    os.unlink(f.name)
    return r.stdout.strip()


def strip_notes(s):
    """MTG's code notes out: CSS comments, and every long inline script through terser"""
    s = re.sub(r'<style>(.*?)</style>', lambda m: '<style>' + re.sub(r'/\*.*?\*/', '', m.group(1), flags=re.S) + '</style>', s, flags=re.S)
    return re.sub(r'<script>(.*?)</script>', lambda m: '<script>' + (terser(m.group(1)) if len(m.group(1)) > 1000 else m.group(1)) + '</script>',
                  s, flags=re.S)


_BASE = None


@contextlib.contextmanager
def copies_videos(mod):
    """the page as a copy has it, for the time of a with block: the copies' videos, and the neutral words (MTG's own pages speak as him: build.say, build.COPY_WORDS)"""
    keep, words = dict(mod.VIDEOS), {k: getattr(mod, k) for k in ('MINE', *mod.COPY_WORDS)}
    mod.MINE = False
    for k, v in mod.COPY_WORDS.items(): setattr(mod, k, v)
    for k in mod.OWN: mod.VIDEOS.pop(k)                                   # on MTG's page only: the copies never carry it (none today)
    missing = [k for k in mod.VIDEOS if k not in mod.COPY and k not in mod.CLEAN]
    if missing:
        sys.exit(f'STOPPED: the video(s) {missing} on MTG\'s Parity page have no copy cut. Put each in build.CLEAN (nothing of MTG in it) '
                 'or in build.OWN (MTG\'s page only), or make its copy cut and add it to build.COPY (tools/parity-copies/client_cut.py for a tutorial in his voice).')
    for k, c in mod.COPY.items():
        assert k in mod.VIDEOS, f'COPY has {k}, which is not on the page'
        for f in (c['file'], c['hd']): assert os.path.isfile(os.path.join(REPO, 'parity', 'media', f)), f'missing parity/media/{f}'
        if 'poster' in c: assert os.path.isfile(os.path.join(REPO, c['poster'].lstrip('/'))), f'missing {c["poster"]}'
        mod.VIDEOS[k] = {**mod.VIDEOS[k], **c}
    try:
        yield
    finally:
        mod.VIDEOS.clear(); mod.VIDEOS.update(keep)
        for k, v in words.items(): setattr(mod, k, v)


def base(mod=None):
    """MTG's page, built again with the copies' videos, his code notes out (once per run)"""
    global _BASE
    if _BASE is not None: return _BASE
    if mod is None:
        import build as mod
    with copies_videos(mod):
        s = mod.page(readable=True)                                       # the scripts as written: strip_notes() takes the notes out, builders can read the rest
    s = sub(s, mod.hero_words(mod.HERO), mod.hero_words(mod.HERO_COPY), 1)      # "I Put In My Own $1,000" is MTG's own story: a copy keeps the neutral headline
    s = rsub(s, r'<script type="application/ld\+json">.*?</script>\n?', '', flags=re.S)
    s = rsub(s, r'<a class="vall".*?</a>', '', 1)                       # the video dashboard is MTG's own too
    s = rsub(s, r'<nav class="vids".*?</nav>', '', 1)                        # the video pages are MTG's own: a copy is one page
    s = rsub(s, r'<script type="speculationrules">.*?</script>\n?', '', 1, flags=re.S)   # and so there is no next page to load ahead
    s = sub(s, 'class="menu-b" href="/parity/dashboard/"', 'class="menu-b" href="dashboard/"', 1)        # the top bar's icon opens their own dashboard (dashboard())
    s = sub(s, ' <a href="https://www.musathegiant.com/privacy-policy.html" target="_blank" rel="noopener">Privacy Policy</a>', '', 1)
    for a, b in [("MTG&#x27;s step-by-step video shows every tap.", "The step-by-step video shows every tap."),
                 ("MTG's step-by-step video shows every tap.", "The step-by-step video shows every tap.")]:
        s = s.replace(a, b)
    _BASE = strip_notes(s)
    return _BASE


def squeeze(s, mod):
    """a hosted copy is as fast as MTG's page (21 Dec 2026): its long scripts go through the same terser pass as his (build.minjs).
    A standalone copy stays readable: its builder may edit it."""
    return re.sub(r'<script>(.*?)</script>', lambda m: '<script>' + (mod.minjs(m.group(1)) if len(m.group(1)) > 1000 else m.group(1)) + '</script>', s, flags=re.S)


def load(cfg_path):
    cfg = json.load(open(cfg_path, encoding='utf-8'))
    c = {'slug': os.path.basename(cfg_path)[:-5], 'name': cfg['name'].strip(), 'ref': cfg['ref'].strip(),
         'wa': re.sub(r'\D', '', str(cfg['whatsapp'])), 'photo': cfg.get('photo'), 'team': cfg.get('team', ''),
         'ph': bool(cfg.get('placeholder')), 'site': (cfg.get('site') or '').strip()}
    if c['photo'] and not os.path.isabs(c['photo']): c['photo'] = os.path.join(os.path.dirname(cfg_path), c['photo'])
    if c['site'] and not c['site'].endswith('/'): c['site'] += '/'
    assert re.fullmatch(r'https://parity\.club/join\?ref=[A-Za-z0-9]+', c['ref']), 'ref must look like https://parity.club/join?ref=CODE'
    assert c['ref'] != MTG_REF and c['wa'] != MTG_WA, "that is MTG's own link or number"
    assert 8 <= len(c['wa']) <= 15, 'whatsapp: digits with the country code'
    assert 0 < len(c['name']) <= 12, 'name: 12 letters or less (it sits in the top bar)'
    if c['photo']: assert os.path.isfile(c['photo']), 'photo not found: ' + c['photo']
    return c


def personalise(s, c, mode):
    """their page: hosted (paths stay on mtgtribe.com) or standalone (every file from the copy's own folders)"""
    N = html.escape(c['name'], quote=True)
    WA = 'https://wa.me/' + c['wa'] + '?text=' + urllib.parse.quote("Hi, I'm on your Parity page and I have a question." if c['ph']
                                                                     else f"Hi {c['name']}, I'm on your Parity page and I have a question.")
    hosted = mode == 'hosted'
    url = f"https://mtgtribe.com/parity/{c['slug']}/" if hosted else c['site']
    # ---- head: their page, hidden from search
    s = sub(s, 'Join Parity Club With MTG ($1,000 To Start)</title>', f'Join Parity Club With {N} ($1,000 To Start)</title>', 1)
    s = rsub(s, r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex, nofollow">', 1)
    s = rsub(s, r'<meta name="keywords" content="[^"]*">\n', '', 1)
    s = sub(s, '<meta name="author" content="MTG">', f'<meta name="author" content="{N}">', 1)
    s = rsub(s, r'<link rel="canonical"[^>]*>\n', '', 1)
    s = rsub(s, r'<link rel="alternate" hreflang[^\n]*\n', '', 1)
    s = sub(s, 'href="/parity/manifest.webmanifest"', 'href="manifest.webmanifest"', 1)
    s = sub(s, '<meta property="og:site_name" content="MTG TRIBE">', '<meta property="og:site_name" content="Parity Arbitrage">', 1)
    s = rsub(s, r'<meta property="og:url" content="[^"]*">\n', f'<meta property="og:url" content="{url}">\n' if url else '', 1)
    s = rsub(s, r'https://mtgtribe\.com/parity/img/og-parity\.jpg\?v=\w+', (url + 'og.jpg') if hosted else (url or '') + 'img/og-parity.jpg', 3)
    s = rsub(s, r'<meta property="og:image:alt" content="[^"]*">',
             f'<meta property="og:image:alt" content="Everyone watches the game, Parity watches the gap: {N}&#x27;s Parity page">', 1)
    s = sub(s, '<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png?v=2">',
            '<link rel="icon" type="image/png" sizes="192x192" href="' + ('/parity/' if hosted else '') + 'img/app-192.png">', 1)
    if not hosted:
        s = sub(s, '<link rel="preconnect" href="https://media.mtgtribe.com">\n', '', 1)
        s = sub(s, "if(location.protocol==='http:'&&location.hostname==='mtgtribe.com')location.replace('https:'+location.href.slice(5));", '', 1)
        s = sub(s, '/parity/img/', 'img/')
        s = sub(s, 'https://media.mtgtribe.com/parity/media/', 'media/')
        s = sub(s, '/prenet/fonts/', 'fonts/')
        s = rsub(s, r'/assets/tribe/mtg-player\.js\?v=\w+', 'assets/player.js', 1)
        s = rsub(s, r'/assets/video-return\.js\?v=\w+', 'assets/video-return.js', 1)
        s = rsub(s, r'/assets/updown\.js\?v=\w+', 'assets/updown.js', 1)
    # ---- their name, photo or initial, and WhatsApp
    # every face on the page (the top bar and beside each WhatsApp link: build.face) is theirs: their photo, or their initial
    p96, p192 = ('photo-96.webp', 'photo-192.webp') if hosted else ('img/inviter-96.webp', 'img/inviter-192.webp')
    def theirs(m):
        n, lazy = m.group(1), ' loading="lazy"' if 'loading="lazy"' in m.group(0) else ''
        if c['photo']:
            return f'<img class="pf" src="{p96}" srcset="{p96} 96w, {p192} 192w" sizes="{n}px" width="{n}" height="{n}"{lazy} decoding="async" alt="">'
        return f'<span class="pf ini" aria-hidden="true">{html.escape(c["name"][0].upper())}</span>'
    s = rsub(s, r'<img class="pf" src="[^"]*mtg-face-96\.webp[^>]*? width="(\d+)" height="\d+"[^>]*>', theirs, 6)
    s = sub(s, '<span class="it">Invited By </span><b>MTG</b>', f'<span class="it">Invited By </span><b>{N}</b>', 1)
    s = rsub(s, r'https://wa\.me/' + MTG_WA + r'\?text=[^"\']*', WA.replace('\\', '\\\\'))
    for old, new, n in [
            ('WhatsApp MTG', f'WhatsApp {N}', 1),
            ('<b>MTG Helps You</b>', f'<b>{N} Helps You</b>', 1),
            ('Questions? Chat With MTG', f'Questions? Chat With {N}', 2),
            ("MTG's link is your invitation", f"{N}'s link is your invitation", None),
            ('MTG shows you how to build a strong team', 'this video shows you how to build a strong team', 1),        # the coaching section (29 Dec 2026)
            ('MTG is one message away', f'{N} is one message away', 1),
            ('with MTG as your inviter', f'with {N} as your inviter', None),
            ('ask MTG anything before you start', f'ask {N} anything before you start', None),
            ('Message MTG on WhatsApp and he will walk you through it, step by step.',
             f'Message {N} on WhatsApp, and you&#x27;ll be guided through it, step by step.', 1),
            ('and MTG is with you every step of the way.', f'and {N} is with you every step of the way.', 1),
            ("<footer class=\"foot\"><p>MTG's own page", f"<footer class=\"foot\"><p>{N}'s own page", 1),
            ('<p class="mtg">MTG 👑 | Your Digital Architect</p>', f'<p class="mtg">{N}</p>', 1),
            # the sales pass (21 Dec 2026): the close's offer and the new answers. The deposit on video is MTG's, so on a copy it is "a real
            # deposit", never "my" deposit (the step 3 button said "Watch My Real Deposit" on copies before this)
            ('With MTG As Your Inviter', f'With {N} As Your Inviter', 1),
            ("<b>MTG's Own $1,000 Deposit</b>", '<b>A Real $1,000 Deposit</b>', 1),
            ('Watch My Real Deposit', 'Watch A Real Deposit', 1),
            ('And MTG made his own $1,000 deposit and shows it on this page, from Binance to his credited balance.',
             'And this page shows a real $1,000 deposit, from Binance to the credited balance.', 1),
            ('MTG&#x27;s real deposit video walks you through it', 'the real deposit video walks you through it', 1),
            ('MTG is one WhatsApp message away', f'{N} is one WhatsApp message away', 2)]:
        s = sub(s, old, new, n)
    s = sub(s, MTG_REF, c['ref'])
    # their own Team Room beside their page; a folder for another host has none
    s = sub(s, 'href="/parity/team-room/"', 'href="team-room/"', 1) if hosted else rsub(s, r' <p class="ldt">.*?</p>\n', '', 1, flags=re.S)
    # (their initial is styled by the page's own .pf.ini rule since 21 Dec 2026)
    s = sub(s, '.mk{width:34px;height:34px}', '.mk{flex:none;width:34px;height:34px}', 1)  # a name longer than MTG's must not squeeze the logo
    return re.sub(r'\n{3,}', '\n\n', s)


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


def worst(url):
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False) as f: f.write(FIT)
    r = subprocess.run(['node', f.name, url], capture_output=True, text=True, check=True)
    os.unlink(f.name)
    return int(r.stdout.strip().splitlines()[-1])


def fit(s, path, url):
    """writes the page, measures the top bar, hides the name below the width where it no longer fits"""
    open(path, 'w', encoding='utf-8').write(s)
    w = worst(url)
    if w:
        s = sub(s, '</head>', f'<style>@media (max-width:{w}px){{.inv b{{display:none}}.inv{{padding:3px}}}}</style>\n</head>', 1)
        open(path, 'w', encoding='utf-8').write(s)
        assert worst(url) == 0, 'the top bar still does not fit'
    return w


def og(c, out_path, label):
    """the link preview: MTG's, redrawn with their name and photo or initial"""
    import covers
    o = covers.OG
    o = sub(o, 'mtgtribe.com/parity</div>', html.escape(label) + '</div>', 1)
    o = sub(o, 'MTG &#128081;', html.escape(c['name'], quote=True), 1)
    if c['ph']:
        o = rsub(o, r'<div style="position:absolute;right:56px;bottom:40px.*?\n</div>\n', '', 1, flags=re.S)
    elif c['photo']:
        covers.PHOTO = 'file://' + os.path.abspath(c['photo'])
    else:
        o = sub(o, '<div style="width:100%;height:100%;border-radius:50%;background:url(PHOTO) center/cover"></div>',
                '<div style="width:100%;height:100%;border-radius:50%;display:grid;place-items:center;background:#0b2230;color:#ffe08a;'
                f'font-weight:800;font-size:56px">{html.escape(c["name"][0].upper())}</div>', 1)
    im = covers.shoot(o, 1200, 630, 1)
    for q in (88, 84, 80, 76):
        im.save(out_path, 'JPEG', quality=q, optimize=True, progressive=True)
        if os.path.getsize(out_path) < 200 * 1024: break


def photo(c, out_path):
    """their photo, round on the page: out_path (name-96.webp) and its sharper twin (name-192.webp) for the bigger faces of 21 Dec 2026"""
    assert out_path.endswith('-96.webp')
    for n, p in ((96, out_path), (192, out_path[:-len('-96.webp')] + '-192.webp')):
        ImageOps.fit(Image.open(c['photo']).convert('RGB'), (n, n), Image.LANCZOS).save(p, 'WEBP', quality=86, method=6)


def manifest(out_path, prefix):
    json.dump({'name': 'Parity Arbitrage', 'short_name': 'Parity', 'description': 'Same event. Two prices. Parity finds the gap.',
               'start_url': './?app=1', 'scope': './', 'display': 'standalone', 'background_color': '#06141b', 'theme_color': '#071821',
               'icons': [{'src': prefix + 'img/app-192.png', 'sizes': '192x192', 'type': 'image/png'},
                         {'src': prefix + 'img/app-512.png', 'sizes': '512x512', 'type': 'image/png'},
                         {'src': prefix + 'img/app-maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]},
              open(out_path, 'w'), indent=1)


# addresses on a hosted copy that are files of the site, not links to MTG: the check leaves them out before it looks for MTG
ASSET = re.compile(r'(?:https://media\.mtgtribe\.com/(?:download/)?parity/media/|/parity/img/|/prenet/fonts/|/assets/tribe/mtg-player\.js|/assets/[\w.-]+\.js)'
                   r'[^"\'\s)]*')


def team_room(c, out, mod):
    """their Team Room (MTG, 29 Dec 2026), at <their page>team-room/: team.py draws it with their name, face, number and link; the videos are the copy cuts"""
    import team, watch
    if not hasattr(watch, 'H'): watch.write_all(mod)
    V = {k: {**v, **mod.COPY.get(k, {})} for k, v in mod.VIDEOS.items() if k not in mod.OWN}
    d = os.path.join(out, team.SLUG); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(team.client(mod, watch, c, V))
    import covers
    im = covers.shoot(covers.og_card(watch.ART['team'], html.escape(c['name']) + '&#x27;s Team Room'), 1200, 630, 1)        # its own link preview, with their name
    im.save(os.path.join(d, 'og.jpg'), 'JPEG', quality=86, optimize=True, progressive=True)
    return os.path.join(d, 'index.html')


_DASH = None


def dashboard(c, out, mod=None, hosted=True):
    """their dashboard (MTG, 29 Dec 2026), at <their page>dashboard/: board.py's, with the copies' videos, their link, number, name and face"""
    global _DASH
    if mod is None:
        import build as mod
    import board, watch
    if _DASH is None:
        if not hasattr(watch, 'H'): watch.write_all(mod)
        with copies_videos(mod):
            mod.page()                                                    # the parts (answers, links) with the copies' videos
            _DASH = strip_notes(board.page(mod, watch, home='../', own=False))
    s, N = _DASH, html.escape(c['name'], quote=True)
    url = (f"https://mtgtribe.com/parity/{c['slug']}/" if hosted else c['site'])
    s = rsub(s, r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex, nofollow">', 1)
    s = sub(s, '<meta name="author" content="MTG">', f'<meta name="author" content="{N}">', 1)
    s = sub(s, '<meta property="og:site_name" content="MTG TRIBE">', '<meta property="og:site_name" content="Parity Arbitrage">', 1)
    s = rsub(s, r'<meta property="og:url" content="[^"]*">\n', f'<meta property="og:url" content="{url}dashboard/">\n' if url else '', 1)
    s = rsub(s, r'https://mtgtribe\.com/parity/img/og-parity-dashboard\.jpg\?v=\w+', (url + 'dashboard/og.jpg') if hosted else url + 'img/og-parity.jpg', 2)
    s = sub(s, 'one topic at a time. mtgtribe.com/parity/dashboard">', 'one topic at a time">', 1)
    s = sub(s, 'href="/assets/favicon-32.png?v=2"', 'href="/parity/img/app-192.png"', 1)
    pre = '../' if hosted else '../img/inviter-'
    p96, p192 = ('../photo-96.webp', '../photo-192.webp') if hosted else (pre + '96.webp', pre + '192.webp')
    def theirs(m):
        k, lazy = m.group(1), ' loading="lazy"' if 'loading="lazy"' in m.group(0) else ''
        if c['photo']: return f'<img class="pf" src="{p96}" srcset="{p96} 96w, {p192} 192w" sizes="{k}px" width="{k}" height="{k}"{lazy} decoding="async" alt="">'
        return f'<span class="pf ini" aria-hidden="true">{html.escape(c["name"][0].upper())}</span>'
    s = rsub(s, r'<img class="pf" src="[^"]*mtg-face-96\.webp[^>]*? width="(\d+)" height="\d+"[^>]*>', theirs)
    WA = 'https://wa.me/' + c['wa'] + '?text=' + urllib.parse.quote("Hi, I'm on your Parity dashboard and I have a question." if c['ph'] else f"Hi {c['name']}, I'm on your Parity dashboard and I have a question.")
    s = rsub(s, r'https://wa\.me/' + MTG_WA + r'\?text=[^"\']*', WA)
    s = sub(s, "encodeURIComponent('Hi MTG, a question about Parity: '" if "encodeURIComponent('Hi MTG" in s else 'encodeURIComponent("Hi MTG, a question about Parity: "', 'encodeURIComponent("Hi, a question about Parity: "', 1)
    s = rsub(s, r' <a href="[^"]*privacy-policy\.html"[^>]*>Privacy Policy</a>', '')
    s = sub(s, MTG_REF, c['ref'])
    s = sub(s, "MTG's own dashboard as", f"{N}'s own dashboard as", 1)
    s = sub(s, '<p class="mtg">MTG 👑 | Your Digital Architect</p>', f'<p class="mtg">{N}</p>', 1)
    s = sub(s, '<small>Dashboard by MTG 👑</small>', f'<small>Dashboard by {N}</small>', 1)
    for a, b in [("<b>MTG's Own $1,000 Deposit</b>", '<b>A Real $1,000 Deposit</b>'), ('Watch My Real Deposit', 'Watch A Real Deposit'),
                 ('And MTG made his own $1,000 deposit and shows it on this page, from Binance to his credited balance.', 'And this page shows a real $1,000 deposit, from Binance to the credited balance.'),
                 ('MTG&#x27;s real deposit video walks you through it', 'the real deposit video walks you through it'),
                 (', in MTG&#x27;s voice.', '.'), ('MTG shows you how to build a strong team', 'this video shows you how to build a strong team'),
                 ('Message MTG on WhatsApp and he will walk you through it, step by step.', f'Message {N} on WhatsApp, and you&#x27;ll be guided through it, step by step.'),
                 ("MTG&#x27;s step-by-step video shows every tap.", 'The step-by-step video shows every tap.'), ("MTG's step-by-step video shows every tap.", 'The step-by-step video shows every tap.')]:
        s = s.replace(a, b)
    s = re.sub(r'\bMTG\b(?=(?:&#x27;|\')s link| Helps You| is one| is with you| anything| as your| As Your|</b></span><a class="login"|</span></a>|</a></p></details>| On WhatsApp|</b>A real| can answer)', N, s)
    if not hosted: s = rsub(s, r' ?<p class="ldt">.*?</p>\n?', '', flags=re.S)       # no Team Room in a folder for another host
    if not hosted: s = rsub(s, r'<li class="dr">.*?</li>', '', 2, flags=re.S); s = rsub(s, r'("?doors"?:\s*)\[\s*\[.*?\]\s*\]', r'\1[]', 1, flags=re.S)
    if not hosted:                                                        # a folder of its own: every file from the copy's folders, one level up
        s = s.replace('<link rel="preconnect" href="https://media.mtgtribe.com">\n', '').replace("if(location.protocol==='http:'&&location.hostname==='mtgtribe.com')location.replace('https:'+location.href.slice(5));", '')
        s = s.replace('/parity/img/', '../img/').replace('https://media.mtgtribe.com/parity/media/', '../media/').replace('/prenet/fonts/', '../fonts/')
        s = re.sub(r'/assets/tribe/mtg-player\.js\?v=\w+', '../assets/player.js', s); s = re.sub(r'/assets/(video-return|updown)\.js\?v=\w+', r'../assets/\1.js', s)
    else: s = squeeze(s, mod)
    d = os.path.join(out, board.SLUG); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s)
    if hosted:
        import covers
        srv = serve()
        try: covers.boardog(f'http://127.0.0.1:{srv.server_address[1]}/parity/{c["slug"]}/dashboard/', os.path.join(d, 'og.jpg'), html.escape(c['name']) + '&#x27;s Dashboard')
        finally: srv.shutdown()
    return os.path.join(d, 'index.html')


def check(path, hosted, slug=None):
    """nothing of MTG may be left; a hosted copy may load the site's files, but may not link to any page of MTG's"""
    bad = []
    t0 = open(path, encoding='utf-8').read()
    t = t0
    if hosted:
        t = ASSET.sub('', t).replace(f'https://mtgtribe.com/parity/{slug}/', '').replace('href="https://media.mtgtribe.com"', '')
        t = t.replace("location.hostname==='mtgtribe.com'", '')
        for m in re.finditer(r'<a\b[^>]*href="(?:/(?!/)|https?://(?:www\.)?mtgtribe\.com)', t0): bad.append(f'a link to MTG\'s site: {t0[m.start():m.end() + 60]!r}')
    for pat in LEFT:
        for m in re.finditer(pat, t): bad.append(f'{pat}: {t[max(0, m.start() - 50):m.end() + 30]!r}')
    for m in re.finditer(r'[\u2013\u2014]', t): bad.append('a dash')
    if not hosted and path.endswith('.html'):
        for m in re.finditer(r'(?:src|href|srcset|imagesrcset|"p")\s*[=:]\s*"/(?!/)', t): bad.append(f'root path {t[m.start():m.end() + 40]!r}')
    return bad


class _Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


def serve():
    """a local server for the repository (a hosted copy loads /parity/... files, so the top bar is measured with the real fonts)"""
    h = lambda *a, **k: _Quiet(*a, directory=REPO, **k)
    srv = socketserver.TCPServer(('127.0.0.1', 0), h); threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def build_client(cfg_path, srv=None, mod=None):
    c = load(cfg_path)
    assert SLUG_RX.fullmatch(c['slug']) and c['slug'] not in RESERVED, f'{c["slug"]}: letters and numbers only, 3 to 24, not {sorted(RESERVED)}'
    out = os.path.join(REPO, 'parity', c['slug']); os.makedirs(out, exist_ok=True)
    if mod is None:
        import build as mod
    s = squeeze(personalise(base(mod), c, 'hosted'), mod)
    own = srv is None
    srv = srv or serve()
    try:
        w = fit(s, os.path.join(out, 'index.html'), f'http://127.0.0.1:{srv.server_address[1]}/parity/{c["slug"]}/')
    finally:
        if own: srv.shutdown()
    if c['photo']: photo(c, os.path.join(out, 'photo-96.webp'))
    else:
        for f in ('photo-96.webp', 'photo-192.webp'):
            if os.path.exists(os.path.join(out, f)): os.remove(os.path.join(out, f))
    manifest(os.path.join(out, 'manifest.webmanifest'), '/parity/')
    og(c, os.path.join(out, 'og.jpg'), 'Join Parity Today')
    bad = check(os.path.join(out, 'index.html'), True, c['slug'])
    bad += check(dashboard(c, out, mod), True, c['slug'])
    import team
    if team.READY: bad += check(team_room(c, out, mod), True, c['slug'])
    if bad:
        print('\n'.join(bad[:40])); sys.exit(f'STOPPED: {len(bad)} traces of MTG left in parity/{c["slug"]}/')
    print(f'parity/{c["slug"]}/: {c["name"]}, {c["ref"]}, WhatsApp +{c["wa"]}; name shown from {w + 1 if w else 320} px; nothing of MTG left')


def build_clients(mod=None):
    """every hosted copy, from parity/_build/clients/*.json (files starting with _ are demos: built only with PARITY_COPY_DEMO=1)"""
    files = sorted(glob.glob(os.path.join(HERE, 'clients', '*.json')))
    files = [f for f in files if not os.path.basename(f).startswith('_') or os.environ.get('PARITY_COPY_DEMO') == '1']
    if not files: return
    srv = serve()
    try:
        for f in files:
            if os.path.basename(f).startswith('_'):        # a demo builds under its name without the underscore, for the private preview only
                tmp = os.path.join(tempfile.mkdtemp(), os.path.basename(f)[1:]); shutil.copy(f, tmp); f = tmp
            build_client(f, srv, mod)
    finally:
        srv.shutdown()


if __name__ == '__main__':
    # python3 parity/_build/copykit.py [slug ...]: (re)builds the hosted copies (all of them without a slug)
    if len(sys.argv) > 1:
        srv = serve()
        try:
            for slug in sys.argv[1:]: build_client(os.path.join(HERE, 'clients', slug + '.json'), srv)
        finally:
            srv.shutdown()
    else:
        build_clients()
