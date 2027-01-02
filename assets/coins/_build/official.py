#!/usr/bin/env python3
"""The two safety buttons on every coin of mtgtribe.com: "Copy contract address" and "Official website" (MTG, 25 Dec 2026).

    python3 assets/coins/_build/official.py            writes ../official.js, ../official.css is by hand, ../official.json is the public record

coins.json is the record: per coin the chain, the address, the page where the PROJECT ITSELF prints it, an independent source, and the date.
Rules, because a wrong address costs people money:
  * an address goes in "contracts" only when the project's own page, docs, GitHub or code package prints it AND an independent source shows
    the same string, compared by a program. Found only on CoinGecko or an explorer = status "unconfirmed", no button, and the card says so.
  * never type an address. Carry it over by copy, then run this file: it checks lengths and the EIP-55 checksum.
  * a coin native to its own chain has status "native" and gets no copy button. A wrapped copy is never offered as the coin.
  * to add a coin: one entry in coins.json, run this file, then rebuild quantum-resistant and accumulation-radar. Path to $1, the stocks page and
    the dashboard read official.js (raise its ?v= there).
Python builders: from official import html. Pages built in JavaScript: MTGCoins.html(symbol, small).
"""
import html as H, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REC = json.load(open(os.path.join(HERE, 'coins.json'), encoding='utf-8'))
COINS = REC['coins']
V = 2  # ?v= for official.js and official.css
# coins shown by pages that build their cards in JavaScript: Path to $1 (picks and ruled out), stocks page, dashboard tiles
JS = ('NIGHT WAL FF KMNO BMT SPK SIGN KGEN LISTA CC HANDL SXT SOLV REZ TREE ME PLUME HYPER ZBT LAYER XPL NIL LA STRK SEI S ZK DRIFT TAIKO BABY SAHARA '
      'MOVE STABLE MON HUMA ATH ENA EDEL RAIN LINEA ETHFI MAGMA ORBIO STAR JUP PYTH BTC ETH SOL HYPE BNB AVAX ZEC XRP').split()
I = lambda d: '<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % d
COPY = I('<rect x="9" y="9" width="12" height="12" rx="2.5"/><path d="M5 15H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v1"/>')
GLOBE = I('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.5 3.8 5.6 3.8 9s-1.2 6.5-3.8 9c-2.6-2.5-3.8-5.6-3.8-9S9.4 5.500 12 3z"/>')
COIN = I('<circle cx="12" cy="12" r="9"/><path d="M8 12.500l2.700 2.700L16 9.500"/>')
WARN = I('<path d="M12 3.500 2.500 20h19z"/><path d="M12 10v4.500M12 17.300v.1"/>')
E = lambda s: H.escape(str(s), quote=True)


