#!/usr/bin/env python3
"""Builds mtgtribe.com/accumulation-radar/ (index.html and coins.json) from _build/facts.json, dates.json and snapshot.json.

    python3 accumulation-radar/_build/build.py

MTG, 22 Dec 2026: the 21 coins he would accumulate, laid out like Path to $1 Radar, "even much better". The page wears that
page's own stylesheet (/path-to-1/p1.css) and adds ar.css. Everything is written out in full, so it reads without JavaScript;
ar.js makes it live. facts.json: the research per coin (change facts there, never in index.html). dates.json: market wide dates.
snapshot.json: CoinGecko's figures on the research day, shown until the live ones arrive.
To add a coin: one object in facts.json (same keys), its CoinGecko row in snapshot.json, its id and Binance pair in COINS.
The build stops on an em or en dash, a missing field, or an unlock date that has passed.
"""
import datetime, html, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'assets', 'coins', '_build'))
import official  # noqa: E402  the two safety buttons on every coin
URL = 'https://mtgtribe.com/accumulation-radar/'
CSS_V, JS_V, OG_V, P1_CSS_V = 3, 4, 1, 13
ASOF = '22 Dec 2026'
TODAY = datetime.date(2026, 12, 22)

# MTG's own order. sym -> CoinGecko id, Binance pair (None: not there, or the ticker belongs to another coin), Max chart
COINS = [('BTC', 'bitcoin', 'BTC', 1), ('ETH', 'ethereum', 'ETH', 1), ('ZEC', 'zcash', 'ZEC', 1), ('SOL', 'solana', 'SOL', 1),
         ('BNB', 'binancecoin', 'BNB', 1), ('HYPE', 'hyperliquid', 'HYPE', 0), ('SUI', 'sui', 'SUI', 1), ('NEAR', 'near', 'NEAR', 1),
         ('TAO', 'bittensor', 'TAO', 1), ('VVV', 'venice-token', None, 0), ('LINK', 'chainlink', 'LINK', 1), ('ONDO', 'ondo-finance', 'ONDO', 0),
         ('AAVE', 'aave', 'AAVE', 1), ('MORPHO', 'morpho', 'MORPHO', 0), ('ENA', 'ethena', 'ENA', 1), ('ETHFI', 'ether-fi', 'ETHFI', 1),
         ('LIT', 'lighter', None, 0), ('UNI', 'uniswap', 'UNI', 1), ('JUP', 'jupiter-exchange-solana', 'JUP', 1),
         ('AERO', 'aero', 'AERO', 0), ('PUMP', 'pump-fun', 'PUMP', 0)]
GOLD_OZ = 224200 * 32150.7466  # World Gold Council: 224,200 tonnes above ground at the end of Q3 2026
GROUPS = ['Money', 'Smart contract chains', 'AI', 'DeFi', 'Trading', 'Real world assets', 'Privacy']
MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()


def load(n):
    return json.load(open(os.path.join(HERE, n)))


def e(s):
    return html.escape(str(s), quote=True)


def money(v):
    a = abs(v)
    if a >= 1e12:
        return '$%.*fT' % (0 if a >= 1e14 else 1 if a >= 1e13 else 2, v / 1e12)
    if a >= 1e9:
        return '$%.*fB' % (0 if a >= 1e11 else 1, v / 1e9)
    if a >= 1e6:
        return '$%.1fM' % (v / 1e6)
    if a >= 1000:
        return '$' + format(round(v), ',')
    if a >= 1:
        return '$%.2f' % v
    if a >= .01:
        return '$%.4f' % v
    return '$%.*f' % (min(14, 2 - math.floor(math.log10(a))), v) if a else '$0'


def usd(v):
    return '<span data-usd="%r">%s</span>' % (float(v), money(v))


def count(n):
    if n >= 1e12:
        return '%g trillion' % round(n / 1e12, 2)
    if n >= 999.5e6:
        return '%.*f billion' % (0 if n >= 1e11 else 1, n / 1e9)
    return '%.*f million' % (0 if n >= 1e8 else 1, n / 1e6)


def xf(x):
    return str(round(x)) if x >= 9.95 else '%.1f' % x


def day(iso):
    y, m, d = iso[:10].split('-')
    return '%d %s %s' % (int(d), MON[int(m) - 1], y)


def host(u):
    return re.sub(r'^(www|app)\.', '', re.sub(r'^https?://([^/]+).*$', r'\1', u))


