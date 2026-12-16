#!/usr/bin/env python3
"""Copies of MTG's PRENET guide for the people who join through him (MTG, 9 Dec 2026: "create a copy of
https://mtgtribe.com/prenet/what-is-prenet/ with his referral link, but that doesn't link back to my prenet capture page").

python3 prenet/_build/clone.py <slug>     writes prenet/<slug>/index.html and prenet/<slug>/og.jpg (mtgtribe.com/prenet/<slug>/)

Each person is one file, prenet/_build/clients/<slug>.json: {"slug", "name", "ref": "https://prenet.world/ref/<their username>",
"whatsapp": "" (digits with country code, only if they agree: the menu, the sponsor card, the FAQ and the footer open it with a ready message), "photo": false (true: prenet/<slug>/photo-96.webp, from them, never
taken from their WhatsApp), "group": "" (optional: their own WhatsApp group link, https://chat.whatsapp.com/...; MTG, 16 Dec 2026)}.
First copy: Niranjan (prenetind), 9 Dec 2026. Free for MTG's own PRENET team; ordered at mtgtribe.com/prenetcopy (16 Dec 2026).

The copy is MTG's built guide (prenet/what-is-prenet/index.html, so every change to MTG's guide reaches every copy on its next run), with
every MTG part swapped and each swap checked (the run stops if a swap no longer matches or anything of MTG's is left):
- every Join and Claim button opens their own PRENET link (no form, never MTG's capture page or Sheet); "Join PRENET Free" on the buttons;
- their name where MTG's was (Invited By, the byline, the steps, the FAQ, the footer); MTG's photo becomes their initial (or their photo);
- MTG's own numbers and rank become neutral ("one member"), MTG's quote becomes a card that offers their link;
- out: MTG TRIBE home, the dashboard, his WhatsApp group, his income streams, his privacy policy and his structured data;
- never search-optimised (like the MoveMint client copies): noindex, nofollow, no canonical, no structured data, no sitemap, not in llms.txt;
- one calm way back to MTG: "Get Your Own PRENET Page" (menu and footer) opens MTG's WhatsApp with a ready message, never the capture page.
"""
import html, json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
GUIDE = os.path.join(REPO, 'prenet', 'what-is-prenet', 'index.html')
MTG_WA = '27721714626'

def swap(s, old, new, n=1, regex=False):
    """Replace exactly n matches (n=None: one or more), or stop: MTG's page changed and this copy must be checked."""
    found = len(re.findall(old, s)) if regex else s.count(old)
    if (n is None and found == 0) or (n is not None and found != n):
        raise SystemExit(f'swap expected {n} match(es), found {found}: {old[:90]!r}')
    return re.sub(old, new, s) if regex else s.replace(old, new)

def disc(name, size, photo, slug):
    if photo:
        return f'<img src="/prenet/{slug}/photo-96.webp" width="{size}" height="{size}" alt="" style="border-radius:50%;object-fit:cover">'
    return (f'<span aria-hidden="true" style="display:inline-grid;place-items:center;flex:none;width:{size}px;height:{size}px;border-radius:50%;'
            f'background:linear-gradient(180deg,#ffe58a,#f5b60f);color:#1b1300;font:800 {round(size * .5)}px/1 Manrope,sans-serif">{html.escape(name[0].upper())}</span>')

