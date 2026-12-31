#!/usr/bin/env python3
"""Builds mtgtribe.com/neuralbet/ (MTG, 26 Dec 2026: "My neuralbet website must be at mtgtribe.com/neuralbet this website is about neuralbet, not primarily
about prediction markets"): a tiny landing page, the dashboard with every page, fourteen Neural Bet pages (words in neural.py), four basics, the simulator and the
answers. The look (27 Dec 2026) comes from MTG's own recording of guide.neural-bet.com ("to look and feel like this website ... make it even hundred times better"): glass cards, a 3D robot,
one moving scene per page with its steps, a list of pages with progress, our own drawings throughout. Run: python3 neuralbet/_build/build.py
Rules: an independent guide, never dressed up as Neural Bet's own site; no referral or join link until there is outside proof (the build stops on one); every
number has a source and a date; both exchanges' fees are always counted; no dashes; calm words (inform, never frighten: topics.py). The facelift of 27 Dec 2026 (MTG's 31 minute
recording) set the frame: the top bar holds the name, Menu in the middle and WhatsApp at the right, on every screen; the landing page is the picture, one Dashboard button and the WhatsApp card; the footer
starts at the disclaimer; a page has Previous and Next, and no other button to the next page. The moving scenes: src/stage.js; the words beside them: topics.py; src/people.svg is the 100 people of the price page. One film is not ours, Neural Bet's own app walkthrough, shown at MTG's request (27 Dec 2026): VID in neural.py. Styles and
scripts are written in src/ and squeezed into ../nb.css, ../nb.js, ../stage.js, ../film.js: change them in src/ only. The measured gaps come from watch.json (watch.py reads the recording). Facts were checked on ASOF: check them again before changing it."""
import math, hashlib, html, json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import neural as N, dash as D, talk as TK, topics as T
REPO = os.path.dirname(OUT)
SITE, BASE, ASOF, ISO, UPD = 'https://mtgtribe.com', '/neuralbet/', '26 December 2026', '2026-12-31', '31 December 2026'   # ASOF: the facts were checked; UPD, ISO: the pages last changed
W = json.load(open(HERE + '/watch.json'))
esc = html.escape
fee = lambda r, p: r * p * (1 - p)
usd = lambda v: ('\u2212' if v <= -.005 else '') + f'${abs(v):,.2f}'
K, P5, P1 = .07, .05, .01
SRCD = HERE + '/src/'
def squeeze(f):
    """src/<f>, with our notes, becomes ../<f>, what the visitor downloads. A script goes through terser once; its result is kept by fingerprint in the temp folder."""
    t = open(SRCD + f, encoding='utf-8').read()
    if f.endswith('.css'): t = re.sub(r'\s*([{};])\s*', r'\1', re.sub(r'\s+', ' ', re.sub(r'/\*.*?\*/', '', t, flags=re.S))).strip()
    else:
        k = os.path.join(tempfile.gettempdir(), 'nb-min-' + hashlib.md5(t.encode()).hexdigest() + '.js')
        if not os.path.isfile(k): open(k, 'w').write(subprocess.run(['npx', '-y', 'terser@5', SRCD + f, '-c', '-m'], capture_output=True, text=True, check=True, timeout=240).stdout.strip())
        t = open(k).read(); assert len(t) > 1000
    open(os.path.join(OUT, f), 'w', encoding='utf-8').write(t)
for f in ('nb.css', 'nb.js', 'stage.js', 'film.js'): squeeze(f)
FACE = f'<span class="fcb"><img class="fcw" src="/parity/img/mtg-face-192.webp" width="72" height="72" alt="MTG" loading="lazy">{D.WA}</span>'
V = lambda f: hashlib.md5(open(os.path.join(OUT, f), 'rb').read()).hexdigest()[:8]

# ------------------------------------------------------------------ pages
STOPS, BASICS = N.STOPS, N.BASICS
LINES = {s[0]: s[-1] for s in STOPS + BASICS}
U = {k: BASE + s + '/' for k, s, *_ in STOPS}; U.update({k: f'{BASE}basics/{s}/' for k, s, *_ in BASICS}); U.update(rec=U['legit'] + '#records', tut=U['io'] + '#tutorial', nets=U['io'] + '#networks', home=BASE, guide=BASE + 'dashboard/', sim=BASE + 'simulator/', ans=BASE + 'answers/')
TOPICS = {  # Polymarket's fee rate (docs.polymarket.com/trading/fees); kw = Kalshi's rate for an order that waits (0.07 x 0.25 on the markets that charge it)
    'btc15': dict(n='Bitcoin, up or down in 5 or 15 minutes', p=P5, kw=0), 'crypto': dict(n='Other crypto questions', p=P1, kw=0), 'sports': dict(n='Sports', p=P5, kw=.0175),
    'elections': dict(n='Elections', p=P5, kw=0), 'econ': dict(n='The economy: rates and inflation', p=P1, kw=.0175), 'weather': dict(n='The weather', p=P1, kw=0),
    'culture': dict(n='Films, music and culture', p=P1, kw=0), 'finance': dict(n='Finance or tech', p=P5, kw=0), 'geo': dict(n='World events (geopolitics)', p=0, kw=0)}
PRESETS = [dict(t='btc15', y=48, n=49, l='Its guide\u2019s example'), dict(t='btc15', y=42, n=55, l='The video\u2019s example'), dict(t='btc15', y=46, n=49, l='A 5\u00a2 gap'), dict(t='btc15', y=52, n=50, l='No gap')]

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'
CHEV = '<svg class="arr" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>'
CALC = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="3" width="14" height="18" rx="2.5"/><path d="M8.5 7.5h7M8.5 12h.01M12 12h.01M15.5 12h.01M8.5 16.5h.01M12 16.5h.01M15.5 16.5h.01"/></svg>'
btn = lambda u, t, a='', i=ARROW: f'<a class="btn" href="{u}" {a}><span>{t}</span>{i}</a>'
alt = lambda u, t, a='': f'<a class="alt" href="{u}" {a}>{t}</a>'

def dbar(y, n, fy, fn, ky='Kalshi', kn='Polymarket', rows=True):
    """The dollar bar: YES + NO against $1.00, then the gap, the fees and what is left on one scale."""
    gap = 1 - y - n; f = fy + fn; left = gap - f; m = max(gap, f)
    p = lambda v: f'{v*100:.3f}%'; c = lambda v: ('\u2212' if v < -.00005 else '') + f'{abs(v)*100:.2f}\u00a2'
    top = f'<div class="db-top"><span>One pair of tickets</span><span>Pays $1.00</span></div><div class="db-bar" role="img" aria-label="YES {y*100:.0f} cents plus NO {n*100:.0f} cents is {(y+n)*100:.0f} cents. The winning ticket pays 100 cents."><i class="y" style="width:{p(y)}">YES {y*100:.0f}\u00a2</i><i class="n" style="width:{p(n)}">NO {n*100:.0f}\u00a2</i><i class="z" style="width:{p(gap)}"></i><span class="db-one" style="left:100%" hidden></span></div>'
    if not rows: return top
    return (f'<div class="db">{top}<svg class="db-lens" viewBox="0 0 100 26" preserveAspectRatio="none" aria-hidden="true"><path d="M{(y+n)*100:.2f},0 H100 V26 H0Z"/></svg><div class="db-rows">'
            f'<div class="db-row r-gap"><span>The gap</span><b class="num">{c(gap)}</b><div class="db-tr"><i class="gap" style="width:{p(gap/m)}"></i></div></div>'
            f'<div class="db-row r-fee"><span>The two fees</span><b class="num">{c(f)}</b><div class="db-tr"><i class="f" style="width:{p(fy/m)}"></i><i class="f2" style="width:{p(fn/m)}"></i></div><div class="key"><span><i class="sw f"></i><span>YES ticket, <span data-ky>{ky}</span>: <span data-fy>{c(fy)}</span></span></span><span><i class="sw f2"></i><span>NO ticket, <span data-kn>{kn}</span>: <span data-fn>{c(fn)}</span></span></span></div></div>'
            f'<div class="db-row db-left r-left"><span>Left, per pair</span><b class="num">{c(left)}</b><div class="db-tr"><i class="l" style="width:{p(max(0,left)/m)}"></i></div></div></div></div>')