PILL = {'yes': ('y', 'Yes'), 'no': ('n', 'No'), 'proposed': ('p', 'Proposed'), 'paused': ('p', 'Paused'), 'one-off': ('p', 'One-off'), 'unknown': ('n', 'Unclear')}


def pill(st):
    return '<span class="pill %s">%s</span>' % PILL[st]


def fits(c, size):
    """how big an amount is, in words"""
    for n, m in (('all the gold in the world', REF['gold']), ('Bitcoin today', REF['btc']), ('Ethereum today', REF['eth']), ('Solana today', REF['sol'])):
        if size >= m * .95:
            x = size / m
            if x < 1.05:
                return 'about the size of ' + n
            return ('about %s times the size of ' % (format(round(x), ',') if x >= 9.5 else '%g' % round(x, 1)) if x >= 1.95 else 'bigger than ') + n
    return 'smaller than Solana today'


def blk(t, items, r=False):
    return '<div class="blk%s"><h4>%s</h4><ul>%s</ul></div>' % (' r' if r else '', e(t), ''.join('<li>%s</li>' % e(i) for i in items))


def logo(sym):
    return '<span class="logo" aria-hidden="true">%s</span>' % e(sym[0])


def earn(c):
    x = c.get('earns') or {}
    return x if x.get('usd') else None


def card(c):
    k, s, sym = c['pk'], c['snap'], c['sym']
    x = k['p'] / s['p']
    low = sym.lower()
    h = ['<article class="card" id="c-%s" data-sym="%s" aria-labelledby="h-%s">' % (low, sym, low)]
    h.append('<div class="ct">%s<div><h3 id="h-%s">%s <span class="mu tk">%s</span></h3><div class="tag">%s</div></div><span class="rank">#%d</span></div>' % (logo(sym), low, e(c['name']), sym, e(c['tag']), s['rank']))
    h.append('<div class="pricerow"><div class="price">%s</div><div class="chips" hidden><span class="chip c1"></span><span class="chip c7"></span></div></div><p class="cnote pnote">Research price, %s</p>' % (usd(s['p']), ASOF))
    rng = [('7', '7D'), ('30', '30D'), ('365', '1Y')] + ([('max', 'Max')] if c['maxc'] else [])
    h.append('<div class="chart"><div class="plot"><span class="msg">The live chart loads here</span></div><div class="cfoot"><span class="cnote"></span><div class="seg cr" role="group" aria-label="%s chart range">%s</div></div></div>' % (
        e(c['name']), ''.join('<button type="button" data-r="%s" aria-pressed="%s">%s</button>' % (r, 'true' if r == '7' else 'false', t) for r, t in rng)))
    h.append(official.html(sym))
    h.append('<div class="need"><div class="n">%sx</div><p>The price would need to grow about <b>%s times</b> to get back to its peak of <b>%s</b>.</p></div>' % (xf(x), xf(x), usd(k['p'])))
    if c.get('ath_note'):
        h.append('<p class="cnote">%s</p>' % e(c['ath_note']))
    h.append('<p class="why"><b>Why it is on the list:</b> %s</p>' % e(c['why']))
    h.append('<p class="warn">Watch out: %s</p>' % e(c['warn']))
    mx = s['max']
    sup = ('<div class="l">%s</div><div class="v msup">%s</div><div class="supbar" aria-hidden="true"><i style="width:%.0f%%"></i></div>' % ('Supply left after burns' if c.get('burnt') else 'Max supply', count(mx), min(100, s['circ'] / mx * 100)) if mx
           else '<div class="l">Max supply</div><div class="v"><span class="dn">No max supply</span></div>')
    h.append('<div class="stats"><div class="stat"><div class="l">Market cap</div><div class="v mc">%s</div></div><div class="stat volc"><div class="l">24h volume</div><div class="v vol">%s<small class="mu ext-s">%s</small></div></div><div class="stat full"><div class="l">Market cap at its peak price</div><div class="v mca">%s</div></div>'
             '<div class="stat ext"><div class="l">ATH - All-time high</div><div class="v ath">%s<small class="mu ext-s">%s</small></div></div><div class="stat ext"><div class="l">ATL - All-time low</div><div class="v atl">%s<small class="mu ext-s">%s</small></div></div>'
             '<div class="stat full">%s<small class="mu out">%s circulating%s</small></div></div>' % (
                 usd(s['mc']), usd(s['vol']), ASOF, usd(k['p'] * s['circ']), usd(s['ath']), day(s['athD']), usd(s['atl']), day(s['atlD']), sup, count(s['circ']), ' (%d%% of %s)' % (round(s['circ'] / mx * 100), 'what is left' if c.get('burnt') else 'max supply') if mx else ' today'))
    t = k['p'] * 10 * s['circ']
    h.append('<p class="vs">10x past its peak would be <b>%s</b> a coin and a market cap of <b>%s</b>: %s.</p>' % (usd(k['p'] * 10), usd(t), fits(c, t)))
    u = c.get('next_unlock')
    rows = [('Max supply', e(c['max_supply_rule'])), ('Circulating', '<span class="dcirc">%s</span>' % count(s['circ'])), ('Total supply', count(s['tot'])), ('Launch', day(c['tge'])),
            ('Inflation', e(c['inflation'])), ('Buyback', pill(c['buyback']['status']) + ' ' + e(c['buyback']['note'])), ('Burn', pill(c['burn']['status']) + ' ' + e(c['burn']['note'])),
            ('Vesting', e(c['vesting'])),
            ('Next unlock', '%s: %s %s <small class="mu">(about %g%% of circulating supply)</small><br><small class="mu">%s</small>' % (day(u['date']), count(u['amount']), sym, u['pct_circ'], e(u['who'] + ('. ' + c['next_unlock_note'] if c['next_unlock_note'] else ''))) if u else e(c['next_unlock_note']))]
    x_ = earn(c)
    money_rows = [('Last ' + x_['period'], '%s<br><small class="mu">%s</small>' % (usd(x_['usd']), e(x_['what'])))] if x_ else [('Income', e((c.get('earns') or {}).get('what') or 'Not shown'))]
    money_rows += [('What holders get', e(c['holder_value']))]
    dl = lambda rs: '<dl>%s</dl>' % ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (e(a), b) for a, b in rs)
    src = ', '.join('<a href="%s" rel="nofollow noopener" target="_blank">%s</a>' % (e(q), e(host(q))) for q in c['sources'])
    h.append('<details class="more1"><summary>Tokenomics, earnings, strengths and risks</summary><div class="in"><div class="tok"><h4>Tokenomics</h4>%s</div><div class="tok"><h4>What it earns</h4>%s</div>%s%s<p class="cnote">Checked %s. Sources: %s</p><a class="more" href="https://www.coingecko.com/en/coins/%s" rel="nofollow noopener" target="_blank">See %s on CoinGecko</a></div></details>' % (
        dl(rows), dl(money_rows), blk('What could lift it', c['lift']), blk('What could hold it back', c['hold'], True), ASOF, src, c['page'], sym))
    h.append('</article>')
    return '\n'.join(h)


