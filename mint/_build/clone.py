#!/usr/bin/env python3
"""Client copies of MTG's MoveMint guide (MTG, 29 Nov 2026): mtgtribe.com/mint/<slug>, ordered at mtgtribe.com/mintcopy ($30).

python3 mint/_build/clone.py <slug>                       writes mint/<slug>/index.html (+ its social preview)
MINT_PREVIEW=1 python3 mint/_build/clone.py <slug> <dir>  writes a private preview copy into <dir>/index.html (relative links)

Each client is one file, mint/_build/clients/<slug>.json (copy `_demo.json`, the template preview, never published):
  {"slug": "zizi", "name": "Zizi", "buy": "https://app.movemint.world/buy/zizi", "ios": "", "group": "", "socials": {"tiktok": "", ...}}
Optional, each shown only when given:
  "ios"      their MoveMint World iPhone app invite link (themovemintapp.com/i/<code>), in five calm places
  "join"     their app.movemint.world/join/<code> link, for Android and web users who join before buying (first used for Susan)
  "site"     {"url", "label"}: a button back to their own website, in the menu and the footer
  "brand"    their business name, in the footer line
  "photo"    true: their photo at mint/<slug>/<slug>-photo-96.webp and -192.webp ("Your MoveMint guide" near the top, the footer)
  "intro"    [paragraphs]: a short note from them, after the hero ("A Note From <name>")
  "tagline"  their own line in the footer (Susan: "Movement. Play. Possibility.")
  "zoom"     [{"url", "title", "code"}]: Zoom recordings, a card each at the end of the Videos section with the passcode and a Copy
             Passcode button. Only on the page of the client whose file has it: Movewithbin's recording stays on his page only
             (MTG, 1 Dec 2026), never on MTG's page (build.py never reads it) or another client's
  "streams"  [{"name", "url", "line"}]: their other income streams, a section of link tiles before the FAQ ("More From <name>"),
             with a menu item; "line" is optional (one short, neutral line, never an income claim). A calm note says they are
             separate from MoveMint and this guide (first used for Twitch, 6 Dec 2026). Only on the page of the client whose file has it
  "replay"   false: no live call replay, the founder call stays in the laptop (Movewithbin: he has his own Zoom card). Default: the replay
             in the laptop with its key moments, and the founder call as a button that plays in the pop-up (MTG, 1 Dec 2026)
  "cbp"      their own ClickBaitPays referral link: the ClickBaitPays card and Get Traffic open it (first used for Wealthy4ever);
             without it they open MTG's guide at mtgtribe.com/cbp
Never on the page: their WhatsApp number (unless they ask), any personal data.

The page is MTG's own page (build.page()), so every change to MTG's page reaches every copy on its next build. Every MTG part is
swapped, each swap checked, so a change to MTG's page can never leak his links into a client copy:
- their buy link on every Get MINT, Join and Copy button; their name in the header next to the MoveMint logo ("Zizi / MINT guide");
- the neutral videos (no MTG link, username or name; soft music) and neutral covers (no MTG line);
- no MTG socials, group or slogans; their own group and socials when they gave them;
- kept from MTG's page on purpose (MTG, 1 Dec 2026, "I'm helping them with the traffic source"): the compact ClickBaitPays card
  after the 4 steps and the Get Traffic menu item, both opening mtgtribe.com/cbp; the build stops if either is missing;
- the phone menu: a glass panel, the sections as icon tiles, then Take Action (iPhone App, Join On Android Or Web, their website,
  Get Traffic, Get Your Own Site) and the gold Get MINT +20% Bonus button;
- MTG's order form link in three calm places (menu, step 4 "share your buy link", footer), tagged ?from=<slug>;
- never search-optimised (MTG: "I do not want to compete with my clients"): noindex, nofollow, no canonical, no structured
  data, no keywords, not in any sitemap or llms.txt. The social preview stays (it only shapes how a shared link looks).

A new client, start to finish (live without waiting, MTG 1 Dec 2026): <slug>.json, check every link is live, `clone.py <slug>`,
look at it at 360 px (menu open too), merge main, pull request, merge, check the live address, then give MTG the live link and
the client letter (✔️ checklist; the Solana address follows in his next message).
After any change to MTG's page or this file, rebuild every client: for c in mint/_build/clients/[a-z]*.json; do ...; done.
"""
import json, os, re, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('MINT_PREVIEW', '0')
import build as B

PREVIEW = os.environ.get('MINT_PREVIEW') == '1'
CLIENTS = os.path.join(B.HERE, 'clients')
ORDER = '/mintcopy/'