# ------------------------------------------------------------------ the words of each stop
def p_what():
    rows = [('Will Bitcoin be higher in 15 minutes?', 'CF Benchmarks, a Bitcoin price index'), ('How hot will New York get today?', 'The Weather Company'), ('Where will the US interest rate be?', 'The Federal Reserve'), ('What will US inflation be?', 'The US Bureau of Labor Statistics')]
    return f'''<section class="sec" id="sell"><h2>Do You Have To Wait For The Answer?</h2><p>No. You can sell your ticket to someone else before the answer is known, at the price of that moment.</p></section>
<section class="sec" id="who"><h2>Who Decides The Answer?</h2><p>Every question names its judge before you buy: the source that settles it. Four real ones, from Kalshi:</p>
<table class="tb t2"><thead><tr><th scope="col">The question</th><th scope="col">Who settles it</th></tr></thead><tbody>{''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in rows)}</tbody></table></section>
<section class="sec" id="where"><h2>What Are Kalshi And Polymarket?</h2><p>They are two exchanges where these tickets trade. <b>Kalshi</b> is a US exchange overseen by the US regulator CFTC, and it trades in US dollars. <b>Polymarket</b> settles on a blockchain, in digital dollars. A digital dollar is worth about $1.</p><p>Neural Bet says it trades on both. Each one decides which countries may trade.</p><p style="margin-top:14px">{alt(U['how'],'See How Neural Bet Uses Them')}</p></section>'''

def p_price():
    ppl = ''.join(f'<svg viewBox="0 0 32 92" aria-hidden="true"{" class=on" if i < 48 else ""}><use href="#pc{(i*7+i//5)%5}"/></svg>' for i in range(100))
    q = lambda c, n: '<span class="pp4">' + ''.join(f'<svg viewBox="0 0 32 92" aria-hidden="true"><use href="#pc{(i*3+n)%5}"/></svg>' for i in range(n)) + '</span>'
    L = W['live']
    return f'''{open(SRCD + 'people.svg').read()}<p class="lead">Read the price in cents as a chance out of 100. A YES ticket at 48\u00a2 means the crowd puts the chance of YES at about 48%. It is an opinion with money behind it, and the crowd can be wrong.</p>
<section class="sec" id="crowd"><h2>Picture 100 People</h2><p>Slide the price and watch who changes sides.</p>
<div class="pan" style="margin-top:14px"><div class="crowd" role="img" aria-label="One hundred people. The number who say YES equals the price of the YES ticket in cents.">{ppl}</div>
<div class="bgp"><span><i class="sw y"></i>YES <span data-y>48\u00a2</span></span><span>NO <span data-n>52\u00a2</span><i class="sw n"></i></span></div>
<label class="sr" for="chance">Price of the YES ticket in cents</label><input type="range" id="chance" class="y" min="1" max="99" value="48"><p data-words class="mut" aria-live="polite">The crowd is split, close to a coin toss.</p></div></section>
<section class="sec" id="spread"><h2>The Price You See, The Price You Pay</h2><p>Behind every price stand two queues: people offering to sell, and people offering to buy. Polymarket shows you the middle. When you buy at once, you pay the lowest seller.</p>
<div class="book" role="img" aria-label="Example queue. Sellers ask 42 and 40 cents. The screen shows 37 cents. Buyers offer 34 and 32 cents."><div class="sell"><span>Sellers ask</span>{q('s',4)}<b>42\u00a2</b></div><div class="sell"><span>You pay this</span>{q('s',3)}<b>40\u00a2</b></div><div class="midl">The screen shows <b>37\u00a2</b></div><div class="buy"><span>Buyers offer</span>{q('b',5)}<b>34\u00a2</b></div><div class="buy"><span>&nbsp;</span>{q('b',2)}<b>32\u00a2</b></div></div>
<p style="margin-top:16px">The 6\u00a2 between 34\u00a2 and 40\u00a2 is called the <b>spread</b>. Busy questions have a small one.</p></section>
<section class="sec" id="now"><h2>Now Read A Real One</h2><p>One question, one exchange, both tickets. These are the prices you would pay at once.</p>
<div class="pan live" id="live"><b data-lq style="font-size:1.12rem">{L['q']}</b><div class="two"><div><span><i class="sw y"></i>YES</span><b class="num" data-lu>{L['y']}\u00a2</b></div><div><span><i class="sw n"></i>NO</span><b class="num" data-ld>{L['n']}\u00a2</b></div></div><p>Both together: <b data-ls>{L['s']}\u00a2</b></p><div class="st"><i></i><span>Saved from Polymarket on {ASOF}</span></div></div>
<p style="margin-top:16px">On one exchange the pair costs $1.00 or a little more. To find a gap, somebody has to compare two exchanges. That is what Neural Bet says its engine does.</p><p style="margin-top:14px">{alt(U['how'],'See How Neural Bet Works')}</p></section>'''

def chart():
    g = dict(w=400, x0=42, x1=390, y0=222, y1=20, max=2.0); X = lambda p: g['x0'] + (g['x1'] - g['x0']) * p / 100; Y = lambda v: g['y0'] - (g['y0'] - g['y1']) * v / g['max']
    ln = lambda r, c: f'<path class="ln" stroke="{c}" d="M' + ' L'.join(f'{X(p):.1f},{Y(r*p*(100-p)/100):.1f}' for p in range(0, 101, 2)) + '"/>'
    grid = ''.join(f'<path class="g" d="M{g["x0"]},{Y(v)} H{g["x1"]}"/><text class="ax" x="{g["x0"]-7}" y="{Y(v)+4.5}" text-anchor="end">${v:.2f}</text>'.replace('$0.00', '$0') for v in (0, .5, 1, 1.5, 2))
    xt = ''.join(f'<text class="ax" x="{X(p)}" y="{g["y0"]+20}" text-anchor="middle">{p}\u00a2</text>' for p in (1, 25, 50, 75, 99))
    C = ['#c9bcff', '#8f7bf0', '#5fb4ff']; lab = ((1.75, 'Kalshi'), (1.25, 'Polymarket 0.05'), (.25, 'Polymarket 0.01'))
    lb = ''.join(f'<text class="lb" x="{X(50)}" y="{Y(v)-8:.1f}" text-anchor="middle">{t}</text>' for v, t in lab)
    dots = ''.join(f'<circle class="dt" r="6" fill="{c}" cx="{X(48)}" cy="{Y(r*48*52/100):.1f}"/>' for r, c in zip((K, P5, P1), C))
    keys = ''.join(f'<span><i class="sw" style="--c:{c}"></i>{t}<b data-t{i}>{usd(100*fee(r,.48))}</b></span>' for i, (r, c, t) in enumerate(zip((K, P5, P1), C, ('Kalshi, general rate', 'Polymarket, 0.05 rate', 'Polymarket, 0.01 rate'))))
    tb = ''.join(f'<tr><td>{p}\u00a2</td>' + ''.join(f'<td>{usd(100*fee(r,p/100))}</td>' for r in (K, P5, P1)) + '</tr>' for p in (5, 10, 25, 50, 75, 90, 95))
    return (f'<div class="pan"><div class="chart" id="fees" data-g=\'{json.dumps(g)}\'><svg viewBox="0 0 400 250" role="img" aria-label="Fee for 100 tickets by ticket price. All three curves are highest at 50 cents and fall to almost nothing at 1 and 99 cents.">{grid}{xt}{ln(K,C[0])}{ln(P5,C[1])}{ln(P1,C[2])}{lb}<path class="cx" d=""/><line class="cx" x1="{X(48)}" x2="{X(48)}" y1="{g["y1"]}" y2="{g["y0"]}"/>{dots}</svg></div>'
            .replace('<path class="cx" d=""/>', '') + f'<label class="sr" for="feep">Ticket price in cents</label><input type="range" id="feep" min="1" max="99" value="48" style="--c:var(--gold)"><div class="tip" aria-live="off"><b data-tp>100 tickets at 48\u00a2 each</b>{keys}</div>'
            f'<details class="more" style="margin-top:12px"><summary>The same numbers as a table</summary><table class="tb"><thead><tr><th scope="col">Price</th><th scope="col">Kalshi</th><th scope="col">Poly&shy;market 0.05</th><th scope="col">Poly&shy;market 0.01</th></tr></thead><tbody>{tb}</tbody></table></details></div>')

