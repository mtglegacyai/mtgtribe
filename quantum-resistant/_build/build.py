#!/usr/bin/env python3
"""Builds mtgtribe.com/quantum-resistant/ (index.html and quantum.json) from data.py.

    python3 quantum-resistant/_build/build.py

The page is written out in full, so it reads without JavaScript. qr.js only adds live prices, the filter and the tab
highlight. No em or en dashes anywhere (the build stops if one slips in).
"""
import html, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import data as D  # noqa: E402

OUT = os.path.dirname(HERE)
URL = 'https://mtgtribe.com/quantum-resistant/'
CSS_V, JS_V, OG_V = 2, 1, 1

# CoinGecko page name -> the id its price API uses, where the two differ
API_ID = {'avalanche': 'avalanche-2', 'bnb': 'binancecoin', 'hedera': 'hedera-hashgraph', 'toncoin': 'the-open-network',
          'sei': 'sei-network', 'injective': 'injective-protocol', 'near': 'near', 'midnight-3': 'midnight-3'}


def e(s):
    return html.escape(str(s), quote=True)


def cg_link(page):
    return 'https://www.coingecko.com/en/coins/' + page


def live_attrs(page, syms, p):
    """data attributes qr.js uses to swap in a live price; nothing when the coin has no CoinGecko page or price"""
    if not page or p is None:
        return ''
    return ' data-cg="%s" data-sym="%s" data-p="%s"' % (e(API_ID.get(page, page)), e('|'.join(syms)), repr(float(p)))


def pill(kind, text):
    return '<span class="pill %s">%s</span>' % (kind, e(text))


def rule_pills(c):
    out = []
    f, n, m = c.get('fixed'), c.get('newer'), c.get('meme')
    out.append(pill('y', 'Fixed max supply') if f is True else pill('r', 'No fixed max supply') if f is False else pill('p', 'Max supply not confirmed'))
    out.append(pill('y', 'Newer coin') if n is True else pill('n', 'Older coin') if n is False else pill('p', 'Launch date not confirmed'))
    if m:
        out.append(pill('r', 'Meme origin'))
    return ''.join(out)


def fits(c):
    return c.get('fixed') is True and c.get('newer') is True and not c.get('meme')


def stat(label, value, cls='', extra=''):
    return '<div class="stat %s"><div class="l">%s</div><div class="v"%s>%s</div></div>' % (cls, e(label), extra, e(value))


def dl(rows):
    return '<dl>' + ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (e(k), e(v)) for k, v in rows if v) + '</dl>'


def blk(title, items, risk=False):
    if not items:
        return ''
    return '<div class="blk%s"><h4>%s</h4><ul>%s</ul></div>' % (' r' if risk else '', e(title), ''.join('<li>%s</li>' % e(i) for i in items))


