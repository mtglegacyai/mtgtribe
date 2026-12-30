#!/usr/bin/env python3
"""Builds mtgtribe.com/quantum-resistant/ (index.html and quantum.json) from data.py.

    python3 quantum-resistant/_build/build.py

The page is written out in full, so it reads without JavaScript. qr.js only adds live prices, the filter and the tab
highlight.
Look, order and behaviour follow Path to $1 Radar (MTG, 22 Dec 2026: "look, behave, and be arranged like this one"): its
stylesheet /path-to-1/p1.css is loaded first and qr.css only adds what that page does not have. No em or en dashes anywhere (the build stops if one slips in).
"""
import html, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import data as D  # noqa: E402
sys.path.insert(0, os.path.join(HERE, '..', '..', 'assets', 'coins', '_build'))
import official  # noqa: E402  the two safety buttons on every coin

OUT = os.path.dirname(HERE)
URL = 'https://mtgtribe.com/quantum-resistant/'
CSS_V, JS_V, OG_V = 4, 4, 2
P1_CSS_V = 13  # the page wears Path to $1 Radar's own stylesheet, so the two always look the same

# CoinGecko page name -> the id its price API uses, where the two differ
API_ID = {'avalanche': 'avalanche-2', 'bnb': 'binancecoin', 'hedera': 'hedera-hashgraph', 'toncoin': 'the-open-network',
          'sei': 'sei-network', 'injective': 'injective-protocol', 'near': 'near', 'midnight-3': 'midnight-3', 'naoris-protocol': 'naoris'}


def e(s):
    return html.escape(str(s), quote=True)


def cg_link(page):
    return 'https://www.coingecko.com/en/coins/' + page


def live_attrs(page, syms, p):
    """data attributes qr.js uses to swap in a live price; nothing when the coin has no CoinGecko page or price"""
    if not page or p is None:
        return ''
    return ' data-cg="%s" data-sym="%s" data-p="%s"' % (e(API_ID.get(page, page)), e('|'.join(syms)), repr(float(p)))


def vol(sym, page, p=None, card=False, syms=None):
    """24h volume: a dated figure that qr.js replaces with the live one, or the reason there is none"""
    cid = API_ID.get(page, page) if page else D.VOL_ID.get(sym)
    if sym in D.VOL_NOTE or cid not in D.VOL:
        note = D.VOL_NOTE[sym]  # a KeyError here means a coin was added without a volume or a reason
        return '<span class="vol"><small class="mu">%s</small></span>' % e(note)
    v = D.VOL[cid]
    txt = 'No recent trades' if v == 0 else 'under $1' if v < 1 else money(v)
    return '<span class="vol" data-vcg="%s" data-vsym="%s"%s>%s<small class="mu ext-s">%s</small></span>' % (
        e(cid), e('|'.join(syms or [sym])), ' data-vp="%r"' % float(p) if p else '', txt, D.VOL_ON.get(cid, D.VOL_DAY))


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


def amount(txt):
    """first number with K, M, B, T or trillion in a text, else None"""
    m = re.search(r'([\d][\d,]*\.?\d*)\s*(trillion|[KMBT]\b)?', txt or '')
    if not m:
        return None
    return float(m.group(1).replace(',', '')) * {'K': 1e3, 'M': 1e6, 'B': 1e9, 'T': 1e12, 'trillion': 1e12, None: 1}[m.group(2)]


def m_(txt):
    """escape a text and wrap every $ amount, so qr.js can show it in rand"""
    def sub(m):
        return '<span data-usd="%r">%s</span>' % (amount(m.group(0)[1:]), m.group(0))
    return re.sub(r'\$\d[\d,]*(?:\.\d+)?[KMBT]?\b', sub, e(txt))


def money(v):
    for lim, div, suf in ((1e12, 1e12, 'T'), (1e9, 1e9, 'B'), (1e6, 1e6, 'M')):
        if v >= lim:
            return '$%.*f%s' % (2 if suf == 'T' else 1 if v < 1e11 else 0, v / div, suf)
    return '$' + format(round(v), ',')


def usd(v, cls=''):
    return '<span%s data-usd="%r">%s</span>' % (' class="%s"' % cls if cls else '', float(v), money(v))


def count(n):
    if n >= 1e12:
        return '%g trillion' % round(n / 1e12, 2)
    if n >= 999.5e6:
        return '%.*f billion' % (0 if n >= 1e11 else 1, n / 1e9)
    if n >= 1e6:
        return '%.*f million' % (0 if n >= 1e8 else 1, n / 1e6)
    return format(round(n), ',')


def fmt_x(p):
    x = 1 / p
    if x >= 1e6:
        return '%.1fM' % (x / 1e6)
    return format(round(x), ',') if x >= 10 else '%.1f' % x


def need(p):
    if p >= 1:
        return '<div class="need"><div class="n">$1+</div><p>Already <b>above $1</b> today.</p></div>'
    return '<div class="need"><div class="n">%sx</div><p>The price would need to grow about <b>%s times</b> to reach $1.</p></div>' % (fmt_x(p), fmt_x(p).replace('M', ' million'))