def load(slug):
    C = json.load(open(os.path.join(CLIENTS, slug + '.json')))
    assert re.fullmatch(r'[a-z0-9]{2,24}', C['slug']), 'slug: letters and numbers only'
    assert re.match(r'^https://app\.movemint\.world/\S+$', C['buy']), 'buy link must be an app.movemint.world link'
    C.setdefault('group', ''); C.setdefault('socials', {}); C.setdefault('ios', ''); C.setdefault('sample', False)
    C.setdefault('join', ''); C.setdefault('site', {}); C.setdefault('brand', ''); C.setdefault('photo', False)
    C.setdefault('intro', []); C.setdefault('tagline', ''); C.setdefault('cbp', ''); C.setdefault('zoom', []); C.setdefault('streams', [])
    for x in C['streams']: assert x.get('name') and re.match(r'^https://\S+$', x.get('url', '')), 'streams: [{"name": ..., "url": "https://..."}]'
    assert not C['cbp'] or re.match(r'^https://\S+$', C['cbp']), 'cbp: their ClickBaitPays referral link (https://...)'
    assert not C['join'] or re.match(r'^https://app\.movemint\.world/join/\S+$', C['join']), 'join: their app.movemint.world/join/<code> link'
    assert not C['site'] or re.match(r'^https://\S+$', C['site'].get('url', '')), 'site: {"url": "https://...", "label": "..."}'
    assert not C['ios'] or re.match(r'^https://\S+$', C['ios']), 'ios: their MoveMint World iPhone app invite link (https://...)'
    return C

def swap(s, old, new, n=1):
    """Replace old with new, and stop if old is not there exactly n times (n=0: at least once)."""
    c = s.count(old)
    if (n and c != n) or (not n and not c):
        sys.exit(f'clone: expected {n or "1+"} of {old[:90]!r}, found {c}. MTG\'s page changed: update clone.py.')
    return s.replace(old, new)