def card(c):
    grp = c['group']
    syms = [c['sym']] + [c[k] for k in ('api_sym', 'livesym') if c.get(k)]
    live = live_attrs(c.get('live', c.get('cg')), syms, c.get('p'))
    if grp == 'verified':
        status = pill('y', 'By default, independently supported')
    elif grp == 'own':
        status = pill('p', "By default, on the project's own word")
    else:
        status = pill('p', 'Opt-in or partial')
    h = ['<article class="card" id="c-%s" data-fixed="%s" data-newer="%s" data-fit="%s"%s>' % (
        e(c['sym'].lower()), '1' if c.get('fixed') is True else '0', '1' if c.get('newer') is True else '0', '1' if fits(c) else '0', live)]
    h.append('<div class="ct"><div class="coin" aria-hidden="true">%s</div><div><h3>%s <small>%s</small></h3><p class="tag">%s</p></div></div>' % (
        e(c['sym'][:4]), e(c['name']), e(c['sym']), e(c['tag'])))
    h.append('<p class="st">%s</p>' % status)
    if c.get('p') is None:
        pnote = ''
    elif '(' in c['ptxt'] and re.search(r'\d (Oct|Nov|Dec)', c['ptxt']):
        pnote = '<p class="pnote">Research price</p>'
    else:
        pnote = '<p class="pnote">Research price, 18 to 21 Dec 2026</p>'
    h.append('<div class="pricerow"><div><div class="price">%s</div>%s</div><div class="chips"><span class="chip chg" hidden></span></div></div>' % (
        e(c['ptxt']), pnote))
    # quantum box
    if grp in ('verified', 'own'):
        q = [('Signature scheme', c['scheme']), ('Live since', c['since']), ('Confirmed by', c['confirm']), ('Watch out', c['caveat'])]
    else:
        q = [('What is live', c['live_what']), ('Since', c['since']), ('Still classical', c['classical'])]
    h.append('<div class="tok"><h4>Quantum protection</h4>%s</div>' % dl(q))
    h.append('<div class="stats">%s%s%s%s%s%s</div>' % (
        stat('Market cap', c['mcap'], 'mc'), stat('Max supply', c['maxs']),
        stat('ATH', c['ath']), stat('ATL', c['atl']),
        stat('Circulating supply', c['circ']), stat('Launch', c['launch'])))
    h.append('<p class="rules">%s</p>' % rule_pills(c))
    if c.get('note'):
        h.append('<p class="warn">%s</p>' % e(c['note']))
    t = [('Emission', c.get('emission')), ('Burns and buybacks', c.get('burns')), ('Unlocks', c.get('unlock')), ('Where it trades', c.get('trades')), ('24h volume', c.get('vol'))]
    inner = '<div class="tok">%s</div>' % dl(t) + blk('What could lift it', c.get('lift')) + blk('What could hold it back', c.get('hold'), True)
    h.append('<details class="tokd"><summary>Tokenomics and details</summary>%s</details>' % inner)
    if c.get('cg'):
        h.append('<p class="more"><a href="%s" rel="nofollow noopener" target="_blank">%s on CoinGecko</a></p>' % (cg_link(c['cg']), e(c['name'])))
    h.append('</article>')
    return '\n'.join(h)


def sym_of(name):
    m = re.search(r'\(([A-Z0-9]+)', name)
    return m.group(1) if m else (name if name.isupper() else '')


def name_cell(name, page):
    if page:
        return '<b><a href="%s" rel="nofollow noopener" target="_blank">%s</a></b>' % (cg_link(page), e(name))
    return '<b>%s</b>' % e(name)


def plan_table(rows, tid):
    h = ['<div class="tw"><table class="tbl" id="%s"><thead><tr><th scope="col">Coin</th><th scope="col">Where it stands</th><th scope="col">Price</th><th scope="col">ATH and ATL</th><th scope="col">Max supply</th><th scope="col">Notes</th></tr></thead><tbody>' % tid]
    for name, page, plan, price, athatl, maxs, notes in rows:
        num = None
        m = re.match(r'\$([0-9,.]+)', price)
        if m:
            num = float(m.group(1).replace(',', ''))
        la = live_attrs(page, [sym_of(name)], num)
        h.append('<tr><td>%s</td><td data-l="Where it stands">%s</td><td data-l="Price"><span class="lp"%s>%s</span></td><td data-l="ATH and ATL">%s</td><td data-l="Max supply">%s</td><td data-l="Notes">%s</td></tr>' % (
            name_cell(name, page), e(plan), la, e(price), e(athatl), e(maxs), e(notes)))
    h.append('</tbody></table></div>')
    return '\n'.join(h)


def simple_table(head, rows, tid):
    h = ['<div class="tw"><table class="tbl" id="%s"><thead><tr>%s</tr></thead><tbody>' % (tid, ''.join('<th scope="col">%s</th>' % e(x) for x in head))]
    for r in rows:
        cells = ['<td><b>%s</b></td>' % e(r[0])] + ['<td data-l="%s">%s</td>' % (e(head[i]), r[i] if isinstance(r[i], Raw) else e(r[i])) for i in range(1, len(r))]
        h.append('<tr>%s</tr>' % ''.join(cells))
    h.append('</tbody></table></div>')
    return '\n'.join(h)


class Raw(str):
    pass


def fmt_x(p):
    x = 1 / p
    return ('%.1f' % x if x < 10 else '%d' % round(x)) + 'x'


def pos(p):
    return max(0.0, min(100.0, (math.log10(p) + 3) / 3 * 100))