def ext_tile(kind, txt):
    """ATH or ATL tile. The research value stays until a live one arrives; a second source that disagrees stays visible"""
    lab = {'ath': 'ATH - All-time high', 'atl': 'ATL - All-time low'}[kind]
    m = re.match(r'(about )?(\$[\d.,]+)\s*(?:\(([^)]*)\))?(.*)$', txt)
    if not m:
        return '<div class="stat ext"><div class="l">%s</div><div class="v"><small class="mu">%s</small></div></div>' % (lab, e(txt))
    ab, val, date, rest = m.groups()
    date, alt = date or '', ''
    if 'CoinGecko shows' in rest:
        src = 'CoinCodex' if 'CoinCodex' in date else 'CoinMarketCap'
        alt = ' data-alt="%s shows %s (%s)"' % (src, e(val), e(re.sub(r', (CMC|CoinCodex)$', '', date)))
    return '<div class="stat ext" data-x="%s"%s><div class="l">%s</div><div class="v">%s%s<small class="mu ext-s">%s%s</small></div></div>' % (
        kind, alt, lab, ab or '', m_(val), e(date), m_(rest))


PILL = {'yes': ('y', 'Yes'), 'no': ('n', 'No'), 'unknown': ('n', 'Unclear'), 'proposed': ('p', 'Proposed'), 'one-off': ('p', 'One-off')}


def burn_status(c):
    t = c.get('burns') or D.NC
    k = {'XLM': 'one-off', 'ARC': 'proposed', 'VERONA': 'unknown'}.get(c['sym']) or (
        'unknown' if t == D.NC else 'no' if re.match(r'(None|No)\b', t) else 'yes')
    note = '' if t in (D.NC, 'None') else ' ' + e(t)
    return pill(*PILL[k]) + note


def rows_dl(rows):
    return '<dl>' + ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (e(k), v) for k, v in rows if v) + '</dl>'


def blk(title, items, risk=False):
    return '<div class="blk%s"><h4>%s</h4><ul>%s</ul></div>' % (' r' if risk else '', e(title), ''.join('<li>%s</li>' % e(i) for i in items))


def logo(sym):
    return '<span class="logo" aria-hidden="true">%s</span>' % e(sym[0])