def rung(c):
    x = c['pk']['p'] / c['snap']['p']
    w = min(100, 100 / x)
    return '<a class="rung" href="#c-%s" data-sym="%s"><span class="who">%s%s</span><span class="track" role="img" aria-label="%s is at %.0f%% of its peak"><span class="fill" style="width:%.1f%%"></span><span class="dot" style="left:%.1f%%"></span><span class="goal" aria-hidden="true">👑</span></span><span class="x"><span class="xv">%sx</span><small>to its peak</small></span><span class="pr">%s today, peak %s</span></a>' % (
        c['sym'].lower(), c['sym'], logo(c['sym']), c['sym'], e(c['name']), w, w, w, xf(x), usd(c['snap']['p']), usd(c['pk']['p']))


def pct(v):
    if v is None:
        return '<span class="mu">not yet</span>'
    a = abs(v)
    return '<span class="%s">%s %s%%</span>' % ('up' if v >= 0 else 'dn', '▲' if v >= 0 else '▼', format(round(a), ',') if a >= 100 else '%.1f' % a)


def table(view, cap, heads, row, coins):
    h = ['<table class="cmp" data-view="%s"><caption>%s</caption><thead><tr><th scope="col" data-first="ascending"><button type="button">Coin</button></th>%s</tr></thead><tbody>' % (
        view, e(cap), ''.join('<th scope="col"%s><button type="button">%s</button></th>' % (' data-first="ascending"' if t == 'Next unlock' else '', e(t)) for t in heads))]
    for c in coins:
        cells = ''.join('<td%s data-v="%s">%s</td>' % (' data-k="%s"' % k if k else '', '' if v is None else v, t) for k, v, t in row(c))
        h.append('<tr data-cmp="%s"><th scope="row" data-v="%s"><a href="#c-%s">%s<small>%s</small></a></th>%s</tr>' % (c['sym'], c['sym'], c['sym'].lower(), c['sym'], e(c['name']), cells))
    return '\n'.join(h + ['</tbody></table>'])