def page(C):
    N, slug = C['name'], C['slug']
    NS = N + "'s"
    url = B.SITE + '/mint/' + slug + '/'
    order = ORDER + '?from=' + slug
    # neutral videos, covers and posters; their buy link everywhere MTG's REF is used
    B.REF = C['buy']
    B.REPLAY_ON = C.get('replay', True)   # the live call replay, on every copy except a file with "replay": false (Movewithbin)
    for k, (d, iso) in (('part1', ('5:11', 'PT5M11S')), ('part2', ('5:43', 'PT5M43S'))):    # the neutral videos and their lengths
        B.VIDEOS[k]['file'] = B.VIDEOS[k]['file'].replace('.mp4', '-neutral.mp4'); B.VIDEOS[k]['d'] = d; B.VIDEOS[k]['iso'] = iso
    for k, v in B.VIDEOS.items():
        v['cover'] = v['cover'] + '-n'
        if 'poster' in v: v['poster'] = v['poster'].replace('-poster.jpg', '-n-poster.jpg')
    # answers that speak about MTG
    FAQ = []
    for q, ps in B.FAQ:
        ps = [p.replace("For many people in the tribe, it is their first time holding stocks at all.", "For many people, it is their first time holding stocks at all.")
               .replace("The steps above, and MTG's Part 1 and Part 2 videos, show every tap.", "The steps above, and the Part 1 and Part 2 videos, show every tap.")
               .replace("MTG tested MoveMint first with just $10 to see every step for himself.", "Every step in this guide was tested first with just $10.")
               .replace("No. This is MTG's independent guide. The official website is movemint.world. MTG is a MoveMint member: when you buy with his invite link, he receives part of the app fee.",
                        f"No. This is {NS} independent guide. The official website is movemint.world. {N} is a MoveMint member: when you buy with {NS} invite link, {N} receives part of the app fee.")
              for p in ps]
        FAQ.append((q, ps))
    B.FAQ = FAQ
    s = B.page()

    s = swap(s, '/mint/img/movemint-founder-presentation-cover-', '/mint/img/movemint-founder-presentation-n-cover-', 0)   # its cover is fixed in build.py
    js = open(os.path.join(B.HERE, 'mint.js')).read()
    s = swap(s, '<script>' + js + '</script>', '<script>' + re.sub(r'/\*.*?\*/', '', js, flags=re.S) + '</script>')
    # ---- head: no search optimisation, their own preview
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n', '', s, flags=re.S)
    s = re.sub(r'<meta name="keywords"[^>]*>\n', '', s)
    s = re.sub(r'<link rel="canonical"[^>]*>\n', '', s)
    s = swap(s, '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">', '<meta name="robots" content="noindex,nofollow">')
    title = f"{NS} MoveMint (MINT) Guide: Videos And 4 Simple Steps"
    desc = f"Start with MoveMint (MINT) on Solana: the videos, the real contract address and 4 simple steps. Join with {NS} invite link and get +20% bonus MINT on your buy."
    s = swap(s, f'<title>{B.esc(B.TITLE)}</title>', f'<title>{B.esc(title)}</title>')
    s = swap(s, f'<meta name="description" content="{B.esc(B.DESC)}">', f'<meta name="description" content="{B.esc(desc)}">')
    s = swap(s, '<meta name="author" content="MTG">', f'<meta name="author" content="{B.esc(N)}">')
    s = swap(s, '<meta property="og:site_name" content="MTG TRIBE">', f'<meta property="og:site_name" content="{B.esc(NS)} MoveMint Guide">')
    og_t, og_d = 'MoveMint (MINT): hold it, get stocks in your wallet', f"The videos, the real contract address and 4 simple steps. Join with {NS} invite and get +20% bonus MINT."
    s = swap(s, f'<meta property="og:title" content="{B.esc(B.OG_T)}">', f'<meta property="og:title" content="{B.esc(og_t)}">')
    s = swap(s, f'<meta name="twitter:title" content="{B.esc(B.OG_T)}">', f'<meta name="twitter:title" content="{B.esc(og_t)}">')
    s = swap(s, f'<meta property="og:description" content="{B.esc(B.OG_D)}">', f'<meta property="og:description" content="{B.esc(og_d)}">')
    s = swap(s, f'<meta name="twitter:description" content="{B.esc(B.OG_D)}">', f'<meta name="twitter:description" content="{B.esc(og_d)}">')
    s = swap(s, f'<meta property="og:url" content="{B.URL}">', f'<meta property="og:url" content="{url}">')
    og = f'/mint/{slug}/og-{slug}.jpg'
    s = re.sub(r'(content=")' + re.escape(B.SITE) + r'/mint/img/og-movemint\.jpg\?v=\w+(")', lambda m: m.group(1) + B.SITE + og + '?v=' + B.ver(og) + m.group(2), s)
    s = swap(s, '<meta property="og:image:alt" content="Hold MINT, get stocks in your wallet: MTG\'s MoveMint guide at mtgtribe.com/mint">',
             f'<meta property="og:image:alt" content="Hold MINT, get stocks in your wallet: {B.esc(NS)} MoveMint guide at mtgtribe.com/mint/{slug}">')
    s = swap(s, '<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png?v=2">', f'<link rel="icon" type="image/png" sizes="32x32" href="{B.a("/mint/img/movemint-icon-32.png")}">')
    s = swap(s, '<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=2">', f'<link rel="apple-touch-icon" href="{B.a("/mint/img/movemint-icon-180.png")}">')
    s = s.replace('</head>', '<style>' + CSS + '</style>\n</head>', 1)

    # ---- header: the MoveMint logo and their name
    s = re.sub(r'<img class="logo" src="/mint/img/mtg-tribe-logo-96\.webp\?v=\w+" srcset="[^"]+" width="44" height="44" alt="MTG TRIBE logo">',
               f'<img class="logo" src="{B.a("/mint/img/movemint-logo-96.webp")}" srcset="{B.a("/mint/img/movemint-logo-96.webp")} 1x, {B.a("/mint/img/movemint-logo-192.webp")} 2x" width="44" height="44" alt="MoveMint logo">', s, count=1)
    s = swap(s, 'aria-label="MoveMint guide by MTG: back to the top"', f'aria-label="MoveMint guide by {B.esc(N)}: back to the top"')
    # a long name (KryptoKingJack, 14 letters) shrinks with the screen so the whole name fits next to Get MINT at 360 px
    LONG = ' style="font-size:clamp(.92rem,4.1vw,1.25rem)"' if len(N) > 12 else ''
    s = swap(s, '<span class="bt"><b>MTG</b><small>MINT guide</small></span>', f'<span class="bt"><b{LONG}>{B.esc(N)}</b><small>MINT guide</small></span>')

    # ---- MTG's invite becomes theirs
    s = swap(s, "Get MINT With MTG's Invite", f"Get MINT With {B.esc(NS)} Invite", 0)
    s = swap(s, f'<a href="/mintcopy/">{B.ic("link")}Get Your Own Site</a>', f'<a href="{order}">{B.ic("link")}Get Your Own Site</a>')
    s = swap(s, 'MTG tested every step first with just $10.', 'Every step was tested first with just $10.', 2)
    if B.REPLAY_ON:
        s = swap(s, "MoveMint's own 85 second explainer, MTG's two step-by-step tutorials, the newest live call replay and the full founder call. The 49 second trailer is at the top of the page. Every MoveMint video MTG makes lives right here.",
                 "MoveMint's own 85 second explainer, two step-by-step tutorials that show every tap, the newest live call replay and the full founder call. The 49 second trailer is at the top of the page.")
    else:
        s = swap(s, "MoveMint's own 85 second explainer, MTG's two step-by-step tutorials, and the full founder call. The 49 second trailer is at the top of the page. Every MoveMint video MTG makes lives right here.",
                 "MoveMint's own 85 second explainer, two step-by-step tutorials that show every tap, and the full founder call. The 49 second trailer is at the top of the page.")
    s = swap(s, "Join with MTG's invite and get +20% bonus MINT on your buy.", f"Join with {B.esc(NS)} invite and get +20% bonus MINT on your buy.")
    s = swap(s, "Open MTG's invite link and sign up.", f"Open {B.esc(NS)} invite link and sign up.")
    s = swap(s, "Open MTG's Invite ", f"Open {B.esc(NS)} Invite ")
    s = swap(s, 'Watch Part 1 (5:12)', 'Watch Part 1 (5:11)')
    s = swap(s, 'Watch Part 2 (5:39)', 'Watch Part 2 (5:43)')
    s = swap(s, 'Buy SOL on an exchange such as Binance. MTG converts USDT to SOL there.', 'Buy SOL on an exchange such as Binance. Part 2 shows how to change USDT into SOL there.')
    s = swap(s, 'Nobody from MoveMint or MTG will ever ask for your 12 words.', f'Nobody from MoveMint or {B.esc(N)} will ever ask for your 12 words.')
    s = swap(s, "Join with MTG's invite, make your wallet, send SOL and swap.", f"Join with {B.esc(NS)} invite, make your wallet, send SOL and swap.")
    s = swap(s, 'data-copied="MTG\'s Invite Link Copied"', f'data-copied="{B.esc(NS)} Invite Link Copied"')
    s = swap(s, '<b>Fair play:</b> MTG receives part of the app fee when you buy with his link.', f'<b>Fair play:</b> {B.esc(N)} receives part of the app fee when you buy with this link.')
    grp = f'{"https://mtgtribe.com" if PREVIEW else ""}/group/'
    q_old = f'<a class="btn btn-ghost" href="{grp}">{B.ic("chat")}Questions? Ask The Tribe</a>'
    q_new = (f'<a class="btn btn-ghost" href="{B.esc(C["group"])}" target="_blank" rel="noopener">{B.ic("chat")}Questions? Join My Group</a>' if C['group'] else '')
    s = swap(s, q_old, q_new)
    # step 4 (share your own buy link): MTG's order form, where it fits
    chk = '<a class="lk" href="#official">official bot or on MoveMint Live</a>.</span></p></li>'
    s = swap(s, chk, chk.replace('</li>', f'\n   <p class="ownweb">{B.ic("link")}<span>Want a page like this for your own buy link? <a class="lk" href="{order}">Get your own MoveMint website</a> ($30 once-off).</span></p></li>'))

    # ---- the ClickBaitPays card and the Get Traffic menu item stay on client pages too (MTG, 1 Dec 2026: "push it out to all my
    #      client websites ... I'm helping them with the traffic source"); both open mtgtribe.com/cbp
    if s.count('<!--cbp-->') != 1 or s.count('class="dtraffic"') != 1: sys.exit('clone: the ClickBaitPays card or Get Traffic item is missing on MTG\'s page')
    if C['cbp']:                                                 # their own ClickBaitPays link, when they have one
        X = f'href="{B.esc(C["cbp"])}" target="_blank" rel="sponsored noopener"'
        s = swap(s, '<a class="cbpcard rv" href="/cbp/" aria-label="Get your buy link seen with ClickBaitPays">', f'<a class="cbpcard rv" {X} aria-label="Get your buy link seen with ClickBaitPays, with {B.esc(NS)} invite">')
        s = swap(s, '<a class="dtraffic" href="/cbp/">', f'<a class="dtraffic" {X}>')
    # ---- their MoveMint World iPhone app invite link, when they gave one (themovemintapp.com/i/<code>)
    if C['ios']:
        I = f'href="{B.esc(C["ios"])}" target="_blank" rel="sponsored noopener"'
        ph = B.ic('phone')
        s = swap(s, f'<a href="{order}">{B.ic("link")}Get Your Own Site</a>', f'<a {I}>{ph}iPhone App</a><a href="{order}">{B.ic("link")}Get Your Own Site</a>')
        s = swap(s, '\n  <p class="micro">', f'\n  <p class="iosl">{ph}<span>On iPhone? <a class="lk" {I}>Get the MoveMint World app with {B.esc(NS)} invite</a></span></p>\n  <p class="micro">')
        s = swap(s, 'Watch Part 1 (5:11)</button></div>', f'Watch Part 1 (5:11)</button><a class="btn btn-ghost" {I}>{ph}iPhone App</a></div>')
        s = swap(s, 'The MoveMint World app is on the App Store for iPhone and iPad.', f'The MoveMint World app is on the App Store for iPhone and iPad: <a class="lk" {I}>get it with {B.esc(NS)} invite</a>.')
        s = swap(s, '<span class="lbl">Copy Invite Link</span></button>', f'<span class="lbl">Copy Invite Link</span></button><a class="btn btn-ghost" {I}>{ph}<span class="lbl">Get The iPhone App</span></a>')
    # ---- their join link (Android and web users, or anyone who wants to join before buying): app.movemint.world/join/<code>
    if C['join']:
        J = f'href="{B.esc(C["join"])}" target="_blank" rel="sponsored noopener"'
        us = B.ic('users')
        s = swap(s, f'<a href="{order}">{B.ic("link")}Get Your Own Site</a>', f'<a {J}>{us}Join On Android Or Web</a><a href="{order}">{B.ic("link")}Get Your Own Site</a>')
        s = swap(s, '\n  <p class="micro">', f'\n  <p class="iosl">{us}<span>On Android or the web, or want to join first and buy later? <a class="lk" {J}>Join MoveMint with {B.esc(NS)} invite</a></span></p>\n  <p class="micro">')
        s = swap(s, 'On Android, use the web app at app.movemint.world in your phone&#x27;s browser:', f'On Android, use the web app at app.movemint.world in your phone&#x27;s browser (<a class="lk" {J}>join with {B.esc(NS)} invite</a>):')
        s = swap(s, '<span class="lbl">Copy Invite Link</span></button>', f'<span class="lbl">Copy Invite Link</span></button><a class="btn btn-ghost" {J}>{us}<span class="lbl">Join MoveMint (Android And Web)</span></a>')
    # ---- their photo: a calm "Your MoveMint guide" line under the hero buttons
    if C['photo']:
        ph = B.a(f'/mint/{slug}/{slug}-photo-96.webp'); ph2 = B.a(f'/mint/{slug}/{slug}-photo-192.webp')
        s = swap(s, '\n  <p class="micro">', f'\n  <p class="guide"><img src="{ph}" srcset="{ph} 1x, {ph2} 2x" width="44" height="44" alt="{B.esc(N)}" decoding="async"><span>Your MoveMint guide: <b>{B.esc(N)}</b></span></p>\n  <p class="micro">')
    # ---- their Zoom recordings, at the end of the Videos section
    if C['zoom']:
        ic, esc = B.ic, B.esc
        cards = ''.join(f'''<div class="zrec rv"><span class="zi">{ic('play')}</span><div class="zt"><small>Zoom Recording</small><b>{esc(z['title'])}</b>'''
                        + (f'''<span class="zc">Passcode <code>{esc(z['code'])}</code><button class="btn btn-ghost cta-sm" type="button" data-copy="{esc(z['code'])}" data-copied="Passcode Copied">{ic('copy')}<span class="lbl">Copy Passcode</span></button></span>''' if z.get('code') else '')
                        + f'''</div><a class="btn btn-gold" href="{esc(z['url'])}" target="_blank" rel="noopener">{ic('play')}Watch The Recording</a></div>''' for z in C['zoom'])
        s = swap(s, '</div></section>\n\n<section class="sec" id="start">', f'{cards}</div></section>\n\n<section class="sec" id="start">')
    # ---- their other income streams: link tiles before the FAQ, and a menu item
    if C['streams']:
        ic, esc = B.ic, B.esc
        def host(u): return re.sub(r'^https://(www\.)?', '', u).split('/')[0]
        tiles = ''.join(f'''<a class="off-tile" href="{esc(x['url'])}" target="_blank" rel="sponsored noopener"><span class="oi">{ic('trend')}</span><span class="ot"><b>{esc(x['name'])}</b>'''
                        + (f'<small>{esc(x["line"])}</small>' if x.get('line') else '')
                        + f'''<em>{esc(host(x['url']))}</em></span><span class="og">Join With {esc(N)} {ic('arrow')}</span></a>''' for x in C['streams'])
        sec = (f'''<section class="sec" id="more"><div class="wrap">\n <p class="kick rv">{ic('coins')}More From {esc(N)}</p>\n <h2 class="rv">My Other <span class="k">Income Streams</span></h2>\n'''
               f''' <div class="official more rv"><div class="off-grid">{tiles}</div>\n'''
               f'''  <p class="off-note"><span class="tick" aria-hidden="true">{ic('check')}</span><span>These are {esc(NS)} other programs, separate from MoveMint and from this guide. Read each one's terms and do your own research before you join.</span></p>\n </div>\n</div></section>\n\n''')
        s = swap(s, '<section class="sec" id="faq">', sec + '<section class="sec" id="faq">')
        s = swap(s, '<a href="#start">4 Steps</a><a href="#faq">FAQ</a>', '<a href="#start">4 Steps</a><a href="#more">More Streams</a><a href="#faq">FAQ</a>')
        s = swap(s, f'{ic("steps")}4 Easy Steps</a>', f'{ic("steps")}4 Easy Steps</a><a href="#more">{ic("coins")}My Other Streams</a>')
    # ---- a short note from them, right after the hero
    if C['intro']:
        ps = ''.join(f'<p>{B.esc(x)}</p>' for x in C['intro'])
        by = B.esc(N) + (f', {B.esc(C["brand"])}' if C['brand'] else '')
        s = swap(s, '<section class="sec" id="what">', f'<section class="sec note-sec"><div class="wrap"><div class="note rv"><p class="kick">{B.ic("spark")}A Note From {B.esc(N)}</p>{ps}<p class="by">{by}</p></div></div></section>\n\n<section class="sec" id="what">')
    # ---- a button back to their own website (menu and footer)
    if C['site']:
        W = f'href="{B.esc(C["site"]["url"])}" target="_blank" rel="noopener me"'; lab = B.esc(C['site'].get('label') or 'My Website')
        s = swap(s, f'<a href="{order}">{B.ic("link")}Get Your Own Site</a>', f'<a {W}>{B.ic("home")}{lab}</a><a href="{order}">{B.ic("link")}Get Your Own Site</a>')
    # ---- the live sample of the template (mint/yourname): it says so, and its buttons use MTG's own invite link
    if C['sample']:
        s = swap(s, '<main id="main">', f'<main id="main">\n<div class="sample-bar"><div class="wrap">{B.ic("spark")}<span><b>Sample Page.</b> Every copy looks like this, with your name and your buy link on every button. On this sample, the buttons use MTG\'s invite link.</span><a class="btn btn-gold cta-sm" href="{order}"><span class="lbl">Get Yours</span>{B.ic("arrow", "go")}</a></div></div>')
        s = swap(s, f'<b>Fair play:</b> {B.esc(N)} receives part of the app fee when you buy with this link.', '<b>Fair play:</b> on this sample page the buttons use MTG\'s invite link, so MTG receives part of the app fee when you buy with it.')
    # ---- footer: theirs, no MTG socials, slogans or streams; the order form, calm
    s = re.sub(r'<footer class="foot">.*?</footer>', lambda m: footer(C, order), s, count=1, flags=re.S)
    return s