def card(c):
    """one coin, part by part in the order of a Path to $1 card, plus the quantum panel"""
    grp, sym, p = c['group'], c['sym'], c.get('p')
    syms = [sym] + [c[k] for k in ('api_sym', 'livesym') if c.get(k)]
    wrap = bool(c.get('livesym'))
    live = live_attrs(c.get('live', c.get('cg')), syms, p)
    status = {'verified': ('y', 'By default, independently supported'), 'own': ('p', "By default, on the project's own word")}.get(grp, ('p', 'Opt-in or partial'))
    nomax = c.get('fixed') is False
    cap = c.get('cap')
    circ = amount(c['circ']) if re.match(r'(About )?\d', c['circ']) else None
    size = cap or (circ if nomax else None)
    h = ['<article class="card" id="c-%s" aria-labelledby="h-%s" data-group="%s" data-fixed="%d" data-newer="%d" data-fit="%d"%s%s%s>' % (
        e(sym.lower()), e(sym), 'optin' if grp == 'optin' else 'default', c.get('fixed') is True, c.get('newer') is True, fits(c),
        ' data-wrap="1"' if wrap else '', ' data-cap="%r"' % float(cap) if cap else ' data-nomax="1"' if nomax else '', live)]
    h.append('<div class="ct">%s<div><h3 id="h-%s">%s <span class="mu tk">%s</span></h3><div class="tag">%s</div></div><span class="rank" hidden></span></div>' % (
        logo(sym), e(sym), e(c['name']), e(sym), e(c['tag'])))
    if p is not None:
        price = m_(re.match(r'(about )?\$[\d.,]*\d', c['ptxt']).group(0))
        when = re.search(r'\((\d+ (?:Oct|Nov|Dec))', c['ptxt'])
        h.append('<div class="pricerow"><div class="price%s">%s</div><div class="chips"><span class="chip c24" hidden></span><span class="chip c7" hidden></span></div></div>' % (' long' if len(re.sub('<[^>]+>', '', price)) > 10 else '', price))
        h.append('<p class="pnote">%sResearch price, %s</p>' % ('Wrapper WQBT. ' if wrap else '', when.group(1) + ' 2026' if when else '18 to 21 Dec 2026'))
        h.append('<div class="sparkbox"></div>')
    else:
        h.append('<div class="pricerow"><div class="price">No price yet</div></div><p class="pnote">The token is not public</p>')
    h.append(official.html(sym))
    h.append('<p class="rules">%s%s</p>' % (pill(*status), rule_pills(c)))
    h.append('<p class="warn">%s</p>' % e('Watch out: ' + c['caveat'] if grp != 'optin' else 'Still classical: ' + c['classical']))
    if p is not None:
        h.append(need(p))
    st = '<div class="stat"><div class="l">Market cap%s</div><div class="v mc">%s</div></div>' % (' (wrapper)' if wrap else '', m_(c['mcap'].replace(' (wrapper)', '')))
    st += '<div class="stat volc"><div class="l">24h volume%s</div><div class="v">%s</div></div>' % (' (wrapper)' if wrap else '', vol(sym, c.get('live', c.get('cg')), p, syms=syms))
    if size and p is not None:
        if p >= 1:
            lab, val = ('Value of today\'s supply' if nomax else 'FDV today'), usd(size * p, 'fdv')
        else:
            lab, val = ("Market cap at $1 (today's supply)" if nomax else 'FDV at $1'), usd(size, 'at1')
    else:
        lab, val = 'FDV at $1', 'Not known'
    st += '<div class="stat full"><div class="l">%s</div><div class="v">%s</div></div>' % (e(lab), val)
    st += ext_tile('ath', c['ath']) + ext_tile('atl', c['atl'])
    if cap:
        w = min(100, circ / cap * 100) if circ else 0
        st += '<div class="stat full"><div class="l">Max supply</div><div class="v">%s</div><div class="supbar" aria-hidden="true"><i style="width:%.0f%%"></i></div><small class="mu out">%s</small></div>' % (
            count(cap), w, count(circ) + ' circulating supply' if circ else 'Circulating supply: ' + e(c['circ'][0].lower() + c['circ'][1:]))
    elif nomax:
        st += '<div class="stat full"><div class="l">No max supply (unlimited supply). Circulating supply today</div><div class="v cs">%s</div></div>' % (count(circ) if circ else e(c['circ']))
    else:
        st += '<div class="stat full"><div class="l">Max supply</div><div class="v">%s</div></div>' % e(c['maxs'])
    h.append('<div class="stats">%s</div>' % st)
    if size and p is not None and p < 1:
        h.append('<p class="vs" data-size="%r">%s</p>' % (float(size), vs_xrp(c['name'], size)))
    # quantum panel, then tokenomics
    if grp != 'optin':
        q = [('Signature scheme', e(c['scheme'])), ('Live since', e(c['since'])), ('Confirmed by', e(c['confirm']))]
    else:
        q = [('What is live', e(c['live_what'])), ('Live since', e(c['since'])), ('Good to know', e(c.get('note', '')))]
    h.append('<div class="tok"><h4>Quantum protection</h4>%s</div>' % rows_dl(q))
    if grp != 'optin' and c.get('note'):
        sys.exit('note on a default coin has no place on the card: ' + sym)
    t = [('Max supply', '<b class="dn">No max supply (unlimited supply)</b>' if c['maxs'].startswith('No maximum supply (') else e(c['maxs'])),
         ('Circulating supply', e(c['circ'])), ('Launch', e(c['launch'])), ('Inflation / emissions', e(c.get('emission') or D.NC)),
         ('Buyback and burn', burn_status(c)), ('Vesting and unlocks', e(c.get('unlock') or D.NC)),
         ('Where it trades', e(c.get('trades', '')))]
    if c.get('links'):
        t.append(('Official links', ', '.join('<a href="%s" rel="nofollow noopener" target="_blank">%s</a>' % (e(u), e(n)) for n, u in c['links'])))
    h.append('<div class="tok"><h4>Tokenomics</h4>%s<p class="tsrc">Checked %s. <a href="#read">Sources</a></p></div>' % (rows_dl(t), e(c.get('checked', '20 to 21 Dec 2026'))))
    h.append(blk('What could lift it', c['lift']) + blk('What could hold it back', c['hold'], True))
    if c.get('cg'):
        h.append('<a class="more" href="%s" rel="nofollow noopener" target="_blank">See %s on CoinGecko</a>' % (cg_link(c['cg']), e(sym)))
    h.append('</article>')
    return '\n'.join(h)


XRP_MC = 0.7679 * 63.75e9   # research figures (D.TESTNET), replaced live
SOL_MC = 59.20 * 595.9e6


def vs_xrp(name, size):
    r = size / XRP_MC
    return "At $1, %s would have <b>%s</b> of XRP's market cap today." % (
        e(name), 'about ' + format(round(r), ',') + ' times' if r >= 100 else 'about %.1f times' % r if r >= .95 else 'less than 1%' if r < .01 else 'about %d%%' % round(r * 100))


def sym_of(name):
    m = re.search(r'\(([A-Z0-9]+)', name)
    return m.group(1) if m else (name if name.isupper() else '')


OKEY = {'Qubitcoin (QTC, Superquantum)': 'QTC-SQ', 'Bitcoin.ℏ': 'BTCH', 'Quantova': 'QUANTOVA', 'Quranium (QRN)': 'QRN', 'Bitcoin Quantum': 'BTQ-BQ',
        'QMS Network': 'QMS', 'QDay': 'QDAY', 'Quip Network': 'QUIP', 'QRL 2.0': 'QRL'}


def okey(name):
    """the coin's key in assets/coins/_build/coins.json"""
    return OKEY.get(name) or sym_of(name)