def p_fees():
    kf, pf = 100 * fee(K, .48), 100 * fee(P5, .49)
    be = ''.join(f'<tr><td>{a}\u00a2 and {100-a}\u00a2</td><td>{(K+P5)*a*(100-a)/100:.2f}\u00a2</td><td>{(K+P1)*a*(100-a)/100:.2f}\u00a2</td></tr>' for a in (50, 30, 10))
    return f'''<p class="lead">Both exchanges charge a fee on each ticket you buy at once. It is highest at 50\u00a2 and shrinks toward 1\u00a2 and 99\u00a2. For 100 tickets at 50\u00a2, Kalshi\u2019s general fee is $1.75. Polymarket\u2019s is $1.25 or $0.25, depending on the topic.</p>
<section class="sec" id="chart"><h2>The Fee On 100 Tickets, At Every Price</h2><p>Slide the price, or touch the chart.</p>{chart()}</section>
<section class="sec" id="sum"><h2>The Sum Behind It</h2><p class="form">Fee for one ticket = rate \u00d7 price \u00d7 (1 \u2212 price)</p>
<table class="tb"><thead><tr><th scope="col">What you buy at once</th><th scope="col">Rate</th></tr></thead><tbody><tr><td>Kalshi, general rate</td><td>0.07</td></tr><tr><td>Polymarket: Bitcoin in 5 or 15 minutes, sports, elections, finance, tech, and topics with no group</td><td>0.05</td></tr><tr><td>Polymarket: other crypto, weather, the economy, culture, mentions, other politics</td><td>0.01</td></tr><tr><td>Polymarket: world events (geopolitics)</td><td>0</td></tr></tbody></table>
<p style="margin-top:16px">Willing to wait for your price instead? Polymarket charges nothing on an order that waits, and most Kalshi markets don\u2019t either. The catch is that a waiting order may never be filled.</p><p>We read every question series in Kalshi\u2019s public data on {ASOF}: 18,341 of 18,356 use the general rate, and 163 also charge orders that wait.</p></section>
<section class="sec" id="receipt"><h2>The Receipt For 48\u00a2 + 49\u00a2</h2><p>100 pairs on the 15 minute Bitcoin question, YES on Kalshi and NO on Polymarket:</p>
<table class="tb"><tbody><tr><td>100 YES tickets at 48\u00a2</td><td>$48.00</td></tr><tr><td>100 NO tickets at 49\u00a2</td><td>$49.00</td></tr><tr><td>Kalshi\u2019s fee</td><td>{usd(kf)}</td></tr><tr><td>Polymarket\u2019s fee</td><td>{usd(pf)}</td></tr><tr><td><b>You pay</b></td><td><b>{usd(97+kf+pf)}</b></td></tr><tr><td><b>The winning side pays</b></td><td><b>$100.00</b></td></tr><tr class="tot"><td>Left for you</td><td>{usd(3-kf-pf)}</td></tr></tbody></table><p style="margin-top:14px">To be exact, a third of one cent. Leave out one of the two fees and the same trade looks like a {usd(3-kf)} profit, so always look for both.</p></section>
<section class="sec" id="need"><h2>How Big Must The Gap Be?</h2><p>Bigger than both fees. This is the gap that only just covers them:</p>
<table class="tb"><thead><tr><th scope="col">Prices near</th><th scope="col">Bitcoin in 15 minutes</th><th scope="col">The weather</th></tr></thead><tbody>{be}</tbody></table></section>
<section class="sec" id="around"><h2>The Costs Around The Trade</h2><p>Tickets are only part of it. Your bank or card may charge you to send dollars, a network may charge to move them, and a bot or platform may keep a share of the profit. Many countries tax what is left. The simulator has a place for each of the first three.</p><p>{alt(U['b_tool'],'Add Them To Two Prices')}</p></section>'''

def p_tool():
    o = lambda s: ''.join(f'<option value="{k}"{" selected" if k == s else ""}>{v["n"]}</option>' for k, v in TOPICS.items())
    kf, pf = fee(P5, .48), fee(K, .49)
    wait = lambda i, l: f'<div class="fld"><label for="{i}">{l}</label><select id="{i}"><option value="t">Buy at once</option><option value="w">Wait for my price</option></select></div>'
    r = lambda k, l, z='', b='': f'<tr{z}><td>{l}</td><td data-r="{k}">{b}</td></tr>'
    e = lambda k, t, s: f'<li><b>{t}</b><span class="v num" data-e="{k}"></span><small>{s}</small></li>'
    topics = json.dumps({k: dict(p=v['p'], kw=v['kw']) for k, v in TOPICS.items()})
    return f'''<div id="sim" data-topics='{topics}' data-pre='{json.dumps([{k: p[k] for k in "tyn"} for p in PRESETS])}'>
<div class="strip"><span>Your half, after fees<br><span class="mut" data-pairs>300 pairs</span></span><b class="num" data-r="left" aria-live="polite">$0.00</b></div>
<p style="margin:16px 0 0;font-weight:700">Start with an example</p><div class="pre" style="margin-top:8px">{''.join(f'<button type="button" class="opt" aria-pressed="false">{p["l"]}</button>' for p in PRESETS)}</div>
<div class="tin"><div class="t y"><div class="hd"><span>YES ticket</span><span data-ky>Polymarket</span></div><div class="bd sl"><label for="sy">Price</label><output>48\u00a2</output><input type="range" id="sy" min="1" max="99" value="48"></div></div>
<button type="button" class="alt swap" data-swap><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4v15M3.5 15.5L7 19l3.5-3.5M17 20V5M13.5 8.5L17 5l3.5 3.5"/></svg>Swap Exchanges</button>
<div class="t n"><div class="hd"><span>NO ticket</span><span data-kn>Kalshi</span></div><div class="bd sl"><label for="sn">Price</label><output>49\u00a2</output><input type="range" id="sn" min="1" max="99" value="49"></div></div></div>
<div class="pr2"><div class="fld"><label for="st">What is the question about?</label><select id="st">{o('btc15')}</select></div><div class="fld"><label for="sq">How many pairs?</label><input type="number" id="sq" inputmode="numeric" min="1" max="1000000" step="1" value="300"></div></div>
<details class="more"><summary>More costs and choices</summary><div class="pr2">{wait('oy','YES ticket')}{wait('on','NO ticket')}</div><p class="mut" style="margin:10px 0 0">An order that waits usually has no fee, and it may never be filled.</p><div class="pr2"><div class="fld"><label for="ssh">Neural Bet\u2019s share of a gain (%)</label><input type="number" id="ssh" inputmode="decimal" min="0" max="100" value="50"></div><div class="fld"><label for="smv">Moving money in and out ($)</label><input type="number" id="smv" inputmode="decimal" min="0" value="0"></div></div></details>
<section class="sec" id="result"><h2>Where The Dollar Goes</h2><div class="pan" style="margin-top:14px">{dbar(.48,.49,kf,pf,'Polymarket','Kalshi')}</div></section>
<section class="sec" id="receipt"><h2>The Receipt</h2><p class="mut">For <span data-pairs>300 pairs</span>, when both tickets are bought and both exchanges agree.</p><table class="tb"><tbody>{r('back','The winning side pays')}{r('cy','YES tickets')}{r('cn','NO tickets')}{r('ty','Fee on YES, <span data-ky>Polymarket</span>')}{r('tn','Fee on NO, <span data-kn>Kalshi</span>')}{r('cut','Neural Bet\u2019s share',' data-row="cut"')}{r('mv','Moving money',' data-row="mv" hidden')}{r('left','Left for you',' class="tot"')}</tbody></table>
<p class="say" data-per>For every $100 you put in, $0.00 is left when both tickets are bought and both exchanges agree.</p><p style="margin-top:14px">At these prices the pair must cost less than <b data-be>97.00\u00a2</b> before anything is left. Yours costs <b data-sum>97\u00a2</b>.</p></section>
<section class="sec" id="ends"><h2>Every Way It Can End</h2><ul class="ends">{e('ok','Both bought, both exchanges agree','The plan. The answer itself doesn\u2019t matter.')}{e('y1','Only YES was bought, and the answer is YES','The other side sold out or moved. You were lucky.')}{e('y0','Only YES was bought, and the answer is NO','The same mishap, the other way.')}{e('n1','Only NO was bought, and the answer is NO','One ticket is a bet, whichever one it is.')}{e('n0','Only NO was bought, and the answer is YES','Selling the ticket early can return part of this.')}{e('b2','The exchanges disagree, and both tickets win','Two sources, two answers, this time in your favour.')}{e('b0','The exchanges disagree, and both tickets lose','The reason to read both sets of rules first.')}</ul><p style="margin-top:16px">{alt(U['risk'],'See These Moments In 3D')}</p></section></div>
<section class="sec" id="how"><h2>How It Works Things Out</h2><p>Each fee is rate \u00d7 price \u00d7 (1 \u2212 price) for every ticket. Kalshi\u2019s general rate is 0.07. Polymarket\u2019s rate follows the topic you choose: 0.05, 0.01 or 0. It rounds to the cent on screen, and it can\u2019t see today\u2019s prices, so copy them from the two exchanges. It is a practice tool: it doesn\u2019t predict anything.</p></section>'''