def r_perf(c):
    return [(k, c['snap'][k], pct(c['snap'][k])) for k in ('d1', 'd7', 'd30', 'd365')]


def r_sup(c):
    s, u = c['snap'], c.get('next_unlock')
    r = s['circ'] / s['max'] if s['max'] else None
    return [('circ', r, '%d%%' % round(r * 100) if r else 'No max'), (None, s['max'], count(s['max']).replace(' million', 'M').replace(' billion', 'B').replace(' trillion', 'T') if s['max'] else '<span class="dn">No max</span>'),
            (None, u['date'] if u else None, '%s<small>%g%% of circulating</small>' % (day(u['date'])[:-5], u['pct_circ']) if u else '<span class="mu">No date</span>')]


def r_val(c):
    x = earn(c)
    yr = x['usd'] * (12 if x['period'].startswith('30') else 1) if x else None
    return [(None, yr, usd(yr) if x else '<span class="mu">Not shown</span>')] + [(None, {'yes': 3, 'one-off': 2, 'paused': 1, 'proposed': 1}.get(c[k]['status'], 0), pill(c[k]['status'])) for k in ('buyback', 'burn')]


def dates(ds):
    h = []
    for x in ds:
        y, m, dd = x['d'].split('-')
        cat = 'market' if x['sym'] == 'Market' else 'unlock' if x['kind'] == 'Unlock' else 'project'
        a = ' data-approx="1"' if x.get('approx') else ''
        h.append('<div class="date" data-d="%s" data-k="%s"%s><div class="cal"><b>%s %s</b><span>%s</span></div><div><h3>%s</h3><p>%s</p><span class="kind">%s</span><span class="left">%s%s</span><a class="src1" href="%s" rel="nofollow noopener" target="_blank">Source</a></div></div>' % (
            x['d'], cat, a, MON[int(m) - 1].upper(), y[2:], '~' if x.get('approx') else int(dd), e(x['t']), e(x['s']), e(x['sym'] + ' · ' + x['kind'] if x['sym'] != 'Market' else 'Whole market'),
            'Around ' if x.get('approx') else '', day(x['d']), e(x['source'])))
    return '\n'.join(h)


BUS = ('<svg viewBox="0 0 230 150" aria-hidden="true"><rect class="bd" x="8" y="18" width="214" height="104" rx="18"/><rect class="rf1" x="8" y="18" width="214" height="14" rx="7"/>'
       + ''.join('<rect class="%s" x="%d" y="%d" width="22" height="26" rx="6"/>' % ('s0' if r == 0 and i < 3 else 's1', 24 + i * 31, 42 + r * 36) for r in range(2) for i in range(6))
       + '<circle class="wh" cx="58" cy="124" r="15"/><circle class="wh" cx="172" cy="124" r="15"/></svg>')

REF = {}