def build(slug):
    C = json.load(open(os.path.join(HERE, 'clients', slug + '.json')))
    assert C['slug'] == slug and re.fullmatch(r'[a-z0-9]{2,24}', slug)
    assert re.fullmatch(r'https://prenet\.world/ref/[A-Za-z0-9_]+', C['ref']), 'ref must be https://prenet.world/ref/<username>'
    name, ref, wa, photo = html.escape(C['name']), C['ref'], C.get('whatsapp', ''), C.get('photo', False)
    user = ref.rsplit('/', 1)[1]
    url = f'https://mtgtribe.com/prenet/{slug}/'
    own = (f'https://wa.me/{MTG_WA}?text=' + 'Hi%20MTG%2C%20I%20saw%20' + re.sub(r'\W', '', C['name']) +
           '%27s%20PRENET%20page%20and%20I%20would%20like%20my%20own%20PRENET%20page%20like%20it.')
    R = f'href="{ref}" rel="sponsored noopener"'
    WA = (f'https://wa.me/{wa}?text=' + 'Hi%20' + re.sub(r'\W', '', C['name']) + '%2C%20I%20saw%20your%20PRENET%20page%20and%20I%20have%20a%20question.') if wa else ''
    s = open(GUIDE).read()

    # ---- head: never in search, their name, their preview
    s = swap(s, re.compile(r'<title>.*?</title>').pattern, f'<title>What Is PRENET? Join Free With {name}</title>', regex=True)
    s = swap(s, '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">', '<meta name="robots" content="noindex,nofollow">')
    s = swap(s, '<meta name="author" content="MTG">', f'<meta name="author" content="{name}">')
    s = swap(s, r'<link rel="canonical" href="[^"]+">\n?', '', regex=True)
    s = swap(s, r'(?:<link rel="alternate" hreflang="[^"]+" href="[^"]+">){3}\n', '', regex=True)   # the guide's language versions are MTG's
    s = swap(s, r'\n  <p class="mlink rv"><a href="/prenet/[^"]+/">.*?</a></p>', '', regex=True, n=3)   # links to MTG's focused PRENET pages (topics.py)
    s = swap(s, r'(?s)<section class="sec \w+" id="more".*?</section>\n', '', regex=True)
    s = swap(s, r'<script type="application/ld\+json">.*?</script>\n?', '', regex=True, n=None)
    s = swap(s, '<meta property="og:site_name" content="MTG TRIBE">', '<meta property="og:site_name" content="PRENET">')
    s = swap(s, 'and the steps to join with MTG.', f'and the steps to join with {name}.', n=2)
    s = swap(s, '<meta property="og:url" content="https://mtgtribe.com/prenet/what-is-prenet/">', f'<meta property="og:url" content="{url}">')
    s = swap(s, r'https://mtgtribe\.com/prenet/img/og-prenet-guide\.jpg\?v=\w+', f'{url}og.jpg', regex=True, n=3)
    s = swap(s, "MTG's guide at mtgtribe.com/prenet/what-is-prenet", f"{name}'s guide at mtgtribe.com/prenet/{slug}")

    # ---- every way to join opens their own PRENET link
    s = swap(s, 'href="/prenet/#claim"', R, n=None)
    s = swap(s, 'Claim My Free Place', 'Join PRENET Free', n=None)
    s = swap(s, 'https://prenet.world/ref/mtg', ref, n=None)
    s = swap(s, 'the look of prenet.world/ref/mtg', 'the look of prenet.world', n=None)   # a comment in the sky script
    s = swap(s, "Join PRENET free with MTG: opens PRENET's registration page", f"Join PRENET free with {name}: opens PRENET's registration page")

    # ---- the top bar, the menu and the bottom bar
    s = swap(s, '<a class="home" href="/prenet/" aria-label="MTG\'s PRENET page">', f'<a class="home" href="#intro" aria-label="{name}\'s PRENET guide">')
    s = swap(s, r'<span class="inv"><img src="/assets/tribe/mtg-face-200\.webp\?v=\w+" width="28" height="28" alt=""><span class="it">Invited By </span><b>MTG</b></span>',
             f'<span class="inv">{disc(name, 28, photo, slug)}<span class="it">Invited By </span><b>{name}</b></span>', regex=True)
    s = swap(s, r'<a class="da wa lvm" href="#live".*?</a>', (f'<a class="da wa" href="{WA}" target="_blank" rel="noopener" style="--i:14"><svg class="ic" aria-hidden="true" focusable="false"><use href="#i-chat"/></svg><span>WhatsApp {name}</span></a>' if wa else ''), regex=True)
    # MTG's live presentations point to his WhatsApp group: not on a partner's copy (MTG, 10 Dec 2026)
    s = swap(s, r'(?s)<section class="sec live" id="live".*?</section>\n\n', '', regex=True)
    # MTG's English | Deutsch switch and his German page are his: not on a partner's copy (MTG, 11 Dec 2026)
    s = swap(s, r'<p class="dlang".*?</p>', '', regex=True)
    s = swap(s, r'<a class="langsw".*?</a>', '', regex=True)
    s = swap(s, '<li>Me as your sponsor: live presentations every day, and help on WhatsApp whenever you need it.</li>',
             f'<li>{name} as your sponsor, ready to help you get started' + (' on WhatsApp' if wa else '') + '.</li>')
    s = swap(s, r'<a class="lvlink" href="#live">.*?</a>', '', regex=True)
    s = swap(s, r'(?s)<details class="rv"><summary><h3>Are There Live PRENET Presentations\?</h3>.*?</details>', '', regex=True)
    s = swap(s, r'<a class="da" href="/dashboard/".*?</a>', f'<a class="da" href="{own}" target="_blank" rel="noopener" style="--i:15"><svg class="ic" aria-hidden="true" focusable="false"><use href="#i-spark"/></svg><span>Get Your Own PRENET Page</span></a>', regex=True)
    s = swap(s, '<a href="/prenet/" data-k="home">', '<a href="#intro" data-k="home">')
    s = swap(s, '<a href="#intro" data-k="guide"', '<a href="#what" data-k="guide"')
    s = swap(s, r'<nav class="crumbs" aria-label="Breadcrumb">.*?</nav>', '<p class="crumbs"><span>PRENET</span><span aria-hidden="true">/</span><span aria-current="page">What Is PRENET?</span></p>', regex=True)

    # ---- the byline, MTG's own numbers, his quote and his rank: theirs or neutral
    s = swap(s, r'<img src="/assets/tribe/mtg-face-200\.webp\?v=\w+" width="40" height="40" alt="MTG"><span>By <b>MTG</b>, Your Digital Architect, an independent PRENET member since 22 November 2026\.',
             f'{disc(name, 40, photo, slug)}<span>Shared by <b>{name}</b>, an independent PRENET member.', regex=True)
    s = swap(s, 'In my own back office on 3 December 2026, my Binary team had 15 people, but only 13 came through my own invitations.',
             "In one member's back office on 3 December 2026, the Binary team had 15 people, but only 13 came through that member's own invitations.")
    s = swap(s, 'My Binary team of 15: 13 invited by me, 2 placed from above', 'A Binary team of 15: 13 invited personally, 2 placed from above')
    s = swap(s, 'Invited By Me: 13', 'Invited Personally: 13')
    s = swap(s, 'Joined PRENET After Me', 'Joined After One Member')
    s = swap(s, 'I registered on 22 November 2026. By 12 December 2026, 20 days later, <b>93,401 people had joined PRENET after me</b>, and every one of them sits after me in the Global Line.',
             'One member registered on 22 November 2026. By 12 December 2026, 20 days later, <b>93,401 people had joined PRENET after that member</b>, and every one of them sits after that member in the Global Line.')
    s = swap(s, r'<figure class="me card rv r">.*?</figure>',
             f'<div class="card rv r" style="display:flex;flex-direction:column;gap:12px;align-items:flex-start"><h3 class="ph"><svg class="ic" aria-hidden="true" focusable="false"><use href="#i-userplus"/></svg>Your Sponsor: {name}</h3>'
             f'<p>Join PRENET free with {name} as your sponsor. It takes about 2 minutes, and there is nothing to buy.</p>'
             f'<a class="cta" {R}>Join PRENET Free <svg class="ic go" aria-hidden="true" focusable="false"><use href="#i-arrow"/></svg></a>' + (f'<a class="alt" href="{WA}" target="_blank" rel="noopener"><svg class="ic" aria-hidden="true" focusable="false"><use href="#i-chat"/></svg>Questions? WhatsApp {name}</a>' if wa else '') + '</div>', regex=True)
    s = swap(s, ' My own rank that day: <b>Leader</b> (rank 4 of 13), reached in the Firstline Career with 35 people I registered myself.', '')
    s = swap(s, 'I will add them here as soon as it does', 'this page adds them as soon as it does')
    s = swap(s, 'I will add them here as soon as PRENET shares them', 'this page adds them as soon as PRENET shares them')
    s = swap(s, 'and I add them here.', 'and this page adds them.')
    s = swap(s, 'MTG adds them to this page as soon as it does', 'this page adds them as soon as it does')

    # ---- how to join: with them
    s = swap(s, 'Here are the steps, with me as your sponsor.', f'Here are the steps, with {name} as your sponsor.')
    s = swap(s, '<h3>Claim Your Free Place</h3><p>Tap Join PRENET Free on mtgtribe.com/prenet and type your first name, email and WhatsApp number, so I can send you your links and help you. It takes about 20 seconds.</p>',
             f'<h3>Tap Join PRENET Free</h3><p>Tap any Join PRENET Free button on this page. PRENET&#x27;s own registration page opens.</p>')
    s = swap(s, '<h3>Open PRENET&#x27;s Registration Page</h3><p>PRENET opens by itself, with me (mtg) as your sponsor.',
             f'<h3>Check Your Sponsor</h3><p>The registration page shows {name} ({user}) as your sponsor.')
    s = swap(s, 'You can join with MTG as your sponsor at mtgtribe.com/prenet.', f'You can join with {name} as your sponsor: tap any Join PRENET Free button on this page.')
    s = swap(s, 'mtgtribe.com/prenet is MTG&#x27;s own page as an independent member.', f'This page is {name}&#x27;s own guide as an independent member.')
    s = swap(s, 'This page is for people who would like MTG as their sponsor.', f'This page is for people who would like {name} as their sponsor.')
    s = swap(s, 'For help with registering through MTG, leave your WhatsApp number on mtgtribe.com/prenet and MTG contacts you there.',
             f'For help with registering, message {name} on WhatsApp: <a href="{WA}" target="_blank" rel="noopener">tap here</a>.' if wa else f'For help with registering, ask {name}, who shared this page with you.')
    s = swap(s, "Leave your details, and PRENET opens with me as your sponsor. I'll help you find your way around your back office.",
             f'Tap the button, and PRENET opens with {name} as your sponsor.')
    grp = C.get('group', '')
    if grp and not re.match(r'https://chat\.whatsapp\.com/[A-Za-z0-9]+$', grp): raise SystemExit('group must be a https://chat.whatsapp.com/... link')
    s = swap(s, r'<a class="alt" href="/group/">.*?</a>', (f'<a class="alt" href="{grp}" target="_blank" rel="noopener"><svg class="ic" aria-hidden="true" focusable="false"><use href="#i-chat"/></svg>Join {name}&#x27;s WhatsApp Group</a>' if grp else ''), regex=True)
    s = swap(s, '<li>MTG&#x27;s PRENET back office:', '<li>A member&#x27;s PRENET back office:')

    # ---- the footer
    s = swap(s, r'<p class="fl">.*?</p>', f'<p class="fl"><a href="#intro">Top</a><a href="https://prenet.world/login" target="_blank" rel="noopener">Log In To PRENET</a><a {R} target="_blank">prenet.world</a>' + (f'<a href="{WA}" target="_blank" rel="noopener">WhatsApp {name}</a>' if wa else '') + (f'<a href="{C["group"]}" target="_blank" rel="noopener">{name}&#x27;s WhatsApp Group</a>' if C.get('group') else '') + f'<a href="{own}" target="_blank" rel="noopener">Get Your Own PRENET Page</a></p>', regex=True)
    s = swap(s, "MTG's own guide as an independent PRENET member, not PRENET's official website", f"{name}'s guide as an independent PRENET member, not PRENET's official website")
    s = swap(s, r' <a href="https://www\.musathegiant\.com/privacy-policy\.html"[^>]*>Privacy Policy</a>', '', regex=True)
    s = swap(s, '<p class="brand">MTG 👑 | Your Digital Architect</p>', f'<p class="brand">{name} · Independent PRENET Member</p>')

    # ---- nothing of MTG's may be left in what a visitor sees or follows
    body = re.sub(r'<script.*?</script>', '', s[s.find('<body'):], flags=re.S)
    text = html.unescape(re.sub(r'<[^>]+>', ' ', body))
    for bad in ['/prenet/login/', '/prenet/was-ist-prenet/', '/prenet/global-line-matrix/', '/prenet/nex-generation-systems/', 'ref/mtg', 'href="/prenet/#claim"', 'mtg-face', 'href="/group/"', 'href="/dashboard/"', 'href="/"', 'href="/prenet/"', 'musathegiant']:
        assert bad not in s, 'left in the copy: ' + bad + ' :: ' + s[max(0, s.find(bad) - 120):s.find(bad) + 60]
    left = re.findall(r'.{0,40}\bMTG\b.{0,40}', text)
    assert not left, 'MTG still named: ' + ' | '.join(left[:5])
    assert ' me as your sponsor' not in text and 'I registered' not in text
    out = os.path.join(REPO, 'prenet', slug); os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w').write(s)
    og(slug, name)
    print('wrote', os.path.relpath(os.path.join(out, 'index.html'), REPO), len(s) // 1024, 'KB', '|', s.count(ref), 'links to', ref)

def og(slug, name):
    """The guide's social preview with their address in the pill (tools/prenet/covers.py draws it)."""
    sys.path.insert(0, os.path.join(REPO, 'tools', 'prenet')); import covers as CV
    tmp = tempfile.mkdtemp(prefix='prenet-copy-og-')
    h = CV.og_guide_html()
    assert h.count('mtgtribe.com/prenet/what-is-prenet') == 1
    open(os.path.join(tmp, 'og-guide.html'), 'w').write(h.replace('mtgtribe.com/prenet/what-is-prenet', f'mtgtribe.com/prenet/{slug}'))
    open(os.path.join(tmp, 'shoot.js'), 'w').write(CV.SHOOT)
    env = dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
    subprocess.run(['node', os.path.join(tmp, 'shoot.js'), tmp, 'og-guide:1200:630:1'], check=True, env=env)
    from PIL import Image
    im = Image.open(os.path.join(tmp, 'og-guide.png')).convert('RGB'); dst = os.path.join(REPO, 'prenet', slug, 'og.jpg')
    for q in (88, 84, 80, 76):
        im.save(dst, 'JPEG', quality=q, optimize=True, progressive=True)
        if os.path.getsize(dst) < 190_000: break

if __name__ == '__main__':
    for sl in sys.argv[1:]: build(sl)