def p_sim():
    """MTG, 27 Dec 2026: "The simulator you created for me ... I don't understand it ... The minimum is $100 ... kept means compounding ... withdrawing. I want something simple like this ... one month, six months, twelve months, at ten percent". The percentage is the visitor's own, and it goes below zero."""
    o = lambda n, v, t, on: f'<button type="button" class="opt" data-{n}="{v}" aria-pressed="{"true" if on else "false"}">{t}</button>'
    return f'''<header class="head"><h1>What Could It <em>Add Up To?</em></h1></header><p class="lead">Four choices, one picture. The percentage is yours to choose.</p>
<div class="smx" id="smx" data-nbg><div class="stg" id="smst"><div class="out"><b data-o="tot" aria-live="polite">$313.84</b><span data-o="tl">12 months at +10% each</span></div></div>
<div class="ctls pan"><div><div class="rowh"><label for="amt">You lend</label></div><div class="amt4">{o("amt", 100, "$100", 1)}{o("amt", 500, "$500", 0)}{o("amt", 1000, "$1,000", 0)}{o("amt", 5000, "$5,000", 0)}</div><span class="dlr"><input type="number" id="amt" inputmode="decimal" min="100" max="1000000" step="50" value="100" aria-describedby="amtn"></span><small id="amtn" class="mut">From $100 with crypto, or $200 by card.</small></div>
<div class="sl"><div class="rowh"><label for="pct">Result of each month</label><output for="pct" data-o="pct">+10%</output></div><input type="range" id="pct" min="-10" max="20" step="0.5" value="10"><small class="mut">Your own assumption. Slide it to 0% or below as well.</small></div>
<div><div class="rowh"><span id="lm">For how long?</span></div><div class="seg3" role="group" aria-labelledby="lm">{o("mon", 1, "1 Month", 0)}{o("mon", 6, "6 Months", 0)}{o("mon", 12, "12 Months", 1)}</div></div>
<div><div class="rowh"><span id="lk">Each month\u2019s gain is</span></div><div class="seg2" role="group" aria-labelledby="lk">{o("keep", 1, "Kept", 1)}{o("keep", 0, "Withdrawn", 0)}</div><small class="mut" data-o="kw">Kept: next month works on the larger amount. That is compounding.</small></div></div>
<dl class="three"><div><dt>You lend</dt><dd data-o="in">$100.00</dd></div><div><dt data-o="gl">Gain</dt><dd data-o="gain">+$213.84</dd></div><div><dt data-o="el">In the loan</dt><dd data-o="end">$313.84</dd></div></dl>
<p class="own"><b>This is arithmetic, not a forecast.</b> Real months go up and down, and one can be zero or below. It is a loan, so play with an amount you could leave there. <a href="{U["results"]}">See the months Neural Bet publishes</a>.</p></div>{N.vrow("sim")}
<section class="sec" id="calc"><h2>How It Works Things Out</h2><table class="tb"><thead><tr><th scope="col">$100 at +10% a month</th><th scope="col">Kept</th><th scope="col">With&shy;drawn</th></tr></thead><tbody><tr><td>After 1 month</td><td>$110.00</td><td>$100 + $10 paid out</td></tr><tr><td>After 6 months</td><td>{usd(100*1.1**6)}</td><td>$100 + $60 paid out</td></tr><tr><td>After 12 months</td><td>{usd(100*1.1**12)}</td><td>$100 + $120 paid out</td></tr></tbody></table><p style="margin-top:14px">The percentage is your own half, after the fees and the split. A month below zero comes off the loan. Nothing you type is stored.</p><p style="margin-top:14px">{alt(U["b_tool"], "Check A Single Trade: Two Prices, Both Fees")}</p></section>'''

GLOSS = [('Arbitrage', 'Buying the same thing in two places whose prices don\u2019t match, and keeping the difference.'), ('Pair', 'One YES ticket and one NO ticket on the same question. Together they pay $1.00.'), ('Market Terms', 'The conditions of the loan itself, shown in the app. They come first when documents differ.'), ('ULENDY', 'The lending program between your wallet and the company that borrows.'), ('Ticket', 'What this guide calls one share (Polymarket) or one contract (Kalshi). It pays $1.00 or $0.'), ('Settlement', 'The moment the answer becomes official and the winning tickets are paid.'), ('Settlement source', 'The judge: the website, index or agency whose number decides the answer.'), ('Order book', 'The two queues behind a price: everyone offering to buy, and everyone offering to sell.'), ('Bid', 'The highest price a buyer is offering right now.'), ('Ask', 'The lowest price a seller will take right now. It is what you pay when you buy at once.'), ('Spread', 'The difference between the bid and the ask.'), ('Taker', 'Someone who buys or sells at once, at a price already on offer. Takers pay the fee.'), ('Maker', 'Someone who names a price and waits. Usually no fee, and no promise that it fills.'), ('Fill', 'When your order is matched and you own the ticket. An order can be filled in part.'), ('Limit', 'The highest price you agree to pay. The order never goes past it.'), ('Gap', '$1.00 minus the cost of the pair. It has to be bigger than both fees.'), ('USDC', 'A digital dollar on a blockchain, worth about $1.')]
faqs = lambda: N.faqs(ASOF)
def p_ans():
    F = list(enumerate(faqs()))
    one = lambda i, q, a, k, more: f'<details name="faq" id="q{i+1}"><summary>{q}</summary><div><p>{a}</p>{more}{f"<p><a href={U[k]}>{N.LINKS[k]}</a></p>" if k else ""}</div></details>'
    g = ''.join(f'<section class="sec faq" id="g{n+1}"><h2>{t}</h2>{"".join(one(i, q, a, k, m) for i, (q, a, k, gr, m) in F if gr == n)}</section>' for n, t in enumerate(N.FGROUPS))
    return f'''<p class="lead ctr">{len(F)} short answers. Tap one to open it.</p>{N.vrow("ans")}{g}
<section class="sec faq" id="words"><h2>The Words, In Plain English</h2><details><summary>{len(GLOSS)} words, one line each</summary><div><dl class="glo">{''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in GLOSS)}</dl></div></details></section>
<section class="next"><div>{alt(U['guide'],'Dashboard')}</div></section>'''

# ------------------------------------------------------------------ the frame around every page
SRC = {
    'pf': ('https://docs.polymarket.com/trading/fees', 'Polymarket: trading fees'), 'pr': ('https://docs.polymarket.com/concepts/resolution', 'Polymarket: how markets are settled'), 'pp': ('https://docs.polymarket.com/concepts/prices-orderbook', 'Polymarket: prices and the order book'), 'pg': ('https://docs.polymarket.com/api-reference/geoblock', 'Polymarket: restricted countries'),
    'k22': ('https://cftc.gov/filings/orgrules/rule091222kexdcm003.pdf', 'Kalshi\u2019s fee formula, filed with the CFTC in September 2022'), 'ks': ('https://kalshi.com/fee-schedule', 'Kalshi\u2019s current fee schedule (open it in a browser: it can\u2019t be read automatically)'), 'ka': ('https://api.elections.kalshi.com/trade-api/v2/series/KXBTC15M', 'Kalshi\u2019s public data: fee type and settlement source of each question series'), 'kh': ('https://help.kalshi.com/en/articles/13823805-fees', 'Kalshi help: fees'), 'kd': ('https://docs.kalshi.com/api-reference/market/get-series', 'Kalshi: what each fee type means'),
    'fs': ('https://www.fsca.co.za/Entity-Persons-Search/?iframe_target=financial-services-providers', 'FSCA: search for a provider'), 'fc': ('https://www.fca.org.uk/consumers/fca-firm-checker', 'FCA Firm Checker')}