SOC = [('tiktok', 'TikTok'), ('facebook', 'Facebook'), ('youtube', 'YouTube'), ('telegram', 'Telegram'), ('instagram', 'Instagram')]
def footer(C, order):
    N = C['name']; ic, esc = B.ic, B.esc
    socs = [(f'<li><a href="{esc(C["group"])}" target="_blank" rel="noopener">{ic("users")}WhatsApp Group</a></li>') if C['group'] else '']
    socs += [f'<li><a href="{esc(C["socials"][k])}" target="_blank" rel="noopener me">{ic(k if k != "instagram" else "users")}{t}</a></li>' for k, t in SOC if C['socials'].get(k)]
    socs = ''.join(socs)
    site = (f'<a class="btn btn-gold cta-sm mysite" href="{esc(C["site"]["url"])}" target="_blank" rel="noopener me">{ic("home")}<span class="lbl">{esc(C["site"].get("label") or "My Website")}</span>{ic("arrow", "go")}</a>' if C['site'] else '')
    who = esc(N) + (f' · {esc(C["brand"])}' if C['brand'] else '')
    tag = f'<p class="tagl">{esc(C["tagline"])}</p>' if C['tagline'] else ''
    return f'''<footer class="foot"><div class="wrap">
 {f'<img class="flogo fphoto" src="{B.a(f"/mint/{C['slug']}/{C['slug']}-photo-192.webp")}" width="96" height="96" alt="{esc(N)}" loading="lazy" decoding="async">' if C['photo'] else f'<img class="flogo" src="{B.a("/mint/img/movemint-logo-192.webp")}" width="96" height="96" alt="MoveMint logo" loading="lazy" decoding="async">'}
 {f'<ul class="socs" aria-label="Follow {esc(N)}">{socs}</ul>' if socs else ''}
 {site}
 <p class="slog">{who} · MoveMint Guide</p>
 {tag}
 <a class="ownsite" href="{order}"><span>{ic('spark')}Want a website like this, with your own buy link on every button?</span><span class="btn btn-ghost cta-sm">{ic('link')}<span class="lbl">Get Your Own MoveMint Website</span></span></a>
 <div class="fl"><span>Official MoveMint website, for reference: <a href="https://movemint.world" target="_blank" rel="noopener">movemint.world</a></span></div>
 <p class="fine">© 2026 {who}. An independent guide by a MoveMint member, not official MoveMint material. Education only, not financial advice. Always do your own research.</p>
</div></footer>'''