def name_cell(name, page):
    if page:
        return '<b><a href="%s" rel="nofollow noopener" target="_blank">%s</a></b>' % (cg_link(page), e(name))
    return '<b>%s</b>' % e(name)


HEAD = '<div class="tw"><table class="tbl" id="%s"><thead><tr><th scope="col">Coin</th><th scope="col">Price</th><th scope="col">24h volume</th><th scope="col">Max supply</th><th scope="col">FDV at $1</th><th scope="col">Needs</th></tr></thead><tbody>'


def row_vol(page, name, p=None):
    return vol(sym_of(name) or name, page, p)


def coin_row(name, page, why, price, maxs, details=''):
    """one row in the shape of Path to $1's Ruled out table"""
    p = amount(price[1:]) if price.startswith('$') else None
    nomax = 'no maximum' in maxs.lower()
    cap = None if nomax else amount(maxs) if re.match(r'\d', maxs) else None
    m = re.search(r'([\d.]+[MBT])(?: to [\d.]+[MBT])? circulating', details + ' ' + why)
    size = cap or (amount(m.group(1)) if nomax and m else None)
    if p is None:
        fdv, nd = (usd(size) if size else 'Not known'), 'No price'
    elif p >= 1:
        fdv, nd = 'Not needed', '<span class="ok1">Above $1</span>'
    else:
        fdv = usd(size) + ('<small> at today\'s supply</small>' if nomax else '') if size else 'Not known'
        nd = '<span class="xx">%sx</span>' % fmt_x(p)
    det = ''
    if details:
        mm = re.match(r'ATH (.+?); ATL (.+?)(?:; (.+))?$', details.split('||')[0])
        tiles, extra = '', ''
        if mm:
            tiles = '<div class="stats">%s%s</div>' % (ext_tile('ath', mm.group(1)), ext_tile('atl', mm.group(2)))
            extra = mm.group(3) or ''
        det = '<details class="tokd"><summary>Tokenomics, ATH and ATL</summary>%s<div class="tok"><h4>Tokenomics</h4>%s<p class="tsrc">Checked 20 to 21 Dec 2026. <a href="#read">Sources</a></p></div></details>' % (
            tiles, rows_dl([('Max supply', e(maxs)), ('Supply and notes', e(details.split('||')[1])), ('Also', m_(extra))]))
    la = live_attrs(page, [sym_of(name)], p)
    nm = re.sub(r' \(([A-Z0-9]+)\)$', r' <span class="mu">\1</span>', e(name))
    return '<tr%s><td data-l="Coin"><b>%s</b><small>%s</small>%s%s</td><td data-l="Price"><span><span class="lp">%s</span> <span class="lc"></span></span></td><td data-l="24h volume">%s</td><td data-l="Max supply"><span>%s</span></td><td data-l="FDV at $1"><span>%s</span></td><td data-l="Needs">%s</td></tr>' % (
        la, nm, e(why), official.html(okey(name), True), det, m_(price), 'QTC' in name and row_vol('qubitcoin-2', name, p) or row_vol(page, name, p), '<span class="dn">No max supply</span>' if maxs.lower().startswith('no maximum') else e(maxs), fdv, nd)


def plan_table(rows, tid):
    return HEAD % tid + '\n'.join(coin_row(n, pg, plan, pr, mx, ath + '||' + notes) for n, pg, plan, pr, ath, mx, notes in rows) + '</tbody></table></div>'


def claims_table():
    return HEAD % 't-claims' + '\n'.join(coin_row(n, None, why, pr, mx) for n, pr, mx, why in D.CLAIMS) + '</tbody></table></div>'


def simple_table(head, rows, tid, buttons=False):
    h = ['<div class="tw"><table class="tbl" id="%s"><thead><tr>%s</tr></thead><tbody>' % (tid, ''.join('<th scope="col">%s</th>' % e(x) for x in head))]
    for r in rows:
        cells = ['<td><b>%s</b>%s</td>' % (e(r[0]), official.html(okey(r[0]), True) if buttons else '')] + ['<td data-l="%s">%s</td>' % (e(head[i]), r[i] if isinstance(r[i], Raw) else e(r[i])) for i in range(1, len(r))]
        h.append('<tr>%s</tr>' % ''.join(cells))
    h.append('</tbody></table></div>')
    return '\n'.join(h)


class Raw(str):
    pass


def pos(p):
    return max(0.0, min(100.0, (math.log10(p) + 3) / 3 * 100))


def road():
    """the coins on the road to $1: something live, a fixed max supply, no meme origin and a price under $1, plus Canton
    Coin (no max supply), marked, exactly as on Path to $1 Radar"""
    r = [c for c in D.DEFAULT + D.OPTIN if c.get('p') and c['p'] < 1 and ((c.get('cap') and not c.get('meme')) or c['sym'] == 'CC')]
    return sorted(r, key=lambda c: -c['p'])