def keccak(data):
    """Keccak-256, for the EIP-55 checksum (Python has only the later SHA3 variant)"""
    M = (1 << 64) - 1
    rot = lambda x, n: ((x << n) | (x >> (64 - n))) & M if n else x
    rc, r = [], 1
    for _ in range(24):
        c = 0
        for j in range(7):
            if r & 1:
                c ^= 1 << ((1 << j) - 1)
            r = (r << 1) ^ (0x171 if r & 0x80 else 0)
        rc.append(c)
    A = [[0] * 5 for _ in range(5)]
    data = bytearray(data) + b'\x01'
    data += b'\0' * (-len(data) % 136)
    data[-1] |= 0x80
    for o in range(0, len(data), 136):
        for i in range(17):
            A[i % 5][i // 5] ^= int.from_bytes(data[o + 8 * i:o + 8 * i + 8], 'little')
        for c in rc:
            C = [A[x][0] ^ A[x][1] ^ A[x][2] ^ A[x][3] ^ A[x][4] for x in range(5)]
            for x in range(5):
                d = C[x - 1] ^ rot(C[(x + 1) % 5], 1)
                for y in range(5):
                    A[x][y] ^= d
            x, y, cur = 1, 0, A[1][0]
            for t in range(24):
                x, y = y, (2 * x + 3 * y) % 5
                cur, A[x][y] = A[x][y], rot(cur, (t + 1) * (t + 2) // 2 % 64)
            for y in range(5):
                T = [A[x][y] for x in range(5)]
                for x in range(5):
                    A[x][y] = T[x] ^ (~T[(x + 1) % 5] & T[(x + 2) % 5])
            A[0][0] ^= c
    return b''.join(A[i % 5][i // 5].to_bytes(8, 'little') for i in range(4)).hex()


assert keccak(b'') == 'c5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470'


def checksum(a):
    h = keccak(a[2:].lower().encode())
    return '0x' + ''.join(c.upper() if int(h[i], 16) > 7 else c for i, c in enumerate(a[2:].lower()))


def check(sym, x):
    a, ch = x['address'], x['chain']
    assert a == a.strip() and not re.search(r'\s|\.\.\.|\u2026', a), (sym, a)
    if re.fullmatch(r'0x[0-9a-fA-F]{40}', a):
        assert checksum(a) == a, (sym, ch, 'checksum', a, checksum(a))
    elif ch == 'Solana':
        B = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'
        n = 0
        for c in a:
            n = n * 58 + B.index(c)
        assert 31 <= (n.bit_length() + 7) // 8 <= 32, (sym, a)
    else:
        pat = {'Sui': r'0x[0-9a-f]{64}::\w+::\w+', 'Aptos': r'0x[0-9a-f]{64}', 'Starknet': r'0x[0-9a-f]{64}', 'Cardano': r'[0-9a-f]{56}[0-9a-f]+', 'Hedera': r'0\.0\.\d+'}[ch]
        assert re.fullmatch(pat, a), (sym, ch, a)
    assert x['official_source'].startswith('http') and x['independent_source'].startswith('http'), sym


def short(a):
    return a if len(a) < 16 else a[:6] + '...' + a[-6:]


def copy_btn(sym, x, first):
    ch = x['chain']
    what = 'token ID' if ch == 'Hedera' else 'contract address'
    lab = 'Copy %s' % what if first else ch
    sub = '%s · %s' % (ch, short(x['address'])) if first else short(x['address'])
    return '<button type="button" class="of-c" data-addr="%s" data-sym="%s" data-chain="%s" title="%s" aria-label="Copy the official %s %s on %s">%s<span><b>%s</b><small>%s</small></span></button>' % (
        E(x['address']), E(sym), E(ch), E(x['address']), E(sym), what, E(ch), COPY, E(lab), E(sub))


def box(kind, t, s):
    return '<div class="of-n%s">%s<span><b>%s</b><small>%s</small></span></div>' % (' w' if kind == 'warn' else '', WARN if kind == 'warn' else COIN, E(t), E(s))


def host(u):
    return re.sub(r'^www\.', '', re.sub(r'^https?://([^/]+).*$', r'\1', u))


def html(key, small=False):
    """the two buttons for one coin. A KeyError here means a coin was added to a page without a verified record: add it to coins.json"""
    c = COINS[key]
    sym = {'QTC-SQ': 'QTC', 'BTQ-BQ': 'Bitcoin Quantum', 'BTCH': 'Bitcoin.ℏ'}.get(key, key)
    cs = [] if c.get('say') else c['contracts']
    more = cs
    if c.get('say'):
        left = box(*c['say'])
    elif c['status'] == 'token':
        left, more = copy_btn(sym, cs[0], True), cs[1:]
    elif c['status'] == 'native':
        left = box('none', 'No contract address', 'Native coin of its own blockchain')
    else:
        left = box('warn', 'Contract address not confirmed', 'No page of the project itself shows it')
    if c['website']:
        right = '<a class="of-w" href="%s" target="_blank" rel="noopener noreferrer" aria-label="Open the official website of %s in a new tab">%s<span><b>Official website</b><small>%s ↗</small></span></a>' % (
            E(c['website']), E(c['name']), GLOBE, E(host(c['website'])))
    else:
        right = '<p class="of-x">%s</p>' % E(c['no_site'])
    h = '<div class="offi%s">%s%s' % (' sm' if small else '', left, right)
    if more:
        t = 'Official version on Ethereum' if c['status'] == 'native' and len(more) == 1 else 'Official versions on other chains' if c['status'] == 'native' else 'Also official on %d more %s' % (len(more), 'chain' if len(more) == 1 else 'chains')
        h += '<details class="of-m"><summary>%s</summary><div>%s</div></details>' % (t, ''.join(copy_btn(sym, x, False) for x in more))
    return h + '</div>'


NOTE = ('Contract addresses and official websites were checked on 25 December 2026. An address gets a copy button only when the project itself publishes it and an independent source shows the same one. '
        'Before you buy, paste it and compare the first and last characters, and make sure you are on the chain named on the button. Never send coins to a contract address. '
        'The sources are published as <a href="/assets/coins/official.json">open data</a>.')

RUN = r"""
/* copy: the exact address in data-addr goes to the clipboard, then the button says so and shows the whole address */
(function () {
 var d = document, live;
 function old(t) { var x = d.createElement('textarea'); x.value = t; x.setAttribute('readonly', ''); x.style.cssText = 'position:fixed;top:0;left:0;opacity:0;font-size:16px'; d.body.appendChild(x); x.select(); x.setSelectionRange(0, t.length); var ok = false; try { ok = d.execCommand('copy'); } catch (e) { ok = false; } x.remove(); return ok; }
 function put(t) { return navigator.clipboard && window.isSecureContext ? navigator.clipboard.writeText(t).then(function () { return true; }, function () { return old(t); }) : Promise.resolve(old(t)); }
 function say(t) { if (!live) { live = d.createElement('div'); live.className = 'of-t'; live.setAttribute('role', 'status'); d.body.appendChild(live); } live.textContent = ''; setTimeout(function () { live.textContent = ''; t.forEach(function (x, i) { var e = d.createElement(i ? 'span' : 'b'); e.textContent = x; live.appendChild(e); }); live.classList.add('on'); }, 30); clearTimeout(say.t); say.t = setTimeout(function () { live.classList.remove('on'); }, 7000); }
 d.addEventListener('click', function (e) {
  var b = e.target.closest && e.target.closest('button.of-c'); if (!b) return;
  var a = b.getAttribute('data-addr'), who = b.getAttribute('data-sym') + ' on ' + b.getAttribute('data-chain');
  put(a).then(function (ok) {
   if (!ok) { say(['Your browser blocked the copy. Press and hold to copy it: ' + who, a]); return; }
   say(['Copied: ' + who, a]);
   b.classList.add('ok'); var t = b.querySelector('b'); if (!b._t) b._t = t.textContent; t.textContent = 'Copied ✓';
   clearTimeout(b._o); b._o = setTimeout(function () { b.classList.remove('ok'); t.textContent = b._t; }, 2500);
  });
 });
})();
"""


def build():
    seen = {}
    for k, c in COINS.items():
        assert c['status'] in ('token', 'native', 'none', 'unconfirmed'), k
        assert c['status'] != 'token' or c['contracts'] or c.get('say'), k
        assert c['status'] in ('token', 'native') or not c['contracts'], k
        assert c['website'] is None and c['no_site'] or re.fullmatch(r'https://[a-z0-9.-]+\.[a-z]{2,}(/[\w./-]*)?', c['website']), (k, c['website'])
        for x in c['contracts']:
            check(k, x)
            o = seen.setdefault(x['address'].lower(), k)
            assert o == k, ('one address on two coins', o, k)
    m = {k: [html(k), html(k, True)] for k in JS}
    js = ('/* The official contract address and website of each coin. GENERATED by assets/coins/_build/official.py from coins.json: never edit an address here. */\n'
          'window.MTGCoins = { c: ' + json.dumps(m, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
          + ', html: function (s, small) { var x = this.c[s]; return x ? x[small ? 1 : 0] : \'\'; } };' + RUN)
    pub = {'about': 'Official contract addresses and websites of the coins on mtgtribe.com. An address is listed only when the project itself publishes it and an independent source shows the same string. Research, not advice.',
           'updated': REC['updated'], 'coins': {k: {q: c[q] for q in ('name', 'status', 'website', 'site_sources', 'checked') if q in c} | ({'contracts': c['contracts']} if c['contracts'] and not (c.get('say') or [''])[0] == 'warn' else {}) | ({'note': ': '.join(c['say'][1:])} if c.get('say') else {}) for k, c in COINS.items()}}
    pj = json.dumps(pub, indent=1, ensure_ascii=False)
    for t in (js, pj):
        assert not re.search('[\u2013\u2014]', t), 'dash'
    root = os.path.dirname(HERE)
    open(os.path.join(root, 'official.js'), 'w', encoding='utf-8').write(js)
    open(os.path.join(root, 'official.json'), 'w', encoding='utf-8').write(pj + '\n')
    b = [k for k, c in COINS.items() if c['contracts'] and not c.get('say')]
    print(len(COINS), 'records,', len(b), 'coins with a copy button,', sum(len(COINS[k]['contracts']) for k in b), 'addresses,', sum(1 for c in COINS.values() if c['website']), 'websites; js', len(js) // 1024, 'KB')


if __name__ == '__main__':
    build()