SRC.update(N.SRC)
def sources(keys, note='Fees and rules change, so look at the exchange\u2019s own page before you trade.'): return f'<details class="src"><summary>Where these facts come from</summary><p>Checked on {ASOF}. {note}</p><ul>' + ''.join(f'<li><a href="{SRC[k][0]}" rel="noopener" target="_blank">{SRC[k][1]}</a></li>' for k in keys) + '</ul></details>'
ORDER = [k for k, *_ in STOPS]; SHORT = {x[0]: x[2] for x in STOPS}; LAST = len(STOPS) - 1; NW = {14: 'Fourteen', 15: 'Fifteen'}[len(STOPS)]
def dock(cur, wa):
    """The bar of phones and tablets. In the middle, always in sight: WhatsApp to MTG, with this page's own message (MTG, 27 Dec 2026). Get Started is a tile in the menu."""
    I = {'home': '<path d="M4 11l8-7 8 7v8.5a.5.5 0 0 1-.5.5H14v-6h-4v6H4.5a.5.5 0 0 1-.5-.5z"/>', 'guide': '<rect x="4" y="4" width="7" height="7" rx="2"/><rect x="13" y="4" width="7" height="7" rx="2"/><rect x="4" y="13" width="7" height="7" rx="2"/><rect x="13" y="13" width="7" height="7" rx="2"/>', 'old': '<circle cx="6" cy="5" r="2"/><circle cx="6" cy="19" r="2"/><path d="M6 7v10M11 5h9M11 12h9M11 19h9"/>', 'sim': CALC, 'ans': '<path d="M4 5h16v11H10l-5 4v-4H4z"/><path d="M10 9.2a2 2 0 1 1 2.6 2c-.5.2-.6.5-.6 1"/>'}
    a = lambda k, t: f'<a href="{U[k]}"{" aria-current=page" if cur == k else ""}>' + (I[k] if k == 'sim' else f'<svg viewBox="0 0 24 24" aria-hidden="true">{I[k]}</svg>') + f'{t}</a>'
    return f'<nav class="dock" aria-label="Guide"><div>{a("home","Home")}{a("guide","Dashboard")}<a class="mid" href="{wa}" {TK.A} aria-label="Chat with MTG on WhatsApp"><span>{TK.GLYPH}</span>WhatsApp</a>{a("sim","Simulator")}{a("ans","Answers")}</div></nav>'
TOPB = '<button type="button" class="mbtn" data-menu aria-haspopup="dialog"><i aria-hidden="true"></i><span>Menu</span></button>'   # in the middle of the top bar, on every page and every screen (MTG, 27 Dec 2026)
def menu(cur, wa): return D.menu(U, ORDER, LINES, sum(MIN.values()), cur, wa)
SVGT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 13l4.5 4.5L19 7"/></svg>'
def side(cur):
    """The list beside every page on a wide screen: progress first, then the 14 pages in their three groups. The number is the page you are on (MTG, 27 Dec 2026: "Why does it say your
    progress 14 of 14 when I'm on page one?"), and a tick stands only at a visited page before it (nb.js); beside the simulator, which is no page of the 14, it counts the pages visited."""
    at = ORDER.index(cur) + 1 if cur in ORDER else 0
    li = lambda k, no, t: f'<li data-s="{k}"><a href="{U[k]}"{" aria-current=page" if k == cur else ""}><i>{no}</i>{t}{SVGT}</a></li>'
    g = ''.join(f'<h2>{t}</h2><ul>{"".join(li(k, ORDER.index(k) + 1, SHORT[k]) for k in ks)}</ul>' for t, ks in N.GROUPS)
    return f'<aside class="side" aria-label="Every page"><p class="pg"><span>Your progress</span><b{"" if at else " data-done"}>{at} / {len(STOPS)}</b></p><div class="pb"><i style="--v:{at / len(STOPS):.4f}"></i></div><div class="slst">{g}<h2>Tools</h2><ul><li><a href="{U["sim"]}"{" aria-current=page" if cur == "sim" else ""}><i>+</i>Simulator</a></li><li><a href="{U["ans"]}"{" aria-current=page" if cur == "ans" else ""}><i>?</i>Quick Answers</a></li><li><a href="{U["guide"]}"><i>=</i>Dashboard</a></li></ul></div></aside>'
FOOT = f'''<footer class="foot"><div><a class="fd" href="/disclaimer/">Disclaimer</a><p>An independent guide, not Neural Bet\u2019s website. MTG has an affiliate account with Neural Bet. There is no referral link here.</p><p>For learning, not financial advice. You can lose the money you put in. Last updated {UPD}.</p><p class="sig">MTG \U0001F451 | Your Digital Architect</p></div></footer>'''   # only from the disclaimer down (MTG, 27 Dec 2026)

# ---- the app walkthrough: which file each page plays, the pop-up phone, and what search engines are told about it
_M = 'https://media.mtgtribe.com/neuralbet/media/'
def film(v, extra=None):
    """One film for the player: its file, its light cut for slow lines, its cover. Every address carries its fingerprint, so a rebuilt film reaches everyone."""
    v['src'] = f"{_M}{v['name']}.mp4?v={v['v']}"; v['img'] = f"{BASE}img/{v['name']}-"
    return dict(t=v['bar'], bar=v['bar'], d=v['d'], o='v', s=v['src'], l=f"{_M}{v['name']}-lite.mp4?v={v['lv']}", p=v['img'] + 'poster.webp?v=' + v['pv'])
FILMS = {k: film(v) for k, v in (('app', N.VID), ('tut', N.TUT))}
PSYM = lambda i, p: f'<symbol id="{i}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="{p}"/></symbol>'
PIC = lambda i, c='ic': f'<svg class="{c}" aria-hidden="true" focusable="false"><use href="#{i}"/></svg>'
SHEET = (f'<svg width="0" height="0" style="position:absolute" aria-hidden="true">{PSYM("i-max", "M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7")}{PSYM("i-min", "M4 14h6v6M20 10h-6V4M14 10l7-7M3 21l7-7")}{PSYM("i-x", "M6 6l12 12M18 6L6 18")}</svg>'
         f'<div class="sheet player" id="player" role="dialog" aria-modal="true" aria-label="Video player" hidden><div class="sheet-in"><div class="pl pl-v" id="pl-pop"><div class="pl-dev"><div class="pl-bar"><span class="pl-l"><span class="pl-tx"></span><button type="button" class="pl-b pl-max" data-pl-max aria-label="Full Screen">{PIC("i-max", "ic i-max")}{PIC("i-min", "ic i-min")}<span class="t t-max">Full Screen</span><span class="t t-min">Exit Full Screen</span></button></span>'
         f'<i class="pl-cam" aria-hidden="true"></i><span class="pl-r"><span class="pl-tx"></span><button type="button" class="pl-b pl-x" data-pl-x aria-label="Close the video"><span class="t">Close</span>{PIC("i-x")}</button></span></div><div class="pl-scr"></div></div><i class="pl-deck" aria-hidden="true"><i></i></i></div></div></div>'
         )
def vlist(key): return f'<script>window.MTGV={json.dumps({**FILMS, "now": FILMS["app"], **(reel(key) if key in TOLD else {})}, separators=(",", ":"), ensure_ascii=False)}</script>'
R = lambda f: hashlib.md5(open(os.path.join(os.path.dirname(OUT), f), 'rb').read()).hexdigest()[:8]
PCSS = f'<link rel="stylesheet" href="/assets/tribe/mtg-player.css?v={R("assets/tribe/mtg-player.css")}">'; PJS = f'<script src="/assets/tribe/mtg-player.js?v={R("assets/tribe/mtg-player.js")}" defer></script><script src="/assets/video-return.js?v={R("assets/video-return.js")}" defer></script>'
def vobj(v, k, at, moments, who):
    c = [(0, 'Welcome')] + moments
    return {'@type': 'VideoObject', '@id': SITE + U[k] + at, 'name': v['t'], 'description': v['desc'], 'thumbnailUrl': [SITE + v['img'] + 'cover-1280.jpg'], 'uploadDate': v['up'], 'duration': v['iso'], 'contentUrl': v['src'], 'url': SITE + U[k], 'inLanguage': 'en', 'isFamilyFriendly': True, 'creator': who,
            'hasPart': [{'@type': 'Clip', 'name': t, 'startOffset': a, 'endOffset': c[i + 1][0] if i + 1 < len(c) else v['sec'], 'url': f'{SITE}{U[k]}?t={a}'} for i, (a, t) in enumerate(c)]}
VOBJ = [vobj(N.VID, 'app', '#video', N.MOMENTS, {'@type': 'Organization', 'name': 'Neural Bet', 'url': N.HOME})]
VTUT = [vobj(N.TUT, 'io', '#video', N.TUTM, {'@type': 'Person', 'name': 'MTG', 'url': SITE + '/'})]