CSS = ('.ownweb{display:flex;gap:10px;align-items:flex-start;margin:14px 0 0;padding:12px 14px;border-radius:14px;background:rgba(203,251,97,.06);box-shadow:inset 0 0 0 1px rgba(203,251,97,.3);color:var(--soft);font-size:.95rem;line-height:1.5}'
       '.ownweb .ic{flex:none;width:18px;height:18px;margin-top:3px;color:var(--lime)}'
       '.top .logo{border-radius:50%}'
       '.sample-bar{background:linear-gradient(90deg,rgba(255,213,107,.16),rgba(203,251,97,.12));box-shadow:inset 0 -1px 0 rgba(255,213,107,.4)}'
       '.sample-bar .wrap{display:flex;flex-wrap:wrap;align-items:center;gap:10px 14px;padding-block:12px;color:var(--soft);font-size:.92rem;line-height:1.45}'
       '.sample-bar .wrap>.ic{flex:none;width:18px;height:18px;color:var(--gold)}.sample-bar span{flex:1 1 220px;min-width:0}.sample-bar b{color:var(--text)}'
       '.iosl{display:flex;align-items:flex-start;gap:8px;margin:14px 0 0;color:var(--soft);font-weight:700;font-size:.95rem;line-height:1.45}'
       '.iosl .ic{flex:none;width:18px;height:18px;margin-top:2px;color:var(--lime)}.iosl span{min-width:0}'
       '.foot .mysite{margin:6px auto 14px;display:inline-flex}'
       '.guide{display:flex;align-items:center;gap:10px;margin:14px 0 0;color:var(--soft);font-size:.95rem}.guide img{width:44px;height:44px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 2px var(--gold)}.guide b{color:var(--text)}'
       '.foot .fphoto{border-radius:50%;object-fit:cover;box-shadow:0 0 0 3px var(--gold)}'
       '.note-sec{padding-top:8px}.note{max-width:760px;margin:0 auto;padding:22px 22px 18px;border-radius:22px;background:linear-gradient(180deg,rgba(203,251,97,.07),rgba(203,251,97,.02));box-shadow:inset 0 0 0 1px rgba(203,251,97,.28)}'
       '.note p{color:var(--soft);font-size:1.02rem;line-height:1.65;margin:0 0 12px}.note .kick{margin-bottom:10px}.note .by{color:var(--gold);font-weight:700;margin:4px 0 0}'
       '.zrec{display:flex;flex-wrap:wrap;align-items:center;gap:12px 16px;margin:22px 0 0;padding:16px;border-radius:20px;background:rgba(255,213,107,.06);box-shadow:inset 0 0 0 1px var(--line2)}'
       '.zrec .zi{flex:none;display:grid;place-items:center;width:48px;height:48px;border-radius:50%;background:rgba(45,140,255,.16);color:#7fb8ff}.zrec .zi .ic{width:22px;height:22px}'
       '.zrec .zt{flex:1 1 240px;min-width:0}.zrec small{display:block;font-weight:800;font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:#7fb8ff}'
       '.zrec b{display:block;margin:4px 0 8px;font-size:1.05rem;line-height:1.35}.zrec .zc{display:flex;flex-wrap:wrap;align-items:center;gap:8px;color:var(--soft);font-size:.92rem}'
       '.zrec code{padding:4px 10px;border-radius:8px;background:rgba(0,0,0,.35);color:#fff;font:700 .95rem/1.3 ui-monospace,Menlo,Consolas,monospace;letter-spacing:.04em;user-select:all}'
       '.zrec>.btn{flex:1 1 220px;justify-content:center}'
       '.foot .tagl{color:var(--lime);font-weight:700;letter-spacing:.5px;margin:-4px 0 14px}')

