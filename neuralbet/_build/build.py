#!/usr/bin/env python3
"""Builds mtgtribe.com/neuralbet/ (MTG, 26 Dec 2026: "My neuralbet website must be at mtgtribe.com/neuralbet this website is about neuralbet, not primarily
about prediction markets"): a tiny landing page, the dashboard with every page, eleven Neural Bet pages (words in neural.py), three basics, the simulator and the
answers. Run: python3 neuralbet/_build/build.py
Rules: an independent guide, never dressed up as Neural Bet's own site; no referral or join link until there is outside proof (the build stops on one); every
number has a source and a date; both exchanges' fees are always counted; no dashes; calm words (inform, never frighten). Drawings: art.py, scenes.py. One film is not ours, Neural Bet's own app walkthrough, shown at MTG's request (27 Dec 2026): VID in neural.py. Styles
and script: ../nb.css, ../nb.js. The measured gaps come from watch.json (watch.py reads the recording). Facts were checked on ASOF: check them again before changing it."""
import math, hashlib, html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import scenes as S, neural as N, dash as D
SITE, BASE, ASOF, ISO, UPD = 'https://mtgtribe.com', '/neuralbet/', '26 December 2026', '2026-12-27', '27 December 2026'   # ASOF: the facts were checked; UPD, ISO: the pages last changed
W = json.load(open(HERE + '/watch.json'))
esc = html.escape
fee = lambda r, p: r * p * (1 - p)
usd = lambda v: ('\u2212' if v <= -.005 else '') + f'${abs(v):,.2f}'
K, P5, P1 = .07, .05, .01
V = lambda f: hashlib.md5(open(os.path.join(OUT, f), 'rb').read()).hexdigest()[:8]

# ------------------------------------------------------------------ pages
STOPS, BASICS = N.STOPS, N.BASICS
LINES = {s[0]: s[-1] for s in STOPS + BASICS}
U = {k: BASE + s + '/' for k, s, *_ in STOPS}; U.update({k: f'{BASE}basics/{s}/' for k, s, *_ in BASICS}); U.update(tour=U['app'] + '#watch', long=U['io'] + '#long', rec=U['legit'] + '#records', home=BASE, guide=BASE + 'dashboard/', sim=BASE + 'simulator/', ans=BASE + 'answers/')
TOPICS = {  # Polymarket's fee rate (docs.polymarket.com/trading/fees); kw = Kalshi's rate for an order that waits (0.07 x 0.25 on the markets that charge it)
    'btc15': dict(n='Bitcoin, up or down in 5 or 15 minutes', p=P5, kw=0), 'crypto': dict(n='Other crypto questions', p=P1, kw=0), 'sports': dict(n='Sports', p=P5, kw=.0175),
    'elections': dict(n='Elections', p=P5, kw=0), 'econ': dict(n='The economy: rates and inflation', p=P1, kw=.0175), 'weather': dict(n='The weather', p=P1, kw=0),
    'culture': dict(n='Films, music and culture', p=P1, kw=0), 'finance': dict(n='Finance or tech', p=P5, kw=0), 'geo': dict(n='World events (geopolitics)', p=0, kw=0)}
PRESETS = [dict(t='btc15', y=48, n=49, l='Its guide\u2019s example'), dict(t='btc15', y=42, n=55, l='The video\u2019s example'), dict(t='btc15', y=46, n=49, l='A 5\u00a2 gap'), dict(t='btc15', y=52, n=50, l='No gap')]

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'
CHEV = '<svg class="arr" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>'
CALC = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="3" width="14" height="18" rx="2.5"/><path d="M8.5 7.5h7M8.5 12h.01M12 12h.01M15.5 12h.01M8.5 16.5h.01M12 16.5h.01M15.5 16.5h.01"/></svg>'
TICK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 13l4.5 4.5L19 7"/></svg>'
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
    return f'''<p class="lead">A prediction market is a place where people buy and sell tickets on a question that ends in YES or NO. When the answer is known, the winning ticket pays $1.00 and the losing ticket pays $0. Until then, the price moves with what people believe.</p>
<section class="sec" id="try"><h2>Try It At The Bus Stop</h2><p>The 7:00 bus is on its way. The question on the board: <b>will it be on time?</b></p>
<div id="game1"><div class="stage">{S.s1()}</div>
<fieldset class="pick keep" style="margin-top:16px"><legend>1. Pick a ticket</legend><button type="button" class="opt" data-pick="y" aria-pressed="false"><i class="sw y"></i>YES for 48\u00a2</button><button type="button" class="opt" data-pick="n" aria-pressed="false"><i class="sw n"></i>NO for 53\u00a2</button></fieldset>
<fieldset class="pick keep" data-bus-set hidden style="margin-top:16px"><legend>2. Send the bus</legend><button type="button" class="opt" data-bus="on" aria-pressed="false">On time</button><button type="button" class="opt" data-bus="late" aria-pressed="false">Late</button></fieldset>
<div class="say" aria-live="polite">YES pays $1.00 if the bus is on time. NO pays $1.00 if it is late.</div></div>
<p style="margin-top:18px">You can also sell your ticket to someone else before the bus arrives. One thing differs from our stall: on a real exchange nobody behind a counter sets the price. Other buyers and sellers do.</p></section>
<section class="sec" id="who"><h2>Who Decides The Answer?</h2><p>Every question names its judge before you buy: the source that settles it. Four real ones, from Kalshi:</p>
<table class="tb t2"><thead><tr><th scope="col">The question</th><th scope="col">Who settles it</th></tr></thead><tbody>{''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in rows)}</tbody></table></section>
<section class="sec" id="where"><h2>What Are Kalshi And Polymarket?</h2><p>They are two exchanges where these tickets trade. <b>Kalshi</b> is a US exchange overseen by the US regulator CFTC, and it trades in US dollars. <b>Polymarket</b> settles on a blockchain, in digital dollars. A digital dollar is worth about $1.</p><p>Neural Bet says it trades on both. Each one decides which countries may trade.</p><p style="margin-top:14px">{alt(U['how'],'See How Neural Bet Uses Them')}</p></section>'''