def ladder():
    h = []
    for c in road():
        p, w = c['p'], pos(c['p'])
        syms = [c['sym']] + [c[k] for k in ('api_sym', 'livesym') if c.get(k)]
        h.append('<div class="rung"%s data-name="%s"><div class="who">%s%s</div><div class="track" role="img" aria-label="%s needs %s times to reach $1"><div class="fill" style="width:%.1f%%"></div><div class="dot" style="left:%.1f%%"></div><span class="goal" aria-hidden="true">👑</span></div><div class="x"><span class="xv">%sx</span><small>to $1</small></div><div class="pr"><span class="lp">%s</span> today <span class="lc"></span></div></div>' % (
            live_attrs(c.get('live', c.get('cg')), syms, p) or ' data-p="%r"' % float(p), e(c['name']), logo(c['sym']), e(c['sym']), e(c['name']), fmt_x(p), w, w, fmt_x(p), m_('$' + ('%f' % p).rstrip('0'))))
    return '\n'.join(h)


def sizes():
    rows = [(c['name'], "market cap at $1, today's supply" if not c.get('cap') else 'FDV at $1', c.get('cap') or amount(c['circ']), '') for c in road()]
    rows += [('XRP today', 'market cap today', XRP_MC, 'ripple'), ('Solana today', 'market cap today', SOL_MC, 'solana')]
    mx = max(r[2] for r in rows)
    return '\n'.join('<div class="srow"%s><div class="nm">%s<small>%s</small></div><div class="sb%s"><i style="width:%.1f%%"></i>%s</div></div>' % (
        ' data-ref="%s"' % ref if ref else '', e(n), e(sub), ' ref' if ref else '', v / mx * 100, usd(v)) for n, sub, v, ref in rows)


def dates():
    h = []
    for d, sym, approx, t, s in D.DATES:
        y, mo, dd = d.split('-')
        h.append('<div class="date" data-d="%s" data-sym="%s"%s><div class="cal"><b>%s</b><span>%s</span></div><div><h3>%s</h3><p>%s</p><span class="left">%s%s</span></div></div>' % (
            d, sym, ' data-approx="1"' if approx else '', 'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()[int(mo) - 1],
            '~' if approx else int(dd), e(t), e(s), 'Around ' if approx else '', '%d %s %s' % (int(dd), 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[int(mo) - 1], y)))
    return '\n'.join(h)


LOCK = '<svg viewBox="0 0 64 64" width="56" height="56" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path class="sh" d="M20 28v-8a12 12 0 0 1 24 0v8"/><rect class="bd" x="12" y="28" width="40" height="28" rx="7"/><circle class="kh" cx="32" cy="40" r="4"/><path class="kh2" d="M32 44v6"/></svg>'

COUNTS = [
    ('coins', 'By default', len(D.DEFAULT), 'Every wallet and transaction uses post-quantum signatures. You do nothing', 'y'),
    ('coins', 'Opt-in or partial', len(D.OPTIN), 'The protection is on mainnet, but you must switch it on, or only part of the chain has it', 'p'),
    ('planned', 'Testnet only', len(D.TESTNET), 'Built and being tested, not on mainnet yet', 'n'),
    ('roadmap', 'Roadmap or proposal', len(D.ROADMAP_BIG) + len(D.ROADMAP_SMALL), 'A plan or a draft. Nothing you can use today', 'n'),
    ('claims', 'Claim not verified', len(D.CLAIMS), 'The project says it, but no algorithm, audit or tracker entry backs it', 'n'),
    ('notqr', 'Not quantum resistant', len(D.RULED_OUT), 'Tagged or named "quantum", but the coin signs with classical keys', 'r'),
]