# MTG may only appear in these places on a client page: shared code names, his order form, his YouTube channel's founder call.
ALLOWED = [r"location\.hostname==='mtgtribe\.com'", r'window\.MTGV', r'MTG_PREVIEW', r'mtg-player', r'__mtgUD', r'class="vid mtgp', r'\.mtgp', r'"mtgp"', r'mtgp\b']
def leaks(s, sample=False, slug=''):
    out = []
    if slug: s = re.sub(re.escape(slug), 'client', s, flags=re.I)   # the client's own name may contain a watched word (movewithbin)
    for m in re.finditer(r'(?i)mtg|mtgtribe|musa|giant|movewith', s):
        ctx = s[max(0, m.start() - 40):m.end() + 40]
        if any(re.search(a, ctx) for a in ALLOWED): continue
        if sample and re.search(r"app\.movemint\.world/buy/mtg|MTG's invite|MTG receives", ctx): continue    # the sample says it uses MTG's link
        if re.search(r'mtgtribe\.com/mint/[a-z0-9]+|mtgtribe\.com/mintcopy/|https://mtgtribe\.com/(assets|mint)/', ctx): continue
        out.append(ctx.replace('\n', ' '))
    # every guide picture on a client page must be a neutral one (MTG's covers and posters carry his line or his link)
    for m in re.finditer(r'/mint/img/(movemint-[\w-]+?)(-cover-\d+\.webp|-poster\.jpg)', s):
        # the live call replay's cover (the free ChatGPT's thumbnail) carries no MTG: no name, line, link or photo
        if not m.group(1).endswith('-n') and m.group(1) != 'movemint-replay-30nov': out.append('MTG cover: ' + m.group(0))
    if 'mtg-tribe-logo' in s: out.append('MTG TRIBE logo on the page')
    return out