def ladder():
    h = []
    for sym, name, page, p, cap, status in D.LADDER:
        w = pos(p)
        h.append('<div class="rung"%s><div class="who"><span>%s</span></div><div class="track"><div class="fill" style="width:%.1f%%"></div><div class="dot" style="left:%.1f%%"></div><span class="goal" aria-hidden="true">🎯</span></div><div class="x"><span class="xv">%s</span><small>to $1</small></div><div class="pr"><span class="lp2">$%s</span> now · %s value at $1 · %s</div></div>' % (
            live_attrs(page, [sym], p), e(sym), w, w, fmt_x(p), ('%f' % p).rstrip('0'), e(cap), e(status)))
    return '\n'.join(h)


LOCK = '<svg viewBox="0 0 64 64" width="56" height="56" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path class="sh" d="M20 28v-8a12 12 0 0 1 24 0v8"/><rect class="bd" x="12" y="28" width="40" height="28" rx="7"/><circle class="kh" cx="32" cy="40" r="4"/><path class="kh2" d="M32 44v6"/></svg>'

COUNTS = [
    ('default', 'By default', len(D.DEFAULT), 'Every wallet and transaction uses post-quantum signatures. You do nothing', 'y'),
    ('optin', 'Opt-in or partial', len(D.OPTIN), 'The protection is on mainnet, but you must switch it on, or only part of the chain has it', 'p'),
    ('planned', 'Testnet only', len(D.TESTNET), 'Built and being tested, not on mainnet yet', 'n'),
    ('roadmap', 'Roadmap or proposal', len(D.ROADMAP_BIG) + len(D.ROADMAP_SMALL), 'A plan or a draft. Nothing you can use today', 'n'),
    ('claims', 'Claim not verified', len(D.CLAIMS), 'The project says it, but no algorithm, audit or tracker entry backs it', 'n'),
    ('out', 'Not quantum resistant', len(D.RULED_OUT), 'Tagged or named "quantum", but the coin signs with classical keys', 'r'),
]