segs = lambda i: ''.join('<i class="' + ('on' if j < i else 'now' if j == i else '') + '"></i>' for j in range(len(STOPS)))
FILMED = {'what': 'what-is-neural-bet', 'how': 'how-neural-bet-works', 'team': 'who-is-behind-neural-bet', 'app': 'how-the-neural-bet-app-works', 'track': 'neural-bet-daily-tracking', 'money': 'where-your-money-goes-in-neural-bet', 'io': 'how-neural-bet-deposits-and-withdrawals-work'}                                               # pages with a film of their own (MTG, 27 Dec 2026; src/film.js, tools/neuralbet-film/README.md); one page at a time, in page order. EXTRA: the buttons at the end of a film, each one an extra answer (when it starts, its name)
EXTRA = {'what': {'y': (82.93, 'If Bitcoin Rises'), 'n': (96.85, 'If Bitcoin Falls')}, 'how': {'one': (67.03, 'If One Sells Out'), 'day': (76.9, 'How Many A Day?')}, 'team': {'co': (59.5, 'Which Companies?')}, 'app': {'log': (57.55, 'How Do I Log In?')}, 'track': {'pct': (62.03, 'Why Above 97%?')}, 'money': {'watch': (68.12, 'Unsecured Loan?')}, 'io': {'net': (73.73, 'Which Network?')}}
SCN = open(SRCD + 'stage.js', encoding='utf-8').read(); GROUP = {k: t for t, ks in N.GROUPS for k in ks}; PARTS_IN = {}
for k in T.TOPIC:                                                                    # a scene and its steps: the same number, or the build stops
    if k in FILMED: continue
    x = 'rain' if k == 'b_what' else k; m = re.search(r'\n  S\.' + x + r' = \{[^\n]*?\bm: \[([^\]]+)\]', SCN) or re.search(r'\n  S\.' + x + r' = \{.*?\bm: \[([^\]]+)\]', SCN, re.S)
    PARTS_IN[k] = len(m[1].split(',')); assert PARTS_IN[k] == len(T.TOPIC[k][2]), (k, m[1], len(T.TOPIC[k][2]))
FILL = dict(rec=U['legit'] + '#records', terms_u=U['terms'], days=N.NB['days'], up=N.NB['up'], dn=N.NB['days'] - N.NB['up'], lo=min(v for _, v in N.MONTHS), hi=max(v for _, v in N.MONTHS), read=N.NB['read'], terms=N.NB['terms'])
def fill(t): return re.sub(r'\{(\w+)\}', lambda m: str(FILL[m[1]]), t)
TOLD = {}; MB = '/neuralbet/media/' if os.environ.get('NB_LOCAL') else _M               # voice/<page>.json has her words and their times, voice/<page>.film.json the film's files (written by tools/neuralbet-film/encode.py), ../audio/ her voice alone. NB_LOCAL=1: films from this folder, for local checks only
for k, name in FILMED.items():
    J = json.load(open(f'{HERE}/voice/{k}.json')); u = f'{BASE}audio/{name}.mp3'; TOLD[k] = dict(J, u=u, v=hashlib.md5(open(os.path.join(OUT, 'audio', name + '.mp3'), 'rb').read()).hexdigest()[:8], said=' '.join(c['show'] for c in J['cues']), film=json.load(open(f'{HERE}/voice/{k}.film.json')))
    flat = lambda t: re.sub(r'[^a-z0-9$\u00a2.]+', ' ', re.sub('<[^>]+>', '', t).lower().replace('\u2019', '')).replace('. ', ' ').strip('. ')
    for t in [T.TOPIC[k][1], T.TOPIC[k][3]] + [y for x in T.TOPIC[k][2] for y in x]:    # every word that used to stand beside the picture is spoken: the build stops when one is missing
        gone = [w for w in flat(t).split() if w not in flat(TOLD[k]['said']).split()]; assert not gone, (k, gone, t)
mmss = lambda x: f'{round(x) // 60}:{round(x) % 60:02d}'
def tall(k, at=0):
    """The film, or one of its extra answers, for the phone: file, light file, cover. An answer starts at its own second."""
    F = TOLD[k]['film']['tall']; h = f'#t={at}' if at else ''; return dict(o='v', s=MB + F['hd'] + h, l=MB + F['lite'] + h, p=f'{BASE}img/{F["poster"]}')
def reel(k):
    """What the player knows about a page's film: `film`, then `film0`, `film1` for its extra answers."""
    X = TOLD[k]; name = re.sub('<[^>]+>', '', T.TOPIC[k][0]); r = {'film': dict(t=name, bar=name, d=mmss(X['end']), **tall(k))}
    for i, (a, b) in enumerate(X['x'].items()): at, n = EXTRA[k][a]; r[f'film{i}'] = dict(t=n, bar=n, d=mmss(b[-1]['b'] + 1 - at), **tall(k, at))
    return r
def told(k):
    '''The page's film: a square thumbnail that opens the phone, its extra answers and the other videos as small squares under it (MTG, 30 Dec 2026). Her words are spoken and run as subtitles under the picture; they stay in the page for screen readers and search engines, and show when there is no JavaScript.'''
    h, lead, steps, note = T.TOPIC[k]; X = TOLD[k]; F = X['film']; c = lambda L: [dict(a=q['a'], b=q['b'], w=q['w']) for q in L]
    data = json.dumps(dict(end=X['end'], voice=f'{X["u"]}?v={X["v"]}', base=MB, f={a: {z: b[z] for z in ('hd', 'lite', 's')} for a, b in F.items()}, cues=c(X['cues']), x=[dict(at=EXTRA[k][a][0], n=EXTRA[k][a][1], c=c(b)) for a, b in X['x'].items()]), ensure_ascii=False, separators=(',', ':'))
    R = reel(k); m = re.search(r'<a href="[^"]+">', note)
    seen = f'<p class="chk">{fill(m[0])}What We Could Check Ourselves<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></a></p>' if m else ''     # a link she names out loud stays in sight, under the film
    more = ''.join(N.thumb(f'film{i}', f'x-{k}-{a}', R[f'film{i}']['t'], R[f'film{i}']['d'], 'x') for i, a in enumerate(X['x']))
    return (h, '', f'''<div class="big1">{N.thumb('film', 'f-' + k, 'Watch It Explained', R['film']['d'], 'x l', R['film']['t'], eager=True)}</div><script>window.NBV={data}</script>''',
            f'<div class="sr said"><p>{fill(lead)}</p><ol>{"".join(f"<li><b>{fill(a)}.</b> {fill(b)}</li>" for a, b in steps)}</ol><p>{fill(note)}</p></div>{N.vrow(k, more)}{seen}')
def fobj(k, h1):
    '''The film in the page's search data.'''
    X = TOLD[k]; F = X['film']; return {'@type': 'VideoObject', '@id': SITE + U[k] + '#film', 'name': X['title'], 'description': X['desc'], 'thumbnailUrl': [f'{SITE}{BASE}img/{FILMED[k]}-explained-cover-1280.jpg'], 'uploadDate': X['up'], 'duration': 'PT{}M{}S'.format(*divmod(round(X["end"]), 60)), 'contentUrl': _M + F['wide']['hd'], 'url': SITE + U[k], 'inLanguage': 'en', 'isFamilyFriendly': True, 'creator': {'@type': 'Person', 'name': 'MTG', 'url': SITE + '/'}, 'transcript': X['said']}
def stage(k):
    """The moving scene with its steps beside it. Without JavaScript the steps are a plain list; `on` marks the one that is open."""
    h, lead, steps, note = T.TOPIC[k]; li = ''.join(f'<li{" class=on" if i == 0 else ""}><button type="button"><i>{i+1}</i><b>{fill(a)}</b><u></u></button><p>{fill(b)}</p></li>' for i, (a, b) in enumerate(steps))
    return (h, fill(lead), f'<div class="stg" data-scene="{"rain" if k == "b_what" else k}" data-steps="st" data-say="stsay" role="group" aria-label="{esc(re.sub("<[^>]+>", "", h))} A moving picture in {len(steps)} parts, explained in the list."></div>',
            f'<div class="rc"><ol class="stp" id="st" style="--n:{len(steps)}">{li}</ol><p class="stsay" id="stsay" hidden></p>{f"<p class=note>{fill(note)}</p>" if note else ""}{N.vrow(k)}</div>')