def build():
    facts = {c['sym']: c for c in load('facts.json')}
    snap = {r['id']: r for r in load('snapshot.json')}
    coins = []
    for sym, cid, bn, mx in COINS:
        c, r = facts[sym], snap[cid]
        assert c['group'] in GROUPS, (sym, c['group'])
        g = lambda k: r.get('price_change_percentage_%s_in_currency' % k)
        c.update(id=cid, page=c.get('page', cid), bn=bn, maxc=mx, snap=dict(
            p=r['current_price'], mc=r['market_cap'], vol=r['total_volume'], circ=r['circulating_supply'], tot=r['total_supply'], max=r['total_supply'] if c.get('burnt') else r['max_supply'], rank=r['market_cap_rank'],
            ath=r['ath'], athD=r['ath_date'][:10], atl=r['atl'], atlD=r['atl_date'][:10], d1=g('24h'), d7=g('7d'), d30=g('30d'), d365=g('1y')))
        c['pk'] = c.get('peak') or {'p': r['ath'], 'd': r['ath_date'][:10]}
        u = c.get('next_unlock')
        assert not u or datetime.date.fromisoformat(u['date']) >= TODAY, 'unlock passed: ' + sym
        coins.append(c)
    by = {c['sym']: c for c in coins}
    REF.update(btc=by['BTC']['snap']['mc'], eth=by['ETH']['snap']['mc'], sol=by['SOL']['snap']['mc'], gold=snap['pax-gold']['current_price'] * GOLD_OZ)
    ds = [dict(x, sym=c['sym']) for c in coins for x in c['dates']] + [dict(x, sym='Market') for x in load('dates.json')]
    ds = sorted((x for x in ds if datetime.date.fromisoformat(x['d']) >= TODAY), key=lambda x: x['d'])
    nx = next(x for x in ds if not x.get('approx'))
    near = sorted(coins, key=lambda c: c['pk']['p'] / c['snap']['p'])
    first = near[0]
    up = sum(c['snap']['d1'] >= 0 for c in coins)
    groups = [g for g in GROUPS if any(c['group'] == g for c in coins)]
    data = {'asof': ASOF, 'goldOz': GOLD_OZ, 'ref': REF, 'coins': [
        {'sym': c['sym'], 'name': c['name'], 'id': c['id'], 'bn': c['bn'], 'group': c['group'], 'max': c['snap']['max'],
         **({'peak': c['peak']} if c.get('peak') else {}), **({'burnt': 1} if c.get('burnt') else {}), **{k: c['snap'][k] for k in ('p', 'mc', 'circ', 'tot', 'ath', 'athD', 'atl', 'atlD', 'd1', 'd7', 'd30', 'd365')}} for c in coins]}
    ena = by['ENA']['snap']
    n = len(coins)
    names = ', '.join(c['name'] for c in coins)
    title = 'Accumulation Radar | 21 Crypto Coins, Live | MTG TRIBE'
    desc = 'MTG\'s own watchlist of 21 established coins, live: price, charts, distance back to the all-time high, tokenomics, fees earned, unlocks and dates to watch.'
    assert len(title) <= 60 and len(desc) <= 160, (len(title), len(desc))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": URL + "#webpage", "url": URL, "name": "Accumulation Radar", "description": desc, "inLanguage": "en-ZA", "datePublished": "2026-12-22", "dateModified": "2026-12-22",
         "isPartOf": {"@type": "WebSite", "name": "MTG TRIBE", "url": "https://mtgtribe.com/"}, "author": {"@type": "Person", "name": "MTG", "url": "https://musathegiant.com/"},
         "primaryImageOfPage": {"@type": "ImageObject", "url": "https://mtgtribe.com/assets/og/accumulation-radar.jpg", "width": 1200, "height": 630}, "mainEntity": {"@id": URL + "#list"}},
        {"@type": "ItemList", "@id": URL + "#list", "name": "The 21 coins on the Accumulation Radar", "numberOfItems": n,
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": '%s (%s)' % (c['name'], c['sym']), "url": URL + '#c-' + c['sym'].lower()} for i, c in enumerate(coins)]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "MTG TRIBE", "item": "https://mtgtribe.com/"}, {"@type": "ListItem", "position": 2, "name": "Accumulation Radar", "item": URL}]}]}
    btn = lambda k, v, t, on=False: '<button type="button" data-%s="%s" aria-pressed="%s">%s</button>' % (k, e(v), 'true' if on else 'false', e(t))
    og = 'Bitcoin, Ethereum, Solana, Zcash, Hyperliquid and 16 more: live prices, how far each is from its all-time high, tokenomics, unlocks and dates to watch.'
    page = f'''<!doctype html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<meta name="author" content="MTG">
<link rel="canonical" href="{URL}">
<meta name="theme-color" content="#050403">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="website"><meta property="og:site_name" content="MTG TRIBE">
<meta property="og:title" content="Accumulation Radar: 21 coins, and how far each is from its peak">
<meta property="og:description" content="{e(og)}">
<meta property="og:url" content="{URL}"><meta property="og:locale" content="en_ZA">
<meta property="og:image" content="https://mtgtribe.com/assets/og/accumulation-radar.jpg?v={OG_V}">
<meta property="og:image:secure_url" content="https://mtgtribe.com/assets/og/accumulation-radar.jpg?v={OG_V}">
<meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Accumulation Radar by MTG: 21 coins and the road back to each all-time high">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://mtgtribe.com/assets/og/accumulation-radar.jpg?v={OG_V}">
<meta name="twitter:image:alt" content="Accumulation Radar by MTG: 21 coins and the road back to each all-time high">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png?v=2">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=2">
<link rel="preconnect" href="https://api.coingecko.com" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Manrope:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="/path-to-1/p1.css?v={P1_CSS_V}">
<link rel="stylesheet" href="/accumulation-radar/ar.css?v={CSS_V}">
<link rel="stylesheet" href="/assets/coins/official.css?v={official.V}">
<script>if(location.protocol==='http:'&&location.hostname==='mtgtribe.com')location.replace('https:'+location.href.slice(5));</script>
</head>
<body>
<a class="skip" href="#main">Skip to the dashboard</a>

<header class="bar">
 <a class="brand" href="https://mtgtribe.com/" aria-label="MTG TRIBE home"><img src="https://mtgtribe.com/mint/img/mtg-tribe-logo-96.webp" width="38" height="38" alt=""><span><b>Accumulation <span class="wide">Radar</span></b><small>by MTG 👑 | Your Digital Architect</small></span></a>
 <div class="live" id="live"><i></i><span id="lt">Connecting</span></div>
 <div class="ccy" role="group" aria-label="Show values in"><button type="button" data-c="USD" aria-pressed="true">$ USD</button><button type="button" data-c="ZAR" aria-pressed="false">R ZAR</button></div>
 <button type="button" class="rf" id="rf" aria-label="Refresh prices now"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12a9 9 0 1 1-2.64-6.36"/><path d="M21 4v5h-5"/></svg></button>
</header>

<nav class="tabs" aria-label="Dashboard sections">
 <a href="#overview">Overview</a><a href="#coins">The {n} coins</a><a href="#compare">Compare</a><a href="#size">Size check</a><a href="#dates">Dates</a><a href="#picture">In one picture</a><a href="#read">Please read</a>
</nav>

<main id="main">

<section id="overview" class="hero">
 <div class="hero-copy">
  <p class="kick">Research: {ASOF} · Prices: live</p>
  <h1>21 coins I would accumulate.<br><span>How far is each from its peak?</span></h1>
  <p class="lede">This is my own watchlist: the coins I would build up over time if I had the means, because each one has a working network or product behind it. Every coin shows its live price, charts, tokenomics, what it earns, and the dates to look out for. Each bar below shows today's price as a part of its all-time high (ATH). The number on the right is how many times the price would have to grow to get back there. Smaller is closer.</p>
 </div>
 <div class="kpis" id="kpis">
  <div class="kpi"><div class="l">Bitcoin</div><div class="v" id="k-b">{usd(by['BTC']['snap']['p'])}</div><div class="s" id="k-bs"><span class="mu">research figure</span></div></div>
  <div class="kpi"><div class="l">Whole crypto market</div><div class="v" id="k-m">{usd(1.77e12)}</div><div class="s" id="k-ms"><span class="mu">research figure</span></div></div>
  <div class="kpi"><div class="l">Fear and Greed index</div><div class="v" id="k-f">12 of 100</div><div class="fg" id="k-fg" hidden><i style="left:12%"></i></div><div class="s mu" id="k-fs">Extreme Fear</div></div>
  <div class="kpi"><div class="l">Closest to its peak</div><div class="v" id="k-c">{first['sym']} · {xf(first['pk']['p'] / first['snap']['p'])}x</div><div class="s mu" id="k-cs">{e(first['name'])} at {usd(first['snap']['p'])}</div></div>
  <div class="kpi"><div class="l">Up in the last 24 hours</div><div class="v" id="k-u">{up} of {n}</div><div class="s mu">coins on this list</div></div>
  <div class="kpi"><div class="l">Next date to watch</div><div class="v" id="k-d">{day(nx['d'])[:-5]}</div><div class="s mu" id="k-ds">{e(nx['t'])}</div></div>
 </div>
 <div class="panel ladder road">
  <div class="ph"><h2>The road back to the peak</h2><span class="hint">Closest first. Tap a coin to open its card</span></div>
  <p class="rkey"><span><i class="kd" aria-hidden="true"></i>Price today</span> <span><b>Left end</b> = $0</span> <span><b aria-hidden="true">👑</b><b class="vh">Crown</b> = all-time high</span></p>
  <div id="ladder" class="rungs">
{chr(10).join(rung(c) for c in near)}
  </div>
 </div>
</section>

<section id="coins">
 <div class="sh"><h2>The {n} coins</h2><p>Live price, 24h volume and chart, the way back to the peak, supply, and what to watch out for. The gold button copies the official contract address, the blue button opens the official website. Touch a chart to read the price on any day. Open a card for its tokenomics, what it earns, its strengths and its risks.</p></div>
 <div class="filters" id="filters" role="group" aria-label="Show coins by type" hidden>{btn('g', 'all', 'All %d' % n, True)}{''.join(btn('g', g, g) for g in groups)}<span class="hint" id="fcount" role="status"></span></div>
 <div class="tools" id="ctools" hidden>
  <label>Sort by <select id="sort"><option value="list">My order</option><option value="near">Closest to its peak</option><option value="far">Furthest from its peak</option><option value="cap">Biggest market cap</option><option value="d1">Best 24 hours</option><option value="d30">Best 30 days</option><option value="d365">Best 1 year</option></select></label>
  <div class="seg" id="allr" role="group" aria-label="Range for every chart"><span>All charts</span>{btn('r', '7', '7D', True)}{btn('r', '30', '30D')}{btn('r', '365', '1Y')}{btn('r', 'max', 'Max')}</div>
  <button type="button" class="tall" id="openall" aria-pressed="false">Open all details</button>
 </div>
 <div class="cards" id="cards">
{chr(10).join(card(c) for c in coins)}
 </div>
</section>

<section id="compare" class="panel">
 <div class="ph"><h2>Compare all {n}</h2><span class="hint">Tap a column to sort by it</span></div>
 <div class="seg" id="cmpv" role="group" aria-label="What to compare" style="margin-bottom:14px" hidden>{btn('v', 'perf', 'Performance', True)}{btn('v', 'sup', 'Supply')}{btn('v', 'val', 'Earnings')}</div>
{table('perf', 'How the price has moved. Live from CoinGecko.', ['24h', '7 days', '30 days', '1 year'], r_perf, coins)}
{table('sup', 'How much of each coin is already out there, and the next dated unlock. A low number means many coins are still to come.', ['Circulating', 'Max supply', 'Next unlock'], r_sup, coins)}
{table('val', 'Yearly pace of the fees or revenue shown on each card, and whether the coin is bought back or burned. Fees and revenue are measured differently from project to project, so open the card before comparing two coins.', ['A year', 'Buyback', 'Burn'], r_val, coins)}
</section>

<section id="size" class="panel">
 <div class="ph"><h2>Size check: back to the peak, 10x or 100x past it?</h2><span class="hint">Price x circulating supply today</span></div>
 <div class="filters" id="sizeb" role="group" aria-label="Price to check">{btn('m', '1', 'At its peak price', True)}{btn('m', '10', '10x past its peak')}{btn('m', '100', '100x past its peak')}</div>
 <p class="verdict" id="sizev">A price is only possible if the whole coin can grow to that size. Pick a target to see how big each coin would have to be.</p>
 <p class="key"><span><i></i>Bitcoin today: <b id="k-btc">{usd(REF['btc'])}</b></span><span><i class="g"></i>All the gold in the world: <b id="k-gold">{usd(REF['gold'])}</b></span><span><i class="d"></i>Bigger than Bitcoin today</span></p>
 <p class="hint">Each step to the right on the scale is a bigger size: from about $300 million to $1,000 trillion.</p>
 <div id="sizes"></div>
 <p class="note">These use the coins circulating today. New coins still being released make the sizes bigger. Gold: 224,200 tonnes above ground (World Gold Council, end of Q3 2026) at the live gold price.</p>
</section>

<section id="dates" class="panel">
 <div class="ph"><h2>Dates to watch</h2><span class="hint">Days left count down live. South African time</span></div>
 <div class="filters" id="dfil" role="group" aria-label="Show dates" hidden>{btn('k', 'all', 'All dates', True)}{btn('k', 'unlock', 'Unlocks')}{btn('k', 'project', 'Project news')}{btn('k', 'market', 'Whole market')}</div>
 <div class="dates" id="datelist">
{dates(ds)}
 </div>
 <button type="button" class="tall" id="moredates" style="margin-top:14px" hidden>Show all dates</button>
 <p class="note" id="nodates" hidden>No dates of this kind right now.</p>
</section>

<section id="picture" class="panel math">
 <div class="ph"><h2>Why the old peak can be harder to reach</h2></div>
 <div class="mgrid wide">
  <div class="bus">{BUS}</div>
  <div>
   <p class="big">Same ticket price, more seats.</p>
   <p>Think of a bus. With 3 seats sold at R100 each, the bus takes in R300. Add seats until there are 12, and to charge R100 again you need R1,200 worth of passengers. The ticket costs the same, but the bus has to earn four times more.</p>
   <p>Coins work the same way. {bus_line(ena)} That is why this page shows the market cap at the peak price with today's supply, not only the price.</p>
   <p>One difference: a bus only adds seats in this picture, while a coin's supply can also shrink when coins are burned. Each card shows both.</p>
  </div>
 </div>
</section>

<section id="read" class="read">
 <h2>Please read.</h2>
 <p>This is my personal watchlist, shared for research and education. It is not financial advice, and it does not say that I hold these coins. Nobody can promise that any coin gets back to its all-time high. Prices move both ways, so only use money you can spare, take your time, and check each project yourself.</p>
 <p>The facts were checked on {ASOF}. Live prices, supply, ATH and ATL come from CoinGecko, the longer charts from Binance, DefiLlama and CoinGecko, and the Fear and Greed index from Alternative.me. They can be late or wrong. The stored facts are published as <a href="/accumulation-radar/coins.json">open data</a>.</p>
 <p>{official.NOTE}</p>
</section>

</main>

<footer class="foot">
 <p class="slogan">Let's Get This Crypto! 💪</p>
 <p>MTG 👑 | Your Digital Architect • <a href="https://musathegiant.com/">MusaTheGiant.com</a></p>
 <p class="links"><a href="/path-to-1/">Path to $1 Radar</a><a href="/quantum-resistant/">Quantum Resistant Coins</a><a href="/cryptostocks/">Crypto Stocks Radar</a><a href="/dashboard/">MTG TRIBE dashboard</a><a href="/">mtgtribe.com home</a></p>
 <p class="src">Prices: <a href="https://www.coingecko.com/" rel="nofollow">CoinGecko</a> · Mood: <a href="https://alternative.me/crypto/fear-and-greed-index/" rel="nofollow">Alternative.me</a></p>
</footer>

<script type="application/json" id="ar-data">{json.dumps(data, separators=(',', ':')).replace('<', chr(92) + 'u003c')}</script>
<script src="/accumulation-radar/ar.js?v={JS_V}"></script>
<script src="/assets/coins/official.js?v={official.V}" defer></script>
<script src="/assets/tribe/bottom-nav.js?v=1" defer></script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(',', ':'))}</script>
</body>
</html>
'''
    pub = {'page': URL, 'checked': ASOF, 'note': 'Research, not financial advice. Prices on the page are live from CoinGecko.', 'coins': [
        {k: v for k, v in c.items() if k not in ('unsure', 'snap', 'pk', 'bn', 'maxc', 'page', 'burnt')} for c in coins], 'market_dates': [x for x in ds if x['sym'] == 'Market']}
    js = json.dumps(pub, ensure_ascii=False, indent=1)
    for t, nme in ((page, 'index.html'), (js, 'coins.json'), (open(os.path.join(OUT, 'ar.js')).read(), 'ar.js'), (open(os.path.join(OUT, 'ar.css')).read(), 'ar.css')):
        bad = re.search('.{30}[\u2013\u2014].{30}', t)
        if bad:
            sys.exit('dash in %s: %s' % (nme, bad.group(0)))
    open(os.path.join(OUT, 'index.html'), 'w').write(page)
    open(os.path.join(OUT, 'coins.json'), 'w').write(js)
    print('built: %d coins, %d dates, %d KB' % (n, len(ds), len(page.encode()) // 1024))


def bus_line(c):
    """1.425 billion ENA were unlocked on 11 Apr 2024, the day of its ATH (DefiLlama's emissions data)"""
    return ("Take Ethena (ENA). When its price peaked in April 2024, about 1.4 billion ENA were circulating. Today there are %s. "
            "So to see its old peak price of %s again, the whole coin would have to be worth about %s, against about %s back then.") % (
        'about ' + count(c['circ']), usd(c['ath']), usd(c['ath'] * c['circ']), usd(c['ath'] * 1.425e9))


if __name__ == '__main__':
    build()