def build():
    total = sum(c[2] for c in COUNTS)
    n_live = len(D.DEFAULT) + len(D.OPTIN)
    mx = max(c[2] for c in COUNTS)
    counts = '\n'.join(
        '<a class="srow cnt" href="#%s"%s><span class="nm">%s<small>%s</small></span><span class="sb %s"><i style="width:%.1f%%"></i><span>%d</span></span></a>' % (
            sid, {'By default': ' data-show="default"', 'Opt-in or partial': ' data-show="optin"'}.get(lab, ''), e(lab), e(desc), kind, n / mx * 100, n) for sid, lab, n, desc, kind in COUNTS)

    verified = [c for c in D.DEFAULT if c['group'] == 'verified']
    own = [c for c in D.DEFAULT if c['group'] == 'own']

    pg_of = {c['sym']: c for c in D.DEFAULT + D.OPTIN}
    pg_row = {sym_of(r[0]): r[1] for r in D.TESTNET + D.ROADMAP_BIG + D.ROADMAP_SMALL}

    def vol_of(n):
        s = sym_of(n)
        c = pg_of.get(s)
        return vol(s, c.get('live', c.get('cg')), c.get('p'), syms=[s] + [c[k] for k in ('api_sym', 'livesym') if c.get(k)]) if c else vol(s or n, pg_row.get(s))

    out_rows = [(n, why, Raw(vol_of(n))) for n, why in D.RULED_OUT]
    fit_rows = [(n, Raw(pill(k, s)), mx_, st, pr, Raw(vol_of(n)), catch) for n, k, s, mx_, st, pr, catch in D.FITS]
    watch_rows = [(n, Raw(pill(k, s)), pr, Raw(vol_of(n)), mx_) for n, k, s, pr, mx_ in D.WATCH]

    nc = ''.join('<li><b>%s:</b> %s</li>' % (e(a), e(b)) for a, b in D.NOT_CONFIRMED)
    src = ''.join('<li><b>%s:</b> %s</li>' % (e(g), ', '.join('<a href="%s" rel="nofollow noopener" target="_blank">%s</a>' % (e(u), e(t)) for t, u in links)) for g, links in D.SOURCES)
    notes = ''.join('<li><b>%s:</b> %s</li>' % (e(a), e(b)) for a, b in D.RULED_NOTES)
    nocoin = ''.join('<li><b>%s:</b> %s%s</li>' % (e(a), e(b), '' if a == 'QRL 2.0' else official.html(okey(a), True)) for a, b in D.NO_COIN)
    fails = ''.join('<li><b>%s:</b> %s</li>' % (e(a), e(b)) for a, b in D.FAILS)

    desc = (f'About 100 coins checked on 20 to 30 December 2026. {len(D.DEFAULT)} are quantum resistant by default, {len(D.OPTIN)} are opt-in or partial, and the rest are on testnet, '
            'on a roadmap or unverified. Signature scheme, live price, ATH, ATL, max supply, circulating supply and tokenomics for each. Research, not advice.')
    ogd = (f'{len(D.DEFAULT)} coins are quantum resistant by default, {len(D.OPTIN)} are opt-in or partial, and no top 100 coin protects its holders by default yet. '
           'Scheme, live price, ATH, ATL, max supply and tokenomics for each.')
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": URL + "#webpage", "url": URL, "name": "Quantum Resistant Coins Radar",
         "description": "Which cryptocurrencies are quantum resistant today, which are opt-in, and which only have a plan, with tokenomics for each.",
         "inLanguage": "en-ZA", "datePublished": "2026-12-21", "dateModified": "2026-12-30",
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
<link rel="stylesheet" href="/path-to-1/p1.css?v={P1_CSS_V}">
<link rel="stylesheet" href="/quantum-resistant/qr.css?v={CSS_V}">
<link rel="stylesheet" href="/assets/coins/official.css?v={official.V}">
<script>if(location.protocol==='http:'&&location.hostname==='mtgtribe.com')location.replace('https:'+location.href.slice(5));</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(',', ':'))}</script>
</head>
<body>
<a class="skip" href="#main">Skip to the dashboard</a>

<header class="bar">
 <a class="brand" href="https://mtgtribe.com/" aria-label="MTG TRIBE home"><img src="https://mtgtribe.com/mint/img/mtg-tribe-logo-96.webp" width="38" height="38" alt=""><span><b>Quantum <span class="wide">Coins </span>Radar</b><small>by MTG 👑 | Your Digital Architect</small></span></a>
 <div class="live" id="live"><i></i><span id="lt">Connecting</span></div>
 <div class="ccy" role="group" aria-label="Show values in"><button type="button" data-c="USD" aria-pressed="true">$ USD</button><button type="button" data-c="ZAR" aria-pressed="false">R ZAR</button></div>
 <button type="button" class="rf" id="rf" aria-label="Refresh prices now"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12a9 9 0 1 1-2.64-6.36"/><path d="M21 4v5h-5"/></svg></button>
</header>

<nav class="tabs" aria-label="Dashboard sections">
 <a href="#overview">Overview</a><a href="#coins">The {n_live} coins</a><a href="#size">Size check</a><a href="#dates">Dates</a><a href="#stand">All {total} coins</a><a href="#planned">Planned</a><a href="#out">Ruled out</a><a href="#rules">MTG's rules</a><a href="#picture">In one picture</a><a href="#read">Please read</a>
</nav>

<main id="main">

<section id="overview" class="hero">
 <div class="hero-copy">
  <p class="kick">Research: 20 to 30 Dec 2026 · Prices: live</p>
  <h1>Which coins are quantum resistant today?<br><span>And how far is each from $1?</span></h1>
  <p class="lede">About 100 coins checked, and {n_live} have quantum protection live on mainnet: {len(D.DEFAULT)} protect every holder by default, and {len(D.OPTIN)} have it as an opt-in or on part of the chain. Every coin shows its signature scheme and its tokenomics: max supply, circulating supply, burns, inflation and unlocks. Each bar starts at today's price and ends at $1. The number on the right is how many times the price would have to grow. Smaller is closer.</p>
 </div>
 <div class="kpis" id="kpis">
  <div class="kpi"><div class="l">Whole crypto market</div><div class="v" id="k-m">{usd(1.828e12)}</div><div class="s" id="k-ms"><span class="mu">research figure</span></div></div>
  <div class="kpi"><div class="l">Bitcoin</div><div class="v" id="k-b">{usd(45875.49)}</div><div class="s" id="k-bs"><span class="mu">research figure</span></div></div>
  <div class="kpi"><div class="l">Closest to $1</div><div class="v" id="k-c">{road()[0]['sym']} · {fmt_x(road()[0]['p'])}x</div><div class="s mu" id="k-cs">{e(road()[0]['name'])} at {m_(road()[0]['ptxt'])}</div></div>
  <div class="kpi"><div class="l">Next date to watch</div><div class="v" id="k-d">{e(D.DATES[0][1])}</div><div class="s mu" id="k-ds">{e(D.DATES[0][3].split(':')[0])}</div></div>
 </div>
 <div class="panel ladder" aria-label="Distance to $1 for each coin">
  <div class="ph"><h2>The road to $1</h2><span class="hint">Closest first</span></div>
  <p class="rkey"><span><i class="kd" aria-hidden="true"></i>Price today</span> <span><b>Left end</b> = $0.001</span> <span><b aria-hidden="true">👑</b><b class="vh">Crown</b> = $1</span> <span><b>Each line</b> = 10x more</span></p>
  <div id="ladder">
{ladder()}
  </div>
  <p class="note">These are the coins with quantum protection live, a fixed max supply and a price under $1. Canton Coin has no max supply (unlimited supply) and is here by MTG's own pick. For Qbit (QBT) the price is its wrapper, WQBT.</p>
 </div>