def p_price():
    ppl = ''.join(f'<svg viewBox="0 0 32 92" aria-hidden="true"{" class=on" if i < 48 else ""}><use href="#pc{(i*7+i//5)%5}"/></svg>' for i in range(100))
    q = lambda c, n: '<span class="pp4">' + ''.join(f'<svg viewBox="0 0 32 92" aria-hidden="true"><use href="#pc{(i*3+n)%5}"/></svg>' for i in range(n)) + '</span>'
    L = W['live']
    return f'''{S.crowd_symbols()}<p class="lead">Read the price in cents as a chance out of 100. A YES ticket at 48\u00a2 means the crowd puts the chance of YES at about 48%. It is an opinion with money behind it, and the crowd can be wrong.</p>
<section class="sec" id="crowd"><h2>Picture 100 People At The Stop</h2><p>Slide the price and watch who changes sides.</p>
<div class="pan" style="margin-top:14px"><div class="crowd" role="img" aria-label="One hundred people. The number who say YES equals the price of the YES ticket in cents.">{ppl}</div>
<div class="big"><span><i class="sw y"></i>YES <span data-y>48\u00a2</span></span><span>NO <span data-n>52\u00a2</span><i class="sw n"></i></span></div>
<label class="sr" for="chance">Price of the YES ticket in cents</label><input type="range" id="chance" class="y" min="1" max="99" value="48"><p data-words class="mut" aria-live="polite">The crowd is split, close to a coin toss.</p></div></section>
<section class="sec" id="spread"><h2>The Price You See, The Price You Pay</h2><p>Behind every price stand two queues: people offering to sell, and people offering to buy. Polymarket shows you the middle. When you buy at once, you pay the lowest seller.</p>
<div class="book" role="img" aria-label="Example queue. Sellers ask 42 and 40 cents. The screen shows 37 cents. Buyers offer 34 and 32 cents."><div class="sell"><span>Sellers ask</span>{q('s',4)}<b>42\u00a2</b></div><div class="sell"><span>You pay this</span>{q('s',3)}<b>40\u00a2</b></div><div class="midl">The screen shows <b>37\u00a2</b></div><div class="buy"><span>Buyers offer</span>{q('b',5)}<b>34\u00a2</b></div><div class="buy"><span>&nbsp;</span>{q('b',2)}<b>32\u00a2</b></div></div>
<p style="margin-top:16px">The 6\u00a2 between 34\u00a2 and 40\u00a2 is called the <b>spread</b>. Busy questions have a small one.</p></section>
<section class="sec" id="now"><h2>Now Read A Real One</h2><p>One question, one exchange, both tickets. These are the prices you would pay at once.</p>
<div class="pan live" id="live"><b data-lq style="font-size:1.12rem">{L['q']}</b><div class="two"><div><span><i class="sw y"></i>YES</span><b class="num" data-lu>{L['y']}\u00a2</b></div><div><span><i class="sw n"></i>NO</span><b class="num" data-ld>{L['n']}\u00a2</b></div></div><p>Both together: <b data-ls>{L['s']}\u00a2</b></p><div class="st"><i></i><span>Saved from Polymarket on {ASOF}</span></div></div>
<p style="margin-top:16px">On one exchange the pair costs $1.00 or a little more. To find a gap, somebody has to compare two exchanges. That is what Neural Bet says its engine does.</p><p style="margin-top:14px">{alt(U['how'],'See How Neural Bet Works')}</p></section>'''