def build():
    total = sum(c[2] for c in COUNTS)
    mx = max(c[2] for c in COUNTS)
    counts = '\n'.join(
        '<a class="srow cnt" href="#%s"><span class="nm">%s<small>%s</small></span><span class="sb %s"><i style="width:%.1f%%"></i><span>%d</span></span></a>' % (
            sid, e(lab), e(desc), kind, n / mx * 100, n) for sid, lab, n, desc, kind in COUNTS)

    verified = [c for c in D.DEFAULT if c['group'] == 'verified']
    own = [c for c in D.DEFAULT if c['group'] == 'own']

    fit_rows = [(n, Raw(pill(k, s)), mx_, st, pr, catch) for n, k, s, mx_, st, pr, catch in D.FITS]
    watch_rows = [(n, Raw(pill(k, s)), pr, mx_) for n, k, s, pr, mx_ in D.WATCH]

    nc = ''.join('<li><b>%s:</b> %s</li>' % (e(a), e(b)) for a, b in D.NOT_CONFIRMED)
    src = ''.join('<li><b>%s:</b> %s</li>' % (e(g), ', '.join('<a href="%s" rel="nofollow noopener" target="_blank">%s</a>' % (e(u), e(t)) for t, u in links)) for g, links in D.SOURCES)
    notes = ''.join('<li><b>%s:</b> %s</li>' % (e(a), e(b)) for a, b in D.RULED_NOTES)
    nocoin = ''.join('<li><b>%s:</b> %s</li>' % (e(a), e(b)) for a, b in D.NO_COIN)
    fails = ''.join('<li><b>%s:</b> %s</li>' % (e(a), e(b)) for a, b in D.FAILS)

    desc = ('About 100 coins checked on 20 and 21 December 2026. 12 are quantum resistant by default, 21 are opt-in or partial, and the rest are on testnet, '
            'on a roadmap or unverified. Signature scheme, live price, ATH, ATL, max supply, circulating supply and tokenomics for each. Research, not advice.')
    ogd = ('12 coins are quantum resistant by default, 21 are opt-in or partial, and no top 100 coin protects its holders by default yet. '
           'Scheme, live price, ATH, ATL, max supply and tokenomics for each.')
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": URL + "#webpage", "url": URL, "name": "Quantum Resistant Coins Radar",
         "description": "Which cryptocurrencies are quantum resistant today, which are opt-in, and which only have a plan, with tokenomics for each.",
         "inLanguage": "en-ZA", "datePublished": "2026-12-21", "dateModified": "2026-12-21",
         "isPartOf": {"@type": "WebSite", "name": "MTG TRIBE", "url": "https://mtgtribe.com/"},
         "author": {"@type": "Person", "name": "MTG", "url": "https://musathegiant.com/"},
         "primaryImageOfPage": {"@type": "ImageObject", "url": "https://mtgtribe.com/assets/og/quantum-resistant.jpg", "width": 1200, "height": 630}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "MTG TRIBE", "item": "https://mtgtribe.com/"},
            {"@type": "ListItem", "position": 2, "name": "Quantum Resistant Coins Radar", "item": URL}]}]}

    page = f'''<!doctype html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Quantum Resistant Coins: Which Crypto Is Protected Today? | MTG TRIBE</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index,follow,max-snippet:-1">
<meta name="author" content="MTG">
<link rel="canonical" href="{URL}">
<meta name="theme-color" content="#050403">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="website"><meta property="og:site_name" content="MTG TRIBE">
<meta property="og:title" content="Quantum Resistant Coins Radar: which crypto is protected today?">
<meta property="og:description" content="{e(ogd)}">
<meta property="og:url" content="{URL}"><meta property="og:locale" content="en_ZA">
<meta property="og:image" content="https://mtgtribe.com/assets/og/quantum-resistant.jpg?v={OG_V}">
<meta property="og:image:secure_url" content="https://mtgtribe.com/assets/og/quantum-resistant.jpg?v={OG_V}">
<meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Quantum Resistant Coins Radar by MTG: which crypto is protected today">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://mtgtribe.com/assets/og/quantum-resistant.jpg?v={OG_V}">
<meta name="twitter:image:alt" content="Quantum Resistant Coins Radar by MTG: which crypto is protected today">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png?v=2">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=2">
<link rel="preconnect" href="https://api.coingecko.com" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Manrope:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="/quantum-resistant/qr.css?v={CSS_V}">
<script>if(location.protocol==='http:'&&location.hostname==='mtgtribe.com')location.replace('https:'+location.href.slice(5));</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(',', ':'))}</script>
</head>
<body>
<a class="skip" href="#main">Skip to the research</a>

<header class="bar">
 <a class="brand" href="https://mtgtribe.com/" aria-label="MTG TRIBE home"><img src="https://mtgtribe.com/mint/img/mtg-tribe-logo-96.webp" width="38" height="38" alt=""><span><b>Quantum Coins Radar</b><small>by MTG 👑 | Your Digital Architect</small></span></a>
 <div class="live" id="live"><i></i><span id="lt">Research prices</span></div>
 <button type="button" class="rf" id="rf" aria-label="Refresh prices now"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12a9 9 0 1 1-2.64-6.36"/><path d="M21 4v5h-5"/></svg></button>
</header>

<nav class="tabs" aria-label="Page sections">
 <a href="#overview">Overview</a><a href="#picture">In one picture</a><a href="#default">By default ({len(D.DEFAULT)})</a><a href="#optin">Opt-in ({len(D.OPTIN)})</a><a href="#planned">Planned</a><a href="#claims">Claims</a><a href="#rules">MTG's rules</a><a href="#out">Ruled out</a><a href="#read">Please read</a>
</nav>

<main id="main">

<section id="overview" class="hero">
 <div class="hero-copy">
  <p class="kick">Research: 20 to 21 Dec 2026 · Prices: live</p>
  <h1>Which coins are quantum resistant today?<br><span>About 100 checked. 12 by default.</span></h1>
  <p class="lede">A quantum computer strong enough to break today's crypto signatures does not exist yet, but chains are already changing their locks. This page sorts every coin that claims quantum resistance by what is really live on mainnet: {len(D.DEFAULT)} protect every holder by default, {len(D.OPTIN)} have it as an opt-in or on part of the chain, and the rest are on testnet, on a roadmap or unverified. Each coin shows its signature scheme, price, ATH, ATL, max supply, circulating supply and tokenomics.</p>
 </div>
 <div class="kpis">
  <div class="kpi"><div class="l">Quantum resistant by default</div><div class="v">{len(D.DEFAULT)}</div><div class="s mu">Every wallet, no action needed</div></div>
  <div class="kpi"><div class="l">With independent support</div><div class="v">{len(verified)}</div><div class="s mu">QRL, Quantus, Tidecoin, Mochimo, Abelian</div></div>
  <div class="kpi"><div class="l">Live, but opt-in or partial</div><div class="v">{len(D.OPTIN)}</div><div class="s mu">Zcash, Algorand, NEAR, Sui, Canton and more</div></div>
  <div class="kpi"><div class="l">Top 100 coins protected by default</div><div class="v">0</div><div class="s mu">DefiLlama tracks 60 chains: none at mainnet default</div></div>
 </div>
 <div class="panel" aria-label="Where the coins stand">
  <div class="ph"><h2>Where the {total} coins stand</h2><span class="hint">Tap a row to jump to its coins</span></div>
  {counts}
  <p class="note">Six more projects have no coin trading yet. They are listed under Planned. The biggest coins by default are small: QRL is about $110M in market cap, and the other eleven are under $10M each.</p>
 </div>
</section>

<section id="picture" class="panel">
 <div class="ph"><h2>Quantum resistance in one picture</h2><span class="hint">A wallet is a padlock that everybody can see</span></div>
 <div class="locks">
  <div class="lock old">{LOCK}<h3>Today's padlock</h3><p>Your public key is a padlock on show to the world. Your private key is the only key that opens it. No normal computer can work out the key by looking at the padlock. A strong enough quantum computer could. Most coins still use this padlock.</p></div>
  <div class="lock opt">{LOCK}<h3>New padlock, fitted by you</h3><p>Opt-in chains offer a new padlock built on maths that quantum computers are not known to break. But you have to fit it yourself: move to a new kind of account, wallet or key. Coins left on the old padlock stay as they were.</p></div>
  <div class="lock new">{LOCK}<h3>New padlock on every door</h3><p>By default chains give every wallet the new padlock from the start. That is the strongest label on this page. A wrapped or ERC-20 copy of such a coin does not count: it sits behind the old padlock of the chain it trades on.</p></div>
 </div>
 <p class="note"><b>Where the picture stops working:</b> nobody can pick the old padlock today. The largest key of this kind broken in public is 15 bits, and Bitcoin uses 256. The risk is about the coming years, and it is biggest for coins whose public keys are already visible on chain. The new padlocks have names you will see below: ML-DSA (Dilithium), SLH-DSA (SPHINCS+), Falcon and XMSS.</p>
</section>

<section id="default">
 <div class="sh"><h2>Quantum resistant today, by default</h2><p>Every transaction on these {len(D.DEFAULT)} chains is signed with a post-quantum scheme. The first {len(verified)} are backed by an independent tracker, audit or both. The other {len(own)} rest on the project's own word.</p></div>
 <div class="filters" id="filters" role="group" aria-label="Filter the {len(D.DEFAULT) + len(D.OPTIN)} coins with something live" hidden>
  <button type="button" data-f="all" aria-pressed="true">All {len(D.DEFAULT) + len(D.OPTIN)}</button><button type="button" data-f="fixed" aria-pressed="false">Fixed max supply</button><button type="button" data-f="newer" aria-pressed="false">Newer coins</button><button type="button" data-f="fit" aria-pressed="false">Fits all three rules</button>
  <span class="hint" id="fcount"></span>
 </div>
 <h3 class="sub">Independently supported</h3>
 <div class="cards">
{chr(10).join(card(c) for c in verified)}
 </div>
 <h3 class="sub">On the project's own word</h3>
 <div class="cards">
{chr(10).join(card(c) for c in own)}
 </div>
</section>

<section id="optin">
 <div class="sh"><h2>Live on mainnet, but opt-in or partial</h2><p>These {len(D.OPTIN)} have something post-quantum on mainnet. Either you have to switch it on yourself, or it covers only part of the chain, or the token you can buy sits on a classical chain. Each card says what is live and what is still classical.</p></div>
 <div class="cards">
{chr(10).join(card(c) for c in D.OPTIN)}
 </div>
</section>

<section id="planned" class="panel">
 <div class="ph"><h2>Planned: on testnet</h2><span class="hint">Built and being tested, not on mainnet. Dates are the projects' own targets</span></div>
 {plan_table(D.TESTNET, 't-test')}
 <h3 class="sub">No coin trading yet</h3>
 <ul class="plain">{nocoin}</ul>
</section>

<section id="roadmap" class="panel">
 <div class="ph"><h2>Planned: roadmap or proposal</h2><span class="hint">A plan, a draft or research. Nothing you can use today</span></div>
 <h3 class="sub">Large coins</h3>
 {plan_table(D.ROADMAP_BIG, 't-big')}
 <h3 class="sub">Smaller coins</h3>
 {plan_table(D.ROADMAP_SMALL, 't-small')}
</section>

<section id="claims" class="panel">
 <div class="ph"><h2>Claim not verified</h2><span class="hint">The project says quantum resistant. No named algorithm, audit or tracker entry was found to back it</span></div>
 {simple_table(['Coin', 'Price', 'Max supply', 'Why it is not verified'], D.CLAIMS, 't-claims')}
</section>

<section id="rules" class="panel">
 <div class="ph"><h2>MTG's three rules: which coins fit?</h2><span class="hint">The same rules as Path to $1 Radar</span></div>
 <div class="three">
  <div class="rule"><b>1. Fixed max supply</b><span>No maximum supply or unlimited supply means new coins keep being minted</span></div>
  <div class="rule"><b>2. Newer coin</b><span>Started trading after the April 2024 Bitcoin halving, so the 2028 halving will be its first</span></div>
  <div class="rule"><b>3. No meme coins</b><span>Including coins that began as one</span></div>
 </div>
 <p class="lead2">Only <b>Quantus (QTC)</b> meets all three rules with verified, by default protection. Nine more meet the three rules with weaker or no protection yet.</p>
 {simple_table(['Coin', 'Quantum status', 'Max supply', 'Started', 'Price and distance to $1', 'The catch'], fit_rows, 't-fit')}
 <h3 class="sub">Coins that miss one rule</h3>
 <ul class="plain">{fails}</ul>
</section>

<section id="ladder-s" class="panel ladder" aria-label="Distance to $1">
 <div class="ph"><h2>The road to $1</h2><span class="hint">Fixed max supply coins under $1. Scale: $0.001 to $1, each step is 10 times</span></div>
 <div id="ladder">
{ladder()}
 </div>
 <div class="axis" aria-hidden="true"><span>$0.001</span><span>$0.01</span><span>$0.10</span><span>$1</span></div>
 <p class="note">Value at $1 is the max supply in dollars (FDV at $1). Sui, Algorand, Hedera, Midnight and Kaspa would each need a value of $10B or more. The small by default coins (Tidecoin, Neptune Cash, Mochimo, Abelian) would need far less, but they trade on one or two small exchanges with very little volume.</p>
</section>

<section id="watch" class="panel">
 <div class="ph"><h2>The Path to $1 coins</h2><span class="hint">Where the 12 coins on <a href="/path-to-1/">Path to $1 Radar</a> stand on quantum resistance</span></div>
 {simple_table(['Coin', 'Quantum status', 'Price', 'Max supply'], watch_rows, 't-watch')}
 <p class="note">Canton Coin is the only one with post-quantum signatures on mainnet, opt-in since 19 December 2026. Live prices for these twelve are on <a href="/path-to-1/">Path to $1 Radar</a>.</p>
</section>

<section id="out" class="panel">
 <div class="ph"><h2>Checked and ruled out</h2><span class="hint">Tagged or named "quantum", but not quantum resistant</span></div>
 {simple_table(['Coin', 'Why it is ruled out'], D.RULED_OUT, 't-out')}
 <h3 class="sub">Easy to mix up</h3>
 <ul class="plain">{notes}</ul>
</section>

<section id="read" class="read">
 <h2>Please read.</h2>
 <p>This page is research and education, not financial advice. A quantum resistant signature does not make a coin a good buy: most of the coins that are protected by default are very small, thinly traded and can fall a long way fast. The research was done on {D.RESEARCH}. Prices and supply came from CoinGecko, ATH and ATL dates from CoinMarketCap, and the quantum status from project docs, DefiLlama Quantum Readiness, the Blockchain Quantum Readiness Index (QR Index) and CertiK's post-quantum tracker. Live prices come from CoinGecko and can be late or wrong. When a live price is not available, the page shows the research price with its date. Projects ship upgrades fast, so check each one yourself before you act. The stored research is published as <a href="/quantum-resistant/quantum.json">open data</a>.</p>
 <details class="tokd"><summary>What could not be confirmed</summary><ul class="plain">{nc}</ul></details>
 <details class="tokd"><summary>Sources</summary><ul class="plain">{src}</ul></details>
</section>

</main>

<footer class="foot">
 <p class="slogan">Let's Get This Crypto! 💪</p>
 <p>MTG 👑 | Your Digital Architect • <a href="https://musathegiant.com/">MusaTheGiant.com</a></p>
 <p class="links"><a href="/path-to-1/">Coins: Path to $1</a><a href="/cryptostocks/">Crypto Stocks Radar</a><a href="/dashboard/">MTG TRIBE dashboard</a><a href="/">mtgtribe.com home</a></p>
 <p class="src">Prices: <a href="https://www.coingecko.com/" rel="nofollow">CoinGecko</a></p>
</footer>

<script src="/quantum-resistant/qr.js?v={JS_V}"></script>
<script src="/assets/tribe/bottom-nav.js?v=1" defer></script>
</body>
</html>
'''
    bad = re.findall('[\u2013\u2014]', page)
    if bad:
        sys.exit('dash found in page: %d' % len(bad))
    with open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(page)

    keep = ('sym', 'name', 'cg', 'tag', 'scheme', 'since', 'confirm', 'caveat', 'live_what', 'classical', 'ptxt', 'mcap', 'vol', 'ath', 'atl',
            'maxs', 'fixed', 'circ', 'launch', 'newer', 'meme', 'emission', 'burns', 'unlock', 'trades', 'lift', 'hold', 'note')
    slim = lambda c: {k: c[k] for k in keep if c.get(k) not in (None, [], '')}
    rows = lambda rs, keys: [dict(zip(keys, r)) for r in rs]
    pk = ('coin', 'coingecko_page', 'status', 'price', 'ath_atl', 'max_supply', 'notes')
    data = {
        'page': URL, 'researched': D.RESEARCH, 'note': 'Research, not financial advice. Prices are research copies from 18 to 21 Dec 2026 unless a date is given. "Not confirmed" means the figure was not found on a page that was opened.',
        'by_default': [dict(slim(c), support='independent' if c['group'] == 'verified' else 'own word') for c in D.DEFAULT],
        'opt_in_or_partial': [slim(c) for c in D.OPTIN],
        'testnet': rows(D.TESTNET, pk), 'no_coin_yet': rows(D.NO_COIN, ('project', 'notes')),
        'roadmap_large': rows(D.ROADMAP_BIG, pk), 'roadmap_smaller': rows(D.ROADMAP_SMALL, pk),
        'claim_not_verified': rows(D.CLAIMS, ('coin', 'price', 'max_supply', 'why')),
        'ruled_out': rows(D.RULED_OUT, ('coin', 'why')),
        'fits_three_rules': rows(D.FITS, ('coin', 'kind', 'status', 'max_supply', 'started', 'price', 'catch')),
        'not_confirmed': rows(D.NOT_CONFIRMED, ('topic', 'detail')),
    }
    for r in data['fits_three_rules']:
        r.pop('kind')
    js = json.dumps(data, ensure_ascii=False, indent=1)
    if re.search('[\u2013\u2014]', js):
        sys.exit('dash found in json')
    with open(os.path.join(OUT, 'quantum.json'), 'w', encoding='utf-8') as f:
        f.write(js + '\n')
    print('built: %d default, %d opt-in, %d total rows, page %d bytes' % (len(D.DEFAULT), len(D.OPTIN), total, len(page.encode())))


if __name__ == '__main__':
    build()