</section>

<section id="coins">
 <div class="sh"><h2>The {n_live} coins</h2><p>Live price and 24h volume, what is really protected, how big the coin would be at $1, what could lift it and what could hold it back. The gold button copies the official contract address, the blue button opens the official website.</p></div>
 <div class="filters" id="filters" role="group" aria-label="Choose which coins to show" hidden>
  <button type="button" data-f="default" aria-pressed="false">By default ({len(D.DEFAULT)})</button><button type="button" data-f="optin" aria-pressed="false">Opt-in or partial ({len(D.OPTIN)})</button><button type="button" data-f="all" aria-pressed="true">All {n_live}</button><button type="button" data-f="fixed" aria-pressed="false">Fixed max supply</button><button type="button" data-f="newer" aria-pressed="false">Newer coins</button><button type="button" data-f="fit" aria-pressed="false">Fits all three rules</button>
 </div>
 <p class="hint fc" id="fcount" aria-live="polite"></p>
 <div class="cards" id="cards">
{chr(10).join(card(c) for c in verified + own + D.OPTIN)}
 </div>
 <button type="button" class="tall next" id="nextset" hidden>Show the {len(D.OPTIN)} opt-in or partial coins</button>
</section>

<section id="size" class="panel">
 <div class="ph"><h2>Size check: how big at $1?</h2><span class="hint">Gold bars: each coin's FDV at $1. Grey bars: XRP and Solana market cap today, live</span></div>
 <div id="sizes">
{sizes()}
 </div>
 <p class="note" id="sizenote">Reading it: a coin does not have to be the biggest to reach $1, but it has to grow into a size like these. The smallest ones (Tidecoin, Neptune Cash, Mochimo, KelVPN) would need far less, but they trade on one or two small exchanges with very little volume.</p>
</section>

<section id="dates" class="panel">
 <div class="ph"><h2>Dates to watch</h2><span class="hint">Days left count down live</span></div>
 <div class="dates" id="datelist">
{dates()}
 </div>
</section>

<section id="stand" class="panel">
 <div class="ph"><h2>Where all {total} coins stand</h2><span class="hint">Tap a row to jump to its coins</span></div>
 {counts}
 <p class="note">No top 100 coin protects its holders by default yet: DefiLlama tracks 60 chains, and none has it as the mainnet default. The coins that do are small: QRL was about $110M in market cap at research time, and the other twelve were under $10M each. Six more projects have no coin trading yet. They are listed under Planned.</p>
</section>

<section id="planned" class="panel">
 <div class="ph"><h2>Planned</h2><span class="hint">Not on mainnet yet. Dates are the projects' own targets. Tap Tokenomics on any row for the details</span></div>
 <button type="button" class="tall opn" aria-pressed="false">Open all tokenomics</button>
 <h3 class="sub">Testnet: built and being tested</h3>
 {plan_table(D.TESTNET, 't-test')}
 <h3 class="sub" id="roadmap">Roadmap or proposal: large coins</h3>
 {plan_table(D.ROADMAP_BIG, 't-big')}
 <h3 class="sub">Roadmap or proposal: smaller coins</h3>
 {plan_table(D.ROADMAP_SMALL, 't-small')}
 <h3 class="sub">No coin trading yet</h3>
 <ul class="plain">{nocoin}</ul>
</section>

<section id="out" class="panel">
 <div class="ph"><h2>Ruled out</h2><span class="hint">The claim could not be verified, or the coin is not quantum resistant</span></div>
 <h3 class="sub" id="claims">Claim not verified: no named algorithm, audit or tracker entry was found to back it</h3>
 {claims_table()}
 <h3 class="sub" id="notqr">Tagged or named "quantum", but not quantum resistant</h3>
 {simple_table(['Coin', 'Why it is ruled out', '24h volume'], out_rows, 't-out', True)}
 <h3 class="sub">Easy to mix up</h3>
 <ul class="plain">{notes}</ul>
</section>