SENT = {}; SAIDCSS = '.said{position:static!important;width:auto;height:auto;clip-path:none;white-space:normal}'
def page(key, url, title, desc, body, ld, cur=None, h1='', stop=False, og='home', src=(), bare=False, note=None, more=(), head=''):
    assert len(title) <= 60, (len(title), title); assert len(desc) <= 160, (len(desc), url)
    wa = TK.link(key, h1, url); talk = TK.card(key, wa, FACE)
    i = ORDER.index(key) if stop else -1; O = f'{SITE}/assets/og/neuralbet-{og}.jpg'; so = (lambda: sources(src, note) if note else sources(src)) if src else (lambda: '')
    if stop:
        chev = lambda p: f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{p}"/></svg>'; LP, RP = 'M15 5l-7 7 7 7', 'M9 5l7 7-7 7'
        pu, pn = (U[ORDER[i-1]], SHORT[ORDER[i-1]]) if i else (U['guide'], 'Dashboard'); nu, nn = (U[ORDER[i+1]], SHORT[ORDER[i+1]]) if i < LAST else (U['sim'], 'The Simulator')
        L = f'<a class="pa" href="{pu}" rel="prev" aria-label="Back to: {pn}">{chev(LP)}</a>'; R = f'<a class="pa" href="{nu}" rel="next" aria-label="Next: {nn}">{chev(RP)}</a>'
        bar = lambda name: f'<nav class="pgn" aria-label="{name}">{L}<a class="pm" href="{U["guide"]}"><span><span class="gn">{GROUP[key]}</span><span class="ct" aria-label="Page {i+1} of {len(STOPS)}">{i+1} / {len(STOPS)}</span></span><span class="seg" aria-hidden="true">{segs(i)}</span></a>{R}</nav>'   # at the top and again at the bottom of every page (MTG, 26 Dec 2026)
        hh, lead, st, rc = told(key) if key in TOLD else stage(key)
        prev = f'<a href="{pu}">{chev(LP)}<span>{pn}</span></a>' if i else ''            # page 1 has one button, in the middle; every other page has two, side by side (MTG, 27 Dec 2026)
        nv = f'<nav class="nv{"" if i else " solo"}" aria-label="Previous and next page"><p>{N.NEXT[key]}</p>{prev}<a class="gx" href="{nu}"><span>{nn}</span>{chev(RP)}</a></nav>'
        ab = N.above(key); srcs = so() if key in ('terms', 'nums', 'legit', 'results') else ''
        body = f'<div class="shell">{side(key)}<div class="mn"><section class="tv{" told" if key in TOLD else ""}">{bar("Pages")}<h1{' class="ln"' if key in TOLD and len(re.sub("<[^>]+>", "", hh)) > 20 else ""}>{hh}</h1>{f"<p class=lead>{lead}</p>" if lead else ""}{st}{rc}{nv}</section>{f"<div class=dtw>{ab}{srcs}</div>" if ab or srcs else ""}{talk}<section class="next">{bar("Pages, at the end")}</section></div></div>'
    else:                                                                            # its card comes right before the last buttons, or closes the page
        a, z, c = body.rpartition('<section class="next">'); body = a + talk + z + c if z else body + f'<div class="wrap">{talk}</div>'
    if not stop and not bare:
        body = f'<div class="wrap pn"><header class="head"><h1>{head or h1}</h1></header>{body}{so()}</div>'
    crumbs = [('MTG TRIBE', SITE + '/'), ('Neural Bet Guide', SITE + BASE)] + ([] if url == BASE else [(h1, SITE + url)])
    graph = [dict(ld, **{'@id': SITE + url + '#page', 'url': SITE + url, 'name': title, 'description': desc, 'inLanguage': 'en-ZA', 'dateModified': ISO, 'datePublished': '2026-12-26', 'image': O, 'isAccessibleForFree': True, 'author': {'@type': 'Person', 'name': 'MTG', 'url': SITE + '/'}, 'publisher': {'@type': 'Organization', 'name': 'MTG TRIBE', 'url': SITE + '/', 'logo': SITE + '/assets/icon-512.png'}}),
             {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': j + 1, 'name': n, 'item': u} for j, (n, u) in enumerate(crumbs)]}]
    graph += more
    if key in TOLD: graph.append(fobj(key, h1))
    if url == U['ans']: graph[0]['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', a + ' ' + m)).strip()}} for q, a, _, _, m in faqs()]; graph.append({'@type': 'DefinedTermSet', 'name': 'Neural Bet words in plain English', 'hasDefinedTerm': [{'@type': 'DefinedTerm', 'name': a, 'description': b} for a, b in GLOSS]})
    vid = 'data-play="' in body; mov = 'data-scene="' in body or 'data-nbg' in body; res = 'data-scene="results"' in body
    H = f'''<!DOCTYPE html>
<html lang="en-ZA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<link rel="canonical" href="{SITE}{url}">
<meta property="og:type" content="{"website" if url == BASE else "article"}"><meta property="og:site_name" content="MTG TRIBE"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{SITE}{url}">
<meta property="og:image" content="{O}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{esc(h1 or 'Neural Bet, Explained')}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{O}">
<meta name="theme-color" content="#050a1a"><link rel="icon" href="/assets/favicon-32.png?v=2" sizes="32x32"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=2">
<link rel="preload" href="{BASE}fonts/sora.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{BASE}fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
<script>document.documentElement.className="js"</script><noscript><style>.stg{{display:none!important}}{SAIDCSS if key in TOLD else ''}</style></noscript><link rel="stylesheet" href="{BASE}nb.css?v={V('nb.css')}">{PCSS if vid else ''}{'<link rel="preconnect" href="https://media.mtgtribe.com">' if key in TOLD else ''}</head>
<body data-order="{' '.join(ORDER)}"{f' data-stop="{key}"' if stop else ''}><a class="skip" href="#main">Skip to the page</a>
<header class="top"><div><a class="brand" href="{BASE}"><i class="bm" aria-hidden="true"></i><span><b>Neural Bet <span>Guide</span></b><small>Independent, by MTG</small></span></a>{TOPB}<a class="twa" href="{wa}" {TK.A} aria-label="Chat with MTG on WhatsApp"><span class="fc"><img src="/parity/img/mtg-face-96.webp" width="40" height="40" alt="">{D.WA}</span><span class="tw1">WhatsApp MTG</span></a></div></header>
<main id="main">{body}</main>
{FOOT.replace('@WA@', wa)}{dock(cur or key, wa)}{menu(cur or key, wa)}
{SHEET + vlist(key) if vid else ''}{DAYS_JS if res else ''}{f'<script src="{BASE}stage.js?v={V("stage.js")}" defer></script>' if mov else ''}<script src="{BASE}nb.js?v={V('nb.js')}" defer></script>{PJS if vid else ''}{f'<script src="{BASE}film.js?v={V("film.js")}" defer></script>' if key in TOLD else ''}<script src="/assets/updown.js?v=1" defer></script>
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False)}</script></body></html>'''
    bad = re.search('[\u2013\u2014]', H); assert not bad, (url, H[max(0, bad.start()-60):bad.start()+40])
    assert not re.search(r'ref317|neuralbettingbot|[?&](ref|start)=', H, re.I), url
    assert H.count('<h1') == 1, url
    s = TK.said(H.replace('@WA@', wa)); gen = TK.message(key, h1, url)
    assert set(s) == {gen} and len(s) >= 4 and H.count('wa.me/') == len(s), (url, len(s))   # every WhatsApp button of a page carries that page's own words
    for x in TK.TALK[key]: assert SENT.setdefault(x, url) == url, (url, x)                                          # no two pages say the same thing
    assert '/group' not in H and 'chat.whatsapp' not in H, url                         # and nothing leads to the group (MTG, 27 Dec 2026)
    f = os.path.join(OUT, url[len(BASE):], 'index.html'); os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w').write(H)
    words = len(re.sub(r'<[^>]+>', ' ', re.sub(r'<(svg|script|details|dialog)\b.*?</\1>', ' ', body, flags=re.S)).split())
    print(f'{url:58}{len(H)//1024:4} KB {words:5} words  title {len(title)}, description {len(desc)}'); return words