def gaps():
    """The best moment of each minute: what was left (gold, up) or missing (grey, down) after both fees, in cents a pair."""
    M = W['mins']; lo, hi = min(-3.0, -math.ceil(-min(v for _, v in M))), max(1.0, math.ceil(max(v for _, v in M))); w, h, x0, y1 = 400, 190, 38, 8; y = lambda v: y1 + (hi - max(lo, v)) / (hi - lo) * (h - 34); bw = (w - x0) / len(M)
    bars = ''.join(f'<rect class="{"up" if v > .0005 else "dn"}" x="{x0+i*bw+bw*.12:.2f}" width="{bw*.76:.2f}" y="{min(y(v), y(0)):.2f}" height="{max(1.2, abs(y(v)-y(0))):.2f}"/>' for i, (_, v) in enumerate(M))
    ax = ''.join(f'<text class="ax" x="{x0-7}" y="{y(v)+5:.1f}" text-anchor="end">{t}</text>' for v, t in ((hi if hi > 1 else 1, f'{hi:.0f}\u00a2'), (0, '0'), (lo, f'\u2212{-lo:.0f}\u00a2')))
    st = [0, len(M) // 2, len(M) - 1]; ax += ''.join(f'<text class="ax" x="{x0+(i+.5)*bw:.1f}" y="{h-4}" text-anchor="{a}">{M[i][0]}</text>' for i, a in zip(st, ('start', 'middle', 'end')))
    return (f'<div class="pan gaps" id="gaps" data-m=\'{json.dumps(M)}\' data-g="{x0},{bw:.4f},{w}"><p style="margin:0 0 8px;min-height:0"><b>What was left after fees, at the best moment of each minute</b></p><div class="key"><span style="display:flex;align-items:center;gap:7px"><i class="sw" style="--c:var(--gold)"></i>Something left</span><span style="display:flex;align-items:center;gap:7px"><i class="sw" style="--c:#78878f"></i>Short</span></div>'
            f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="Bars for each minute from {M[0][0]} to {M[-1][0]}. In {sum(v > .0005 for _, v in M)} of {len(M)} minutes there was a moment with something left after both fees.">{bars}<path class="z" d="M{x0},{y(0):.1f} H{w}"/>{ax}<rect class="hit" y="{y1}" height="{h-34}" width="{bw:.2f}" x="0"/></svg><p class="mut" data-read>Touch a bar to read it. Cents a pair, South African time.</p></div>')

def chart():
    g = dict(w=400, x0=42, x1=390, y0=222, y1=20, max=2.0); X = lambda p: g['x0'] + (g['x1'] - g['x0']) * p / 100; Y = lambda v: g['y0'] - (g['y0'] - g['y1']) * v / g['max']
    ln = lambda r, c: f'<path class="ln" stroke="{c}" d="M' + ' L'.join(f'{X(p):.1f},{Y(r*p*(100-p)/100):.1f}' for p in range(0, 101, 2)) + '"/>'
    grid = ''.join(f'<path class="g" d="M{g["x0"]},{Y(v)} H{g["x1"]}"/><text class="ax" x="{g["x0"]-7}" y="{Y(v)+4.5}" text-anchor="end">${v:.2f}</text>'.replace('$0.00', '$0') for v in (0, .5, 1, 1.5, 2))
    xt = ''.join(f'<text class="ax" x="{X(p)}" y="{g["y0"]+20}" text-anchor="middle">{p}\u00a2</text>' for p in (1, 25, 50, 75, 99))
    C = ['#b9b0f2', '#8a7fd6', '#7468c6']; lab = ((1.75, 'Kalshi'), (1.25, 'Polymarket 0.05'), (.25, 'Polymarket 0.01'))
    lb = ''.join(f'<text class="lb" x="{X(50)}" y="{Y(v)-8:.1f}" text-anchor="middle">{t}</text>' for v, t in lab)
    dots = ''.join(f'<circle class="dt" r="6" fill="{c}" cx="{X(48)}" cy="{Y(r*48*52/100):.1f}"/>' for r, c in zip((K, P5, P1), C))
    keys = ''.join(f'<span><i class="sw" style="--c:{c}"></i>{t}<b data-t{i}>{usd(100*fee(r,.48))}</b></span>' for i, (r, c, t) in enumerate(zip((K, P5, P1), C, ('Kalshi, general rate', 'Polymarket, 0.05 rate', 'Polymarket, 0.01 rate'))))
    tb = ''.join(f'<tr><td>{p}\u00a2</td>' + ''.join(f'<td>{usd(100*fee(r,p/100))}</td>' for r in (K, P5, P1)) + '</tr>' for p in (5, 10, 25, 50, 75, 90, 95))
    return (f'<div class="pan"><div class="chart" id="fees" data-g=\'{json.dumps(g)}\'><svg viewBox="0 0 400 250" role="img" aria-label="Fee for 100 tickets by ticket price. All three curves are highest at 50 cents and fall to almost nothing at 1 and 99 cents.">{grid}{xt}{ln(K,C[0])}{ln(P5,C[1])}{ln(P1,C[2])}{lb}<path class="cx" d=""/><line class="cx" x1="{X(48)}" x2="{X(48)}" y1="{g["y1"]}" y2="{g["y0"]}"/>{dots}</svg></div>'
            .replace('<path class="cx" d=""/>', '') + f'<label class="sr" for="feep">Ticket price in cents</label><input type="range" id="feep" min="1" max="99" value="48" style="--c:var(--gold)"><div class="tip" aria-live="off"><b data-tp>100 tickets at 48\u00a2 each</b>{keys}</div>'
            f'<details class="more" style="margin-top:12px"><summary>The same numbers as a table</summary><table class="tb"><thead><tr><th scope="col">Price</th><th scope="col">Kalshi</th><th scope="col">Polymarket 0.05</th><th scope="col">Polymarket 0.01</th></tr></thead><tbody>{tb}</tbody></table></details></div>')

def p_fees():
    kf, pf = 100 * fee(K, .48), 100 * fee(P5, .49)
    be = ''.join(f'<tr><td>{a}\u00a2 and {100-a}\u00a2</td><td>{(K+P5)*a*(100-a)/100:.2f}\u00a2</td><td>{(K+P1)*a*(100-a)/100:.2f}\u00a2</td></tr>' for a in (50, 30, 10))
    return f'''<p class="lead">Both exchanges charge a fee on each ticket you buy at once. It is highest at 50\u00a2 and shrinks toward 1\u00a2 and 99\u00a2. For 100 tickets at 50\u00a2, Kalshi\u2019s general fee is $1.75. Polymarket\u2019s is $1.25 or $0.25, depending on the topic.</p>
<div class="stage" style="margin-top:26px">{S.s4()}</div>
<section class="sec" id="chart"><h2>The Fee On 100 Tickets, At Every Price</h2><p>Slide the price, or touch the chart.</p>{chart()}</section>
<section class="sec" id="sum"><h2>The Sum Behind It</h2><p class="form">Fee for one ticket = rate \u00d7 price \u00d7 (1 \u2212 price)</p>
<table class="tb"><thead><tr><th scope="col">What you buy at once</th><th scope="col">Rate</th></tr></thead><tbody><tr><td>Kalshi, general rate</td><td>0.07</td></tr><tr><td>Polymarket: Bitcoin in 5 or 15 minutes, sports, elections, finance, tech, and topics with no group</td><td>0.05</td></tr><tr><td>Polymarket: other crypto, weather, the economy, culture, mentions, other politics</td><td>0.01</td></tr><tr><td>Polymarket: world events (geopolitics)</td><td>0</td></tr></tbody></table>
<p style="margin-top:16px">Willing to wait for your price instead? Polymarket charges nothing on an order that waits, and most Kalshi markets don\u2019t either. The catch is that a waiting order may never be filled.</p><p>We read every question series in Kalshi\u2019s public data on {ASOF}: 18,341 of 18,356 use the general rate, and 163 also charge orders that wait.</p></section>
<section class="sec" id="receipt"><h2>The Receipt For 48\u00a2 + 49\u00a2</h2><p>100 pairs on the 15 minute Bitcoin question, YES on Kalshi and NO on Polymarket:</p>
<table class="tb"><tbody><tr><td>100 YES tickets at 48\u00a2</td><td>$48.00</td></tr><tr><td>100 NO tickets at 49\u00a2</td><td>$49.00</td></tr><tr><td>Kalshi\u2019s fee</td><td>{usd(kf)}</td></tr><tr><td>Polymarket\u2019s fee</td><td>{usd(pf)}</td></tr><tr><td><b>You pay</b></td><td><b>{usd(97+kf+pf)}</b></td></tr><tr><td><b>The winning side pays</b></td><td><b>$100.00</b></td></tr><tr class="tot"><td>Left for you</td><td>{usd(3-kf-pf)}</td></tr></tbody></table><p style="margin-top:14px">To be exact, a third of one cent. Leave out one of the two fees and the same trade looks like a {usd(3-kf)} profit, so always look for both.</p></section>
<section class="sec" id="need"><h2>How Big Must The Gap Be?</h2><p>Bigger than both fees. This is the gap that only just covers them:</p>
<table class="tb"><thead><tr><th scope="col">Prices near</th><th scope="col">Bitcoin in 15 minutes</th><th scope="col">The weather</th></tr></thead><tbody>{be}</tbody></table></section>
<section class="sec" id="around"><h2>The Costs Around The Trade</h2><p>Tickets are only part of it. Your bank or card may charge you to send dollars, a network may charge to move them, and a bot or platform may keep a share of the profit. Many countries tax what is left. The simulator has a place for each of the first three.</p><p>{alt(U['sim'],'Add Them In The Simulator')}</p></section>'''

def p_sim():
    o = lambda s: ''.join(f'<option value="{k}"{" selected" if k == s else ""}>{v["n"]}</option>' for k, v in TOPICS.items())
    kf, pf = fee(P5, .48), fee(K, .49)
    wait = lambda i, l: f'<div class="fld"><label for="{i}">{l}</label><select id="{i}"><option value="t">Buy at once</option><option value="w">Wait for my price</option></select></div>'
    r = lambda k, l, z='', b='': f'<tr{z}><td>{l}</td><td data-r="{k}">{b}</td></tr>'
    e = lambda k, t, s: f'<li><b>{t}</b><span class="v num" data-e="{k}"></span><small>{s}</small></li>'
    topics = json.dumps({k: dict(p=v['p'], kw=v['kw']) for k, v in TOPICS.items()})
    return f'''<p class="lead" style="text-align:center">Put in two prices. See both fees, Neural Bet\u2019s half, your half, and every way it can end.</p>
<div id="sim" data-topics='{topics}' data-pre='{json.dumps([{k: p[k] for k in "tyn"} for p in PRESETS])}'>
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
<section class="sec" id="ends"><h2>Every Way It Can End</h2><ul class="ends">{e('ok','Both bought, both exchanges agree','The plan. The answer itself doesn\u2019t matter.')}{e('y1','Only YES was bought, and the answer is YES','The other side sold out or moved. You were lucky.')}{e('y0','Only YES was bought, and the answer is NO','The same mishap, the other way.')}{e('n1','Only NO was bought, and the answer is NO','One ticket is a bet, whichever one it is.')}{e('n0','Only NO was bought, and the answer is YES','Selling the ticket early can return part of this.')}{e('b2','The exchanges disagree, and both tickets win','Two sources, two answers, this time in your favour.')}{e('b0','The exchanges disagree, and both tickets lose','The reason to read both sets of rules first.')}</ul><p style="margin-top:16px">{alt(U['risk'],'See These Four Moments Drawn Out')}</p></section></div>
<section class="sec" id="how"><h2>How It Works Things Out</h2><p>Each fee is rate \u00d7 price \u00d7 (1 \u2212 price) for every ticket. Kalshi\u2019s general rate is 0.07. Polymarket\u2019s rate follows the topic you choose: 0.05, 0.01 or 0. It rounds to the cent on screen, and it can\u2019t see today\u2019s prices, so copy them from the two exchanges. It is a practice tool: it doesn\u2019t predict anything.</p></section>'''

GLOSS = [('Arbitrage', 'Buying the same thing in two places whose prices don\u2019t match, and keeping the difference.'), ('Pair', 'One YES ticket and one NO ticket on the same question. Together they pay $1.00.'), ('Market Terms', 'The conditions of the loan itself, shown in the app. They come first when documents differ.'), ('ULENDY', 'The lending program between your wallet and the company that borrows.'), ('Ticket', 'What this guide calls one share (Polymarket) or one contract (Kalshi). It pays $1.00 or $0.'), ('Settlement', 'The moment the answer becomes official and the winning tickets are paid.'), ('Settlement source', 'The judge: the website, index or agency whose number decides the answer.'), ('Order book', 'The two queues behind a price: everyone offering to buy, and everyone offering to sell.'), ('Bid', 'The highest price a buyer is offering right now.'), ('Ask', 'The lowest price a seller will take right now. It is what you pay when you buy at once.'), ('Spread', 'The difference between the bid and the ask.'), ('Taker', 'Someone who buys or sells at once, at a price already on offer. Takers pay the fee.'), ('Maker', 'Someone who names a price and waits. Usually no fee, and no promise that it fills.'), ('Fill', 'When your order is matched and you own the ticket. An order can be filled in part.'), ('Limit', 'The highest price you agree to pay. The order never goes past it.'), ('Gap', '$1.00 minus the cost of the pair. It has to be bigger than both fees.'), ('USDC', 'A digital dollar on a blockchain, worth about $1.')]
faqs = lambda: N.faqs(ASOF)
def p_ans():
    f = ''.join(f'<details name="faq" id="q{i+1}"><summary>{q}</summary><div><p>{a}</p>{f"<p><a href={U[k]}>{N.LINKS[k]}</a></p>" if k else ""}</div></details>' for i, (q, a, k) in enumerate(faqs()))
    return f'''<section class="sec faq" style="padding-top:26px" id="questions"><h2 class="sr">Questions</h2>{f}</section>
<section class="sec" id="words"><h2>The Words, In Plain English</h2><dl class="glo">{''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in GLOSS)}</dl></section>
<section class="next"><p>Something still not clear? Ask in the group. Someone will help you.</p>{btn('/group','Join The MTG TRIBE Free')}<div>{alt(U['guide'],'Back To The Dashboard')}<button type="button" class="alt" data-share><span>Share This Guide</span></button></div></section>'''

# ------------------------------------------------------------------ the frame around every page
SRC = {
    'pf': ('https://docs.polymarket.com/trading/fees', 'Polymarket: trading fees'), 'pr': ('https://docs.polymarket.com/concepts/resolution', 'Polymarket: how markets are settled'), 'pp': ('https://docs.polymarket.com/concepts/prices-orderbook', 'Polymarket: prices and the order book'), 'pg': ('https://docs.polymarket.com/api-reference/geoblock', 'Polymarket: restricted countries'),
    'k22': ('https://cftc.gov/filings/orgrules/rule091222kexdcm003.pdf', 'Kalshi\u2019s fee formula, filed with the CFTC in September 2022'), 'ks': ('https://kalshi.com/fee-schedule', 'Kalshi\u2019s current fee schedule (open it in a browser: it can\u2019t be read automatically)'), 'ka': ('https://api.elections.kalshi.com/trade-api/v2/series/KXBTC15M', 'Kalshi\u2019s public data: fee type and settlement source of each question series'), 'kh': ('https://help.kalshi.com/en/articles/13823805-fees', 'Kalshi help: fees'), 'kd': ('https://docs.kalshi.com/api-reference/market/get-series', 'Kalshi: what each fee type means'),
    'fs': ('https://www.fsca.co.za/Entity-Persons-Search/?iframe_target=financial-services-providers', 'FSCA: search for a provider'), 'fc': ('https://www.fca.org.uk/consumers/fca-firm-checker', 'FCA Firm Checker')}
SRC.update(N.SRC)
def sources(keys, note='Fees and rules change, so look at the exchange\u2019s own page before you trade.'): return f'<details class="src"><summary>Where these facts come from</summary><p>Checked on {ASOF}. {note}</p><ul>' + ''.join(f'<li><a href="{SRC[k][0]}" rel="noopener" target="_blank">{SRC[k][1]}</a></li>' for k in keys) + '</ul></details>'
ORDER = [k for k, *_ in STOPS]; LAST = len(STOPS) - 1; NW = {10: 'Ten', 11: 'Eleven', 12: 'Twelve'}[len(STOPS)]
TRIBE = '<p style="margin-top:22px">We learn best when we teach others. Learn with us, and pass it on.</p><div><a class="alt" href="/group">Join The MTG TRIBE Free</a></div>'
def dock(cur):
    I = {'home': '<path d="M4 11l8-7 8 7v8.5a.5.5 0 0 1-.5.5H14v-6h-4v6H4.5a.5.5 0 0 1-.5-.5z"/>', 'guide': '<rect x="4" y="4" width="7" height="7" rx="2"/><rect x="13" y="4" width="7" height="7" rx="2"/><rect x="4" y="13" width="7" height="7" rx="2"/><rect x="13" y="13" width="7" height="7" rx="2"/>', 'old': '<circle cx="6" cy="5" r="2"/><circle cx="6" cy="19" r="2"/><path d="M6 7v10M11 5h9M11 12h9M11 19h9"/>', 'legit': '<rect x="5" y="4" width="14" height="17" rx="2.5"/><path d="M9 3h6v3H9zM8.5 13l2.5 2.5 4.5-5"/>', 'ans': '<path d="M4 5h16v11H10l-5 4v-4H4z"/><path d="M10 9.2a2 2 0 1 1 2.6 2c-.5.2-.6.5-.6 1"/>'}
    a = lambda k, t, u: f'<a href="{U[u]}"{" aria-current=page" if cur == k else ""}><svg viewBox="0 0 24 24" aria-hidden="true">{I[k]}</svg>{t}</a>'
    return f'<nav class="dock" aria-label="Guide"><div>{a("home","Home","home")}{a("guide","Dashboard","guide")}<a class="mid" href="{U["sim"]}"{" aria-current=page" if cur == "sim" else ""}><span>{CALC}</span>Simulator</a>{a("legit","Legit?","legit")}{a("ans","Answers","ans")}</div></nav>'
TOPB = lambda k: '' if k == 'guide' else '<button type="button" class="mbtn" data-menu aria-haspopup="dialog"><i aria-hidden="true"></i><span>Menu</span></button>'   # the dashboard is the menu
def menu(cur): return '' if cur == 'guide' else D.menu(U, ORDER, LINES, sum(MIN.values()), cur)
FOOT = f'<footer class="foot"><div><nav aria-label="Footer"><a href="{U["guide"]}">The Dashboard</a><a href="{U["sim"]}">Simulator</a><a href="{U["legit"]}">Is It Legit?</a><a href="{U["ans"]}">Answers</a><a href="/">MTG TRIBE</a><a href="/disclaimer/">Disclaimer</a></nav><p>An independent guide, not Neural Bet\u2019s website. MTG has an affiliate account with Neural Bet. There is no referral link here.</p><p>For learning, not financial advice. You can lose the money you put in. Last updated {UPD}.</p><p class="sig">MTG \U0001F451 | Your Digital Architect</p></div></footer>'

# ---- the app walkthrough: which file each page plays, the pop-up phone, and what search engines are told about it
_M = 'https://media.mtgtribe.com/neuralbet/media/' + N.VID['name']; VSRC, VLITE = f"{_M}.mp4?v={N.VID['v']}", f"{_M}-lite.mp4?v={N.VID['lv']}"; N.VID['src'] = VSRC; VIMG = f"{BASE}img/{N.VID['name']}-"
_v = dict(t='Neural Bet app walkthrough', bar='Neural Bet app walkthrough', d=N.VID['d'], o='v', s=VSRC, l=VLITE, p=VIMG + 'poster.webp')
PSYM = lambda i, p: f'<symbol id="{i}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="{p}"/></symbol>'
PIC = lambda i, c='ic': f'<svg class="{c}" aria-hidden="true" focusable="false"><use href="#{i}"/></svg>'
SHEET = (f'<svg width="0" height="0" style="position:absolute" aria-hidden="true">{PSYM("i-max", "M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7")}{PSYM("i-min", "M4 14h6v6M20 10h-6V4M14 10l7-7M3 21l7-7")}{PSYM("i-x", "M6 6l12 12M18 6L6 18")}</svg>'
         f'<div class="sheet player" id="player" role="dialog" aria-modal="true" aria-label="Video player" hidden><div class="sheet-in"><div class="pl pl-v" id="pl-pop"><div class="pl-dev"><div class="pl-bar"><span class="pl-l"><span class="pl-tx"></span><button type="button" class="pl-b pl-max" data-pl-max aria-label="Full Screen">{PIC("i-max", "ic i-max")}{PIC("i-min", "ic i-min")}<span class="t t-max">Full Screen</span><span class="t t-min">Exit Full Screen</span></button></span>'
         f'<i class="pl-cam" aria-hidden="true"></i><span class="pl-r"><span class="pl-tx"></span><button type="button" class="pl-b pl-x" data-pl-x aria-label="Close the video"><span class="t">Close</span>{PIC("i-x")}</button></span></div><div class="pl-scr"></div></div><i class="pl-deck" aria-hidden="true"><i></i></i></div></div></div>'
         f'<script>window.MTGV={json.dumps({"app": _v, "now": _v}, separators=(",", ":"))}</script>')
R = lambda f: hashlib.md5(open(os.path.join(os.path.dirname(OUT), f), 'rb').read()).hexdigest()[:8]
PCSS = f'<link rel="stylesheet" href="/assets/tribe/mtg-player.css?v={R("assets/tribe/mtg-player.css")}">'; PJS = f'<script src="/assets/tribe/mtg-player.js?v={R("assets/tribe/mtg-player.js")}" defer></script><script src="/assets/video-return.js?v={R("assets/video-return.js")}" defer></script>'
_c = [(0, 'Welcome')] + N.MOMENTS
VOBJ = [{'@type': 'VideoObject', '@id': SITE + U['app'] + '#video', 'name': N.VID['t'], 'description': N.VID['desc'], 'thumbnailUrl': [SITE + VIMG + 'cover-1280.jpg'], 'uploadDate': N.VID['up'], 'duration': N.VID['iso'], 'contentUrl': VSRC, 'url': SITE + U['app'], 'inLanguage': 'en', 'isFamilyFriendly': True, 'creator': {'@type': 'Organization', 'name': 'Neural Bet', 'url': N.HOME},
         'hasPart': [{'@type': 'Clip', 'name': t, 'startOffset': a, 'endOffset': _c[i + 1][0] if i + 1 < len(_c) else N.VID['sec'], 'url': f'{SITE}{U["app"]}?t={a}'} for i, (a, t) in enumerate(_c)]}]

segs = lambda i: ''.join('<i class="' + ('on' if j < i else 'now' if j == i else '') + '"></i>' for j in range(len(STOPS)))
def page(key, url, title, desc, body, ld, cur=None, h1='', stop=False, og='home', src=(), bare=False, note=None, more=()):
    assert len(title) <= 60, (len(title), title); assert len(desc) <= 160, (len(desc), url)
    i = ORDER.index(key) if stop else -1; O = f'{SITE}/assets/og/neuralbet-{og}.jpg'; so = (lambda: sources(src, note) if note else sources(src)) if src else (lambda: '')
    if stop:
        ar = lambda k, t, rel, p: f'<a class="pa" href="{U[k]}" rel="{rel}" aria-label="{t}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{p}"/></svg></a>'
        L = ar(ORDER[i-1], f'Page before: {STOPS[i-1][3]}', 'prev', 'M15 5l-7 7 7 7') if i else ar('guide', 'The dashboard', 'prev', 'M15 5l-7 7 7 7'); R = ar(ORDER[i+1], f'Next page: {STOPS[i+1][3]}', 'next', 'M9 5l7 7-7 7') if i < LAST else ar('sim', 'The simulator', 'next', 'M9 5l7 7-7 7')
        bar = lambda name: f'<nav class="pgn" aria-label="{name}">{L}<a class="pm" href="{U["guide"]}"><span>Page {i+1} of {len(STOPS)}</span><span class="seg" aria-hidden="true">{segs(i)}</span></a>{R}</nav>'   # at the top and again at the bottom of every page (MTG, 26 Dec 2026)
        tease, go = N.NEXT[key]; last = i == LAST                                      # one open question, then the button that answers it
        nxt = btn(U['sim'], go, '', CALC) if last else btn(U[ORDER[i+1]], go, f'aria-label="{esc(go)}. Next page: {esc(STOPS[i+1][3])}"')
        end = f'<section class="next"><p>{tease}</p>{nxt}{bar("Pages, at the end")}{TRIBE if last else ""}</section>'
        body = f'{bar("Pages")}<div class="wrap"><header class="head"><h1>{h1}</h1></header><div style="height:14px"></div>{body}{so()}{end}</div>'
    elif not bare:
        body = f'<div class="wrap"><header class="head"><h1>{h1}</h1></header><div style="height:12px"></div>{body}{so()}</div>'
    crumbs = [('MTG TRIBE', SITE + '/'), ('Neural Bet Guide', SITE + BASE)] + ([] if url == BASE else [(h1, SITE + url)])
    graph = [dict(ld, **{'@id': SITE + url + '#page', 'url': SITE + url, 'name': title, 'description': desc, 'inLanguage': 'en-ZA', 'dateModified': ISO, 'datePublished': '2026-12-26', 'image': O, 'isAccessibleForFree': True, 'author': {'@type': 'Person', 'name': 'MTG', 'url': SITE + '/'}, 'publisher': {'@type': 'Organization', 'name': 'MTG TRIBE', 'url': SITE + '/', 'logo': SITE + '/assets/icon-512.png'}}),
             {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': j + 1, 'name': n, 'item': u} for j, (n, u) in enumerate(crumbs)]}]
    graph += more
    if url == U['ans']: graph[0]['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a, _ in faqs()]; graph.append({'@type': 'DefinedTermSet', 'name': 'Neural Bet words in plain English', 'hasDefinedTerm': [{'@type': 'DefinedTerm', 'name': a, 'description': b} for a, b in GLOSS]})
    vid = 'data-play="' in body
    H = f'''<!DOCTYPE html>
<html lang="en-ZA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<link rel="canonical" href="{SITE}{url}">
<meta property="og:type" content="{"website" if url == BASE else "article"}"><meta property="og:site_name" content="MTG TRIBE"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{SITE}{url}">
<meta property="og:image" content="{O}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{esc(h1 or 'Neural Bet, Explained')}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{O}">
<meta name="theme-color" content="#07151c"><link rel="icon" href="/assets/favicon-32.png?v=2" sizes="32x32"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=2">
<link rel="preload" href="{BASE}fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{BASE}fonts/hanken.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{BASE}nb.css?v={V('nb.css')}">{PCSS if vid else ''}</head>
<body data-order="{' '.join(ORDER)}"{f' data-stop="{key}"' if stop else ''}><a class="skip" href="#main">Skip to the page</a>
<header class="top"><div><a class="brand" href="{BASE}"><img src="/mint/img/mtg-tribe-logo-96.webp" width="36" height="36" alt="MTG TRIBE"><span><b>Neural Bet Guide</b><small>Independent, by MTG</small></span></a><span class="fw"><a class="face" href="/dashboard/" aria-label="MTG\u2019s dashboard"><img src="/parity/img/mtg-face-96.webp" width="40" height="40" alt=""></a></span>{TOPB(key)}</div></header>
<main id="main">{body}</main>
{FOOT}{dock(cur or key)}{menu(cur or key)}
{SHEET if vid else ''}<script src="{BASE}nb.js?v={V('nb.js')}" defer></script>{PJS if vid else ''}<script src="/assets/updown.js?v=1" defer></script>
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False)}</script></body></html>'''
    bad = re.search('[\u2013\u2014]', H); assert not bad, (url, H[max(0, bad.start()-60):bad.start()+40])
    assert not re.search(r'ref317|neuralbettingbot|[?&](ref|start)=', H, re.I), url
    assert H.count('<h1') == 1, url
    f = os.path.join(OUT, url[len(BASE):], 'index.html'); os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w').write(H)
    words = len(re.sub(r'<[^>]+>', ' ', re.sub(r'<(svg|script|details|dialog)\b.*?</\1>', ' ', body, flags=re.S)).split())
    print(f'{url:58}{len(H)//1024:4} KB {words:5} words  title {len(title)}, description {len(desc)}'); return words

X = dict(S=S, U=U, alt=alt, dbar=dbar, gaps=gaps, fee=fee, usd=usd, asof=ASOF, W=W, TICK=TICK); PG = N.Pages(X); PART = {'@id': SITE + BASE + '#page'}
NB = {'@type': 'Thing', 'name': 'Neural Bet', 'alternateName': ['NeuralBet', 'Neural Bet arbitrage'], 'url': N.HOME, 'description': 'An automated prediction market arbitrage service used through Telegram.'}
SRCS = dict(what=('ng', 'nl'), how=('ng', 'pf', 'k22', 'ka'), app=('ng', 'nl', 'nd'), money=('ng', 'nl'), io=('ng', 'nt', 'nl'), split=('ng', 'nl', 'nd'), results=('nw', 'ng'), nums=('ng', 'nl', 'nt', 'nw'), risk=('ng', 'nl', 'ka', 'pr', 'pf', 'k22'), terms=('nl', 'ng'), legit=('ng', 'nl', 'nw'), b_what=('ka', 'pr', 'pg'), b_price=('pp',), b_fees=('pf', 'k22', 'ks', 'ka', 'kd', 'kh'))
bare_t = lambda x: re.sub('<[^>]+>', '', x)
HOWTO = [{'@type': 'HowTo', 'name': n, 'step': [{'@type': 'HowToStep', 'position': i + 1, 'name': bare_t(a), 'text': bare_t(b)} for i, (a, b) in enumerate(L)]} for n, L in (('How to deposit crypto on Neural Bet', N.DEP), ('How to withdraw from Neural Bet', N.WDR))]
MIN = {}
for k, slug, sh, h1, t, dsc, one in STOPS * 2:                                       # twice: the menu says how many minutes they all take
    n = page(k, U[k], t, dsc, getattr(PG, k)(), {'@type': 'Article', 'headline': h1, 'about': NB, 'isPartOf': PART, 'position': ORDER.index(k) + 1}, h1=h1, stop=True, og=slug, src=SRCS[k], note=N.NOTE, more=HOWTO if k == 'io' else VOBJ if k == 'app' else ())
    MIN[k] = max(1, round(n / 220 + .3))
nb3 = dict(b_what=p_what, b_price=p_price, b_fees=p_fees)
for i, (k, slug, h1, t, dsc, one) in enumerate(BASICS):
    nx = btn(U[BASICS[i+1][0]], f'Next: {BASICS[i+1][2]}') if i < 2 else btn(U['how'], 'See How Neural Bet Works')
    page(k, U[k], t, dsc, nb3[k]() + sources(SRCS[k]) + f'<section class="next">{nx}<div>{alt(U["guide"], "The Dashboard")}</div></section>', {'@type': 'Article', 'headline': h1, 'isPartOf': PART}, h1=h1, og='basics-' + slug)
page('sim', U['sim'], 'Neural Bet Simulator: Every Fee, And Your Half', 'Put in a YES and a NO price and see both exchange fees, Neural Bet\u2019s half, your half, and every way a trade can end. Free, and nothing is stored.', p_sim(), {'@type': 'WebApplication', 'about': NB, 'applicationCategory': 'FinanceApplication', 'operatingSystem': 'Any', 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}}, h1='Neural Bet Simulator', og='simulator', src=('ng', 'pf', 'k22', 'ks', 'ka', 'kd'))
page('ans', U['ans'], 'Neural Bet FAQ: Minimum, Withdrawals, Login, Legit?', 'Is Neural Bet legit? What is the minimum? How long does a withdrawal take? How do I log in? Short, straight answers, each with the page that shows it.', p_ans(), {'@type': 'FAQPage', 'about': NB}, h1='Quick Answers', og='answers', src=('ng', 'nl', 'nw'))

tot = sum(MIN.values())
Q3 = ['What is the minimum deposit?', 'How long does a Neural Bet withdrawal take?', 'How much can I earn with Neural Bet?', 'Can I use Neural Bet in South Africa?']; assert all(q in [f[0] for f in faqs()] for q in Q3)
dash = f'''{D.sky()}<div class="dbd"><header class="dh"><div><h1>Neural Bet Dashboard</h1><p data-count>{len(STOPS)} short pages, one tap away</p><span class="seg" aria-hidden="true">{'<i></i>' * len(STOPS)}</span></div>{S.botface()}</header>
{D.panel(U, ORDER, LINES, tot)}
<section class="gp gq" id="quick"><h2 class="gl">People Ask</h2><ul class="qs">{''.join(f'<li><a href="{U["ans"]}#q{[f[0] for f in faqs()].index(q)+1}">{q}{CHEV}</a></li>' for q in Q3)}<li><a href="{U['ans']}">All {len(faqs())} answers{CHEV}</a></li></ul></section>
<p class="rs"><button type="button" class="alt" data-reset hidden>Clear My Progress</button></p></div>'''
page('guide', U['guide'], 'Neural Bet Dashboard: Every Page In One Place', f'Every Neural Bet page in one place: how it works, the app, deposits and withdrawals, results, risks, terms, and a free simulator. About {tot} minutes.', dash, {'@type': 'CollectionPage', 'about': NB, 'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': s[3], 'url': SITE + U[s[0]]} for i, s in enumerate(STOPS)]}}, h1='Neural Bet Dashboard', bare=True, og='dashboard')

steps = ['The robot is Neural Bet\u2019s engine. It buys a <b>YES</b> ticket on Polymarket for <b>48\u00a2</b>.', 'It buys a <b>NO</b> ticket on Kalshi for <b>49\u00a2</b>. Together they cost <b>97\u00a2</b>.', 'When both exchanges give the same answer, one ticket pays <b>$1.00</b>. That is a <b>3\u00a2</b> gap.', 'Then both exchanges take their fee: <b>1.25\u00a2</b> and <b>1.75\u00a2</b>.', 'This is the example in Neural Bet\u2019s own guide. With both fees in, <b>one cent is left on 300 pairs</b>.']
home = f'''<section class="hero"><div class="tx"><h1>Neural Bet, Explained</h1><p class="lead">See what it does with your money, who gets the gain, and what is proven so far. {NW} short pages in plain words, free to read.</p><div class="acts">{btn(U['guide'],'Open The Dashboard')}{alt(U['sim'],'Try The Simulator')}</div></div>{S.nhero()}{S.nhero_phone()}</section>
<div class="wrap"><section class="sec" id="gap"><h2>Neural Bet In 15 Seconds</h2><div class="pan" id="story" style="margin-top:16px" data-steps='{esc(json.dumps(steps, ensure_ascii=False), quote=True)}'><div class="say" style="margin:0 0 18px;min-height:5.6em" aria-live="off">{steps[-1]}</div>{dbar(.48,.49,fee(P5,.48),fee(K,.49),'Polymarket','Kalshi')}<p style="margin:14px 0 0"><button type="button" class="alt" data-again hidden>Play It Again</button></p></div></section>{N.records(TICK)}</div>'''
page('home', BASE, 'Neural Bet Guide: How It Works, Minimum, Withdrawals', f'What Neural Bet does, how the app works, the $100 minimum, withdrawals, who gets the gain, the risks and the proof so far. {NW} short pages, free.', home, {'@type': 'WebPage', 'about': NB, 'hasPart': [{'@id': SITE + U[k] + '#page'} for k in ORDER + ['guide', 'sim', 'ans']]}, bare=True, og='home')