<section id="rules" class="panel">
 <div class="ph"><h2>MTG's three rules: which coins fit?</h2><span class="hint">The same rules as Path to $1 Radar</span></div>
 <div class="three">
  <div class="rule"><b>1. Fixed max supply</b><span>No maximum supply or unlimited supply means new coins keep being minted</span></div>
  <div class="rule"><b>2. Newer coin</b><span>Started trading after the April 2024 Bitcoin halving, so the 2028 halving will be its first</span></div>
  <div class="rule"><b>3. No meme coins</b><span>Including coins that began as one</span></div>
 </div>
 <p class="lead2">Only <b>Quantus (QTC)</b> meets all three rules with verified, by default protection. Eleven more meet the three rules with weaker, unverified or no protection yet.</p>
 {simple_table(['Coin', 'Quantum status', 'Max supply', 'Started', 'Price and distance to $1', '24h volume', 'The catch'], fit_rows, 't-fit')}
 <h3 class="sub">Coins that miss one rule</h3>
 <ul class="plain">{fails}</ul>
 <h3 class="sub">The Path to $1 coins</h3>
 {simple_table(['Coin', 'Quantum status', 'Price', '24h volume', 'Max supply'], watch_rows, 't-watch', True)}
 <p class="note">Canton Coin is the only one of the twelve on <a href="/path-to-1/">Path to $1 Radar</a> with post-quantum signatures on mainnet, opt-in since 19 December 2026. Live prices for these twelve are on that page.</p>
</section>

<section id="picture" class="panel">
 <div class="ph"><h2>Quantum resistance in one picture</h2><span class="hint">A wallet is a padlock that everybody can see</span></div>
 <div class="locks">
  <div class="lock old">{LOCK}<h3>Today's padlock</h3><p>Your public key is a padlock on show to the world. Your private key is the only key that opens it. No normal computer can work out the key by looking at the padlock. A strong enough quantum computer could. Most coins still use this padlock.</p></div>
  <div class="lock opt">{LOCK}<h3>New padlock, fitted by you</h3><p>Opt-in chains offer a new padlock built on maths that quantum computers are not known to break. But you have to fit it yourself: move to a new kind of account, wallet or key. Coins left on the old padlock stay as they were.</p></div>
  <div class="lock new">{LOCK}<h3>New padlock on every door</h3><p>By default chains give every wallet the new padlock from the start. That is the strongest label on this page. A wrapped or ERC-20 copy of such a coin does not count: it sits behind the old padlock of the chain it trades on.</p></div>
 </div>
 <p class="note"><b>Where the picture stops working:</b> nobody can pick the old padlock today. The largest key of this kind broken in public is 15 bits, and Bitcoin uses 256. The risk is about the coming years, and it is biggest for coins whose public keys are already visible on chain. The new padlocks have names you see on the coin cards: ML-DSA (Dilithium), SLH-DSA (SPHINCS+), Falcon and XMSS.</p>
</section>

<section id="read" class="read">
 <h2>Please read.</h2>
 <p>This page is research and education, not financial advice. A quantum resistant signature does not make a coin a good buy: most of the coins that are protected by default are very small, thinly traded and can fall a long way fast. The research was done on {D.RESEARCH}. Prices and supply came from CoinGecko, ATH and ATL dates from CoinMarketCap, and the quantum status from project docs, DefiLlama Quantum Readiness, the Blockchain Quantum Readiness Index (QR Index) and CertiK's post-quantum tracker. Live prices come from CoinGecko and can be late or wrong. When a live price is not available, the page shows the research price with its date. Projects ship upgrades fast, so check each one yourself before you act. The stored research is published as <a href="/quantum-resistant/quantum.json">open data</a>.</p>
 <p>{official.NOTE}</p>
 <details class="tokd"><summary>What could not be confirmed</summary><ul class="plain">{nc}</ul></details>
 <details class="tokd"><summary>Sources</summary><ul class="plain">{src}</ul></details>
</section>

</main>

<footer class="foot">
 <p class="slogan">Let's Get This Crypto! 💪</p>
 <p>MTG 👑 | Your Digital Architect • <a href="https://musathegiant.com/">MusaTheGiant.com</a></p>
 <p class="links"><a href="/accumulation-radar/">Accumulation Radar</a><a href="/path-to-1/">Coins: Path to $1</a><a href="/cryptostocks/">Crypto Stocks Radar</a><a href="/dashboard/">MTG TRIBE dashboard</a><a href="/">mtgtribe.com home</a></p>
 <p class="src">Prices: <a href="https://www.coingecko.com/" rel="nofollow">CoinGecko</a></p>
</footer>

<script src="/quantum-resistant/qr.js?v={JS_V}"></script>
<script src="/assets/coins/official.js?v={official.V}" defer></script>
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
            'maxs', 'fixed', 'circ', 'launch', 'newer', 'meme', 'emission', 'burns', 'unlock', 'trades', 'lift', 'hold', 'note', 'checked', 'links')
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
        'dates': rows(D.DATES, ('date', 'coin', 'approximate', 'title', 'detail')),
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