L8 = dict((int(a), b) for a, b in re.findall(r"(\d): '(\w)'", re.search(r'const L8 = \{([^}]+)\}', SCN)[1])); assert [L8[i] for i in range(8)] == [x[1] for x in N.ANSW], 'the eight answers: neural.py and the scene differ'
DAYS = json.load(open(HERE + '/days.json')); assert len(DAYS['D']) == N.NB['days'] and sum(v > 0 for v in DAYS['D']) == N.NB['up'], 'days.json and NB differ'
_m = []
for (n, v), x in zip(N.MONTHS, DAYS['M']): assert x[0] == n, (x, n); _m.append([n, v, x[2], x[3]])
assert sum(x[2] for x in _m) == len(DAYS['D'])
DAYS_JS = f'<script>window.NBDAYS={json.dumps(DAYS["D"], separators=(",", ":"))};window.NBMONTHS={json.dumps(_m, separators=(",", ":"))}</script>'
PART = {'@id': SITE + BASE + '#page'}
NB = {'@type': 'Thing', 'name': 'Neural Bet', 'alternateName': ['NeuralBet', 'Neural Bet arbitrage'], 'url': N.HOME, 'description': 'An automated prediction market arbitrage service used through Telegram.'}
SRCS = dict(what=('ng', 'nl'), team=('ng', 'nl'), track=('ng', 'nt', 'nw'), start=('ng', 'nl', 'nt'), how=('ng', 'pf', 'k22', 'ka'), app=('ng', 'nl', 'nd'), money=('ng', 'nl'), io=('ng', 'nt', 'nf', 'nl'), split=('ng', 'nl', 'nd'), results=('nw', 'ng'), nums=('ng', 'nf', 'nl', 'nt', 'nw'), risk=('ng', 'nl', 'ka', 'pr', 'pf', 'k22'), terms=('nl', 'ng', 'nf'), legit=('ng', 'nl', 'nf', 'nw'), b_tool=('ng', 'pf', 'k22', 'ks', 'ka', 'kd'), b_what=('ka', 'pr', 'pg'), b_price=('pp',), b_fees=('pf', 'k22', 'ks', 'ka', 'kd', 'kh'))
bare_t = lambda x: re.sub('<[^>]+>', '', x)
HOWTO = [{'@type': 'HowTo', 'name': n, 'step': [{'@type': 'HowToStep', 'position': i + 1, 'name': bare_t(a), 'text': bare_t(b)} for i, (a, b) in enumerate(L)]} for n, L in (('How to deposit crypto on Neural Bet', N.DEP), ('How to withdraw from Neural Bet', N.WDR))]
HSTART = [{'@type': 'HowTo', 'name': 'How a Neural Bet account is opened', 'step': [{'@type': 'HowToStep', 'position': i + 1, 'name': fill(a), 'text': bare_t(fill(b))} for i, (a, b) in enumerate(T.TOPIC['start'][2])]}]
PEOPLE = [{'@type': 'Person', 'name': n, 'jobTitle': 'Co-founder', 'worksFor': NB, 'image': f'{SITE}{BASE}img/neural-bet-co-founder-{f}.webp', 'mainEntityOfPage': SITE + U['team']} for n, f in (('Pierre Lavarague', 'pierre-lavarague'), ('Lucas Caporgno', 'lucas-caporgno'))]
MIN = {}
for k, slug, sh, h1, t, dsc, one in STOPS * 2:                                       # twice: the menu says how many minutes they all take
    n = page(k, U[k], t, dsc, '', {'@type': 'Article', 'headline': h1, 'about': NB, 'isPartOf': PART, 'position': ORDER.index(k) + 1}, h1=h1, stop=True, og=slug, src=SRCS[k], note=N.NOTE, more={'io': VTUT, 'app': VOBJ, 'start': HSTART, 'team': PEOPLE}.get(k, ()))
    MIN[k] = max(1, round(n / 220 + .3))
nb3 = dict(b_what=p_what, b_price=p_price, b_fees=p_fees, b_tool=p_tool)
for i, (k, slug, h1, t, dsc, one) in enumerate(BASICS):
    nx = btn(U[BASICS[i+1][0]], f'Next: {BASICS[i+1][2]}') if i < len(BASICS) - 1 else btn(U['how'], 'See How Neural Bet Works')
    hh, top = h1, ''
    if k in T.TOPIC: hh, ld_, st_, rc_ = stage(k); top = f'<div class="tv one"><p class="lead">{ld_}</p>{st_}{rc_}</div>'
    page(k, U[k], t, dsc, top + nb3[k]() + sources(SRCS[k]) + f'<section class="next">{nx}<div>{alt(U["guide"], "Dashboard")}</div></section>', {'@type': 'WebApplication', 'applicationCategory': 'FinanceApplication', 'operatingSystem': 'Any', 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}} if k == 'b_tool' else {'@type': 'Article', 'headline': h1, 'isPartOf': PART}, h1=h1, head=hh, og='basics-' + slug)
page('sim', U['sim'], 'Neural Bet Simulator: Kept Or Withdrawn, In Dollars', 'Choose an amount from $100, a monthly result and a period, and see what it would add up to, kept or withdrawn. Your own assumptions, free, nothing stored.', f'<div class="shell">{side("sim")}<div class="mn">{p_sim()}{sources(SRCS["b_tool"][:1] + ("nl", "nw"), N.NOTE)}<section class="next">{btn(U["guide"], "Dashboard")}</section></div></div>', {'@type': 'WebApplication', 'about': NB, 'applicationCategory': 'FinanceApplication', 'operatingSystem': 'Any', 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}}, h1='Neural Bet Simulator', bare=True, og='simulator')
page('ans', U['ans'], 'Neural Bet FAQ: Minimum, Withdrawals, Login, Legit?', 'Is Neural Bet legit? What is the minimum? How long does a withdrawal take? How do I log in? Short, straight answers, each with the page that shows it.', p_ans(), {'@type': 'FAQPage', 'about': NB}, h1='Quick Answers', og='answers', src=('ng', 'nl', 'nf', 'nw', 'nd', 'nt', 'pf', 'k22'), note=N.NOTE, more=HOWTO)

tot = sum(MIN.values())
Q3 = ['What is the minimum deposit?', 'How long does a Neural Bet withdrawal take?', 'How much can I earn with Neural Bet?', 'Can I use Neural Bet in South Africa?']; assert all(q in [f[0] for f in faqs()] for q in Q3)
dash = f'''<div class="dbd"><header class="dh"><div><h1>Neural Bet Dashboard</h1><p data-count>{len(STOPS)} short pages, one tap away</p><span class="seg" aria-hidden="true">{'<i></i>' * len(STOPS)}</span></div><i class="bh" aria-hidden="true"></i></header>
{D.panel(U, ORDER, LINES, tot, TK.link('guide', 'Neural Bet Dashboard', U['guide']), N.vrow('guide'))}
<section class="gp gq" id="quick"><h2 class="gl0">People Ask</h2><ul class="qs">{''.join(f'<li><a href="{U["ans"]}#q{[f[0] for f in faqs()].index(q)+1}">{q}{CHEV}</a></li>' for q in Q3)}<li><a href="{U['ans']}">All {len(faqs())} answers{CHEV}</a></li></ul></section>
<p class="rs"><button type="button" class="alt" data-reset hidden>Clear My Progress</button></p></div>'''
page('guide', U['guide'], 'Neural Bet Dashboard: Every Page In One Place', f'Every Neural Bet page in one place: how it works, the app, deposits and withdrawals, results, risks, terms, and a free simulator. About {tot} minutes.', dash, {'@type': 'CollectionPage', 'about': NB, 'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': s[3], 'url': SITE + U[s[0]]} for i, s in enumerate(STOPS)]}}, h1='Neural Bet Dashboard', bare=True, og='dashboard')

home = f'''<section class="hm0"><div class="tx0"><p class="kick"><i></i>An independent guide, by MTG</p><h1>Neural Bet, <em>Explained In Motion</em></h1><p class="lead">See what it does, how it works and who gets the gain, one moving picture at a time.</p></div><div class="stg free" data-scene="hero" role="img" aria-label="A YES ticket at 48 cents and a NO ticket at 49 cents around Neural Bet\u2019s robot. Together they cost 97 cents."></div><div class="acts">{btn(U['guide'],'Dashboard')}</div></section>'''   # the picture stays above the fold on a phone, and there is one button (MTG, 27 Dec 2026)
page('home', BASE, 'Neural Bet Guide: How It Works, Minimum, Withdrawals', f'What Neural Bet does, how the app works, the $100 minimum, withdrawals, and who gets the gain. {NW} short pages you can watch and touch, free.', home, {'@type': 'WebPage', 'about': NB, 'hasPart': [{'@id': SITE + U[k] + '#page'} for k in ORDER + ['guide', 'sim', 'ans']]}, bare=True, og='home')