def social_preview(C, root=None):
    """mint/<slug>/og-<slug>.jpg: the guide's preview with their address and name (tools/mint-covers)."""
    dst = os.path.join(root or B.REPO, 'mint', C['slug'], f'og-{C["slug"]}.jpg')
    if os.path.exists(dst) and os.environ.get('MINT_OG') != '1': return dst
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    subprocess.run([sys.executable, os.path.join(B.REPO, 'tools', 'mint-covers', 'make_client.py'), 'og', C['slug'], C['name'], dst], check=True)
    return dst

if __name__ == '__main__':
    slug = sys.argv[1]
    C = load(slug)
    if PREVIEW: social_preview(C, sys.argv[2])
    elif slug != '_demo': social_preview(C)
    out = page(C)
    if C['sample']: out = B.own(out)       # MTG's own sample page: no ClickBaitPays card (MTG, 31 Dec 2026)
    bad = [c for c in ('\u2014', '\u2013') if c in out]
    if bad: sys.exit('em or en dash found in the page: ' + repr(bad))
    lk = leaks(out, C['sample'], C['slug'])
    if lk: sys.exit('clone: MTG still shows on the client page:\n  ' + '\n  '.join(lk[:20]))
    if PREVIEW:
        dst = sys.argv[2]
        out = re.sub(r'(src|href|srcset|imagesrcset|data-src|data-src-hd|content)="/(mint|assets)/', r'\1="\2/', out)
        out = re.sub(r'(, )/(mint|assets)/', r'\1\2/', out)
        out = out.replace('"s":"/mint/', '"s":"mint/').replace('"p":"/mint/', '"p":"mint/')
        out = re.sub(r'href="/(?!/)', 'href="https://mtgtribe.com/', out)
        out = out.replace('href="https://mtgtribe.com/mintcopy/?from=', 'href="mintcopy.html?from=')      # the preview's own order form
        out = re.sub(r'<title>.*?</title>', lambda m: f'<title>{B.esc(C["name"])} MINT Guide</title>\n<link rel="artifact-thumbnail" href="mint/{C["slug"]}/og-{C["slug"]}.jpg">', out, count=1)
        open(os.path.join(dst, 'index.html'), 'w').write(out)
        print('preview written to', dst)
    else:
        assert slug != '_demo', 'the demo is for previews only'
        d = os.path.join(B.REPO, 'mint', slug); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w').write(out)
        print(f'mint/{slug}/index.html', len(out) // 1024, 'KB (noindex, not in the sitemap)')
        sys.path.insert(0, os.path.join(B.REPO, 'tools', 'media')); import rewrite; rewrite.main()   # the videos play from media.mtgtribe.com (4 Dec 2026)
