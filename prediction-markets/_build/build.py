#!/usr/bin/env python3
"""Builds mtgtribe.com/prediction-markets/ (MTG, 26 Dec 2026: "Build that guide"): a tiny landing page, the guide (dashboard), six stops,
the simulator and the answers. Run: python3 prediction-markets/_build/build.py
Rules: no sign-up link to any exchange, bot or programme; every number has a source and a date; both exchanges'
fees are always counted; a facts page about one company (neural.py) uses only that company's own documents and carries no referral link; no dashes; calm words (inform, never frighten). Drawings: art.py, scenes.py. Styles and script: ../pm.css, ../pm.js.
The measured gaps come from watch.json (watch.py reads the recording). Facts were checked on ASOF: check them again before changing it."""
import math, hashlib, html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import scenes as S, neural as NBP
SITE, BASE, ASOF, ISO = 'https://mtgtribe.com', '/prediction-markets/', '26 December 2026', '2026-12-26'
W = json.load(open(HERE + '/watch.json'))
esc = html.escape
fee = lambda r, p: r * p * (1 - p)
usd = lambda v: ('\u2212' if v <= -.005 else '') + f'${abs(v):,.2f}'
K, P5, P1 = .07, .05, .01
V = lambda f: hashlib.md5(open(os.path.join(OUT, f), 'rb').read()).hexdigest()[:8]

# ------------------------------------------------------------------ pages
STOPS = [  # key, slug, short name, H1, title tag, description, one line on the route
    ('what', 'what-is-a-prediction-market', 'What Is It?', 'What Is A Prediction Market?', 'What Is A Prediction Market? A Simple Explanation', 'A prediction market sells YES and NO tickets on a question. The right one pays $1.00, the other pays $0. Try it at a bus stop, in two minutes.', 'Pick a ticket, send the bus, see what it pays.'),
    ('price', 'how-to-read-prices', 'Read A Price', 'How Do You Read A Price?', 'How To Read Prediction Market Prices: Cents Are Chances', 'A YES ticket at 48\u00a2 means the crowd sees a 48% chance. See it as 100 people, learn what the spread is, and read a real price live.', 'Why 48\u00a2 means a 48% chance.'),
    ('arb', 'what-is-arbitrage', 'Arbitrage', 'What Is Arbitrage?', 'What Is Prediction Market Arbitrage? Worked Example', 'Buy YES on one exchange and NO on another for less than $1.00 together. Move the two prices yourself, and see the gaps we measured for real.', 'Two stalls, two tickets, one dollar.'),
    ('fees', 'fees', 'Every Fee', 'What Fees Do You Pay?', 'Kalshi And Polymarket Fees Explained, With A Fee Chart', 'What Kalshi and Polymarket charge on 100 tickets at every price, the formula behind it, and how big a gap must be before anything is left.', 'Where a 3\u00a2 gap goes.'),
    ('risk', 'is-it-risk-free', 'Is It Risk Free?', 'Is It Risk Free?', 'Is Prediction Market Arbitrage Risk Free? 4 Checks', 'No. Both tickets must be bought, and both exchanges must give the same answer. Four moments that change the sum, in dollars, and one check for each.', 'Four moments, in dollars, and a check for each.'),
    ('check', 'check-a-platform', 'Check A Platform', 'How Do You Check A Platform Or Bot?', 'How To Check An Arbitrage Bot Or Platform: 8 Questions', 'Eight questions for any bot, app or programme that says it does arbitrage for you, how to check each answer, and a message you can copy and send.', '8 questions to ask before any money leaves your hand.'),
]
U = {k: BASE + s + '/' for k, s, *_ in STOPS}; U.update(home=BASE, guide=BASE + 'dashboard/', sim=BASE + 'simulator/', ans=BASE + 'answers/', nb=BASE + 'what-is-neural-bet/')
TOPICS = {  # Polymarket's fee rate (docs.polymarket.com/trading/fees); kw = Kalshi's rate for an order that waits (0.07 x 0.25 on the markets that charge it)
    'btc15': dict(n='Bitcoin, up or down in 5 or 15 minutes', p=P5, kw=0), 'crypto': dict(n='Other crypto questions', p=P1, kw=0), 'sports': dict(n='Sports', p=P5, kw=.0175),
    'elections': dict(n='Elections', p=P5, kw=0), 'econ': dict(n='The economy: rates and inflation', p=P1, kw=.0175), 'weather': dict(n='The weather', p=P1, kw=0),
    'culture': dict(n='Films, music and culture', p=P1, kw=0), 'finance': dict(n='Finance or tech', p=P5, kw=0), 'geo': dict(n='World events (geopolitics)', p=0, kw=0)}
PRESETS = [dict(t='btc15', y=48, n=49, l='A gap the fees eat'), dict(t='weather', y=42, n=55, l='A gap that survives'), dict(t='sports', y=52, n=50, l='No gap')]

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
<section class="sec" id="where"><h2>What Are Kalshi And Polymarket?</h2><p>They are two exchanges where these tickets trade. <b>Kalshi</b> is a US exchange overseen by the US regulator CFTC, and it trades in US dollars. <b>Polymarket</b> settles on a blockchain, in digital dollars. A digital dollar is worth about $1.</p><p>This guide uses both as examples and has no sign-up link to either one. Each decides which countries may trade, so read its current list first.</p></section>'''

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
<p style="margin-top:16px">On one exchange the pair costs $1.00 or a little more. To find a gap, people compare two exchanges. That is the next stop.</p></section>'''

def p_arb():
    n, a, b, best = W['n'], W['under'], W['after'], W['best_left']
    pct = lambda v: f'{v/n*100:.0f}%'
    return f'''<p class="lead">Arbitrage means buying the same thing in two places whose prices don\u2019t match, and keeping the difference. In prediction markets you buy YES on one exchange and NO on another. If the two cost less than $1.00 together, the gap is what you have before fees.</p>
<section class="sec" id="try"><h2>Move The Two Prices</h2><p>Two stalls, one bus, one question. Buy YES at the first and NO at the second.</p>
<div id="game3"><div class="stage" style="margin-top:14px">{S.s3()}</div><div class="pan" style="margin-top:14px"><div class="sl y"><label for="p3y"><span><i class="sw y"></i>YES at stall one</span></label><output>48\u00a2</output><input type="range" id="p3y" min="1" max="99" value="48"></div><div class="sl n"><label for="p3n"><span><i class="sw n"></i>NO at stall two</span></label><output>49\u00a2</output><input type="range" id="p3n" min="1" max="99" value="49"></div>{dbar(.48,.49,0,0,rows=False)}<div class="say" aria-live="polite">The pair costs <b>97\u00a2</b>. One of the two pays <b>100\u00a2</b>. That leaves a <b>3\u00a2</b> gap before fees.</div></div></div></section>
<section class="sec" id="win"><h2>Does It Matter Which Ticket Wins?</h2><p>Not when you hold both. One pays $1.00, the other pays $0, and you get $1.00 back either way.</p>
<table class="tb"><thead><tr><th scope="col">The bus is</th><th scope="col">YES pays</th><th scope="col">NO pays</th><th scope="col">You get</th></tr></thead><tbody><tr><td>On time</td><td>$1.00</td><td>$0</td><td><b>$1.00</b></td></tr><tr><td>Late</td><td>$0</td><td>$1.00</td><td><b>$1.00</b></td></tr></tbody></table><p style="margin-top:14px">This holds while both stalls give the same answer. <a href="{U['risk']}">Stop 5</a> shows what happens when they don\u2019t.</p></section>
<section class="sec" id="real"><h2>How Big Are The Gaps, Really?</h2><p>We measured. On {ASOF} we read the live prices of the same 15 minute Bitcoin question on Kalshi and Polymarket every 15 seconds for {W['span']}, and took the cheaper way to buy YES on one and NO on the other.</p>
<table class="tb"><thead><tr><th scope="col">What we saw</th><th scope="col">Readings</th><th scope="col">Share</th></tr></thead><tbody><tr><td>Both prices available</td><td>{n}</td><td>100%</td></tr><tr><td>Pair under $1.00, before fees</td><td>{a}</td><td>{pct(a)}</td></tr><tr><td><b>Anything left after both fees</b></td><td><b>{b}</b></td><td><b>{pct(b)}</b></td></tr></tbody></table>
{gaps()}<p style="margin-top:16px">{W['line']} These were prices on a screen, not trades: nobody tested whether both tickets could still be bought. It was one question type over one morning, so another day can look different.</p></section>
<section class="sec" id="bot"><h2>What Does An Arbitrage Bot Do?</h2><p>It does the walking. A bot reads both exchanges all day, adds up the prices and the fees, and buys both tickets when something is still left. It is faster than a person. It can\u2019t make the gaps bigger than they are, and it shares them with everyone else watching the same prices.</p></section>'''

def gaps():
    """The best moment of each minute: what was left (gold, up) or missing (grey, down) after both fees, in cents a pair."""
    M = W['mins']; lo, hi = min(-3.0, -math.ceil(-min(v for _, v in M))), max(1.0, math.ceil(max(v for _, v in M))); w, h, x0, y1 = 400, 190, 38, 8; y = lambda v: y1 + (hi - max(lo, v)) / (hi - lo) * (h - 34); bw = (w - x0) / len(M)
    bars = ''.join(f'<rect class="{"up" if v > .0005 else "dn"}" x="{x0+i*bw+bw*.12:.2f}" width="{bw*.76:.2f}" y="{min(y(v), y(0)):.2f}" height="{max(1.2, abs(y(v)-y(0))):.2f}"/>' for i, (_, v) in enumerate(M))
    ax = ''.join(f'<text class="ax" x="{x0-7}" y="{y(v)+5:.1f}" text-anchor="end">{t}</text>' for v, t in ((hi if hi > 1 else 1, f'{hi:.0f}\u00a2'), (0, '0'), (lo, f'\u2212{-lo:.0f}\u00a2')))
    st = [0, len(M) // 2, len(M) - 1]; ax += ''.join(f'<text class="ax" x="{x0+(i+.5)*bw:.1f}" y="{h-4}" text-anchor="{a}">{M[i][0]}</text>' for i, a in zip(st, ('start', 'middle', 'end')))
    return (f'<div class="pan gaps" id="gaps" data-m=\'{json.dumps(M)}\' data-g="{x0},{bw:.4f},{w}"><p style="margin:0 0 8px;min-height:0"><b>What was left after fees, at the best moment of each minute</b></p><div class="key"><span style="display:flex;align-items:center;gap:7px"><i class="sw" style="--c:var(--gold)"></i>Something left</span><span style="display:flex;align-items:center;gap:7px"><i class="sw" style="--c:#7c8b81"></i>Short</span></div>'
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

def p_risk():
    cost = 97 + 100 * fee(K, .48) + 100 * fee(P5, .49); y1 = 48 + 100 * fee(K, .48); mv = 100 - 48 - 53 - 100 * fee(K, .48) - 100 * fee(P5, .53)
    wl = 3 - 100 * fee(K, .42) - 100 * fee(P1, .55); wc = 97 + 100 * fee(K, .42) + 100 * fee(P1, .55)
    def w(sc, h, t, amt, do): return f'<li><div class="stage">{sc}</div><h3>{h}</h3><p>{t}</p>{("<div class=amt>"+"".join(f"<span>{a} <b class=num>{b}</b></span>" for a, b in amt)+"</div>") if amt else ""}<p class="do">{TICK}<span><b>Check:</b> {do}</span></p></li>'
    L = [w(S.w1(), 'The Two Clocks Disagree', 'One stall reads the station clock. The other reads the driver\u2019s watch. The bus pulls in a few seconds after 7:00, one says late, the other says on time, and both your tickets can lose. This is real: for the 15 minute Bitcoin question, Kalshi settles on an average price from CF Benchmarks, and Polymarket on one from Chainlink.', [('Both tickets lose:', usd(-cost)), ('Both tickets win:', '+' + usd(200 - cost))], 'read the rules of both questions. Look for the same source, the same minute and the same words.'),
         w(S.w2(), 'One Stall Sells Out', 'You have your YES ticket. By the time you reach the other stall, NO is gone. Now you hold one ticket, and all you have is a bet on the bus.', [('Bus late:', usd(-y1)), ('Bus on time:', '+' + usd(100 - y1))], 'see how many tickets are on offer at that price on both sides, and buy no more than the smaller number.'),
         w(S.w3(), 'The Price Moves While You Walk', 'NO was 49\u00a2 when you set off. The bus comes around the corner, everyone rushes, and now it is 53\u00a2. The pair costs 101\u00a2, and the fees come on top.', [('Whatever the bus does:', usd(mv))], 'set a limit, the highest price you will pay. If the price passes it, leave the ticket.'),
         w(S.w4(), 'Someone Else Holds Your Money', 'You hand your money to a runner who dashes between the stalls for you. Now you depend on the runner as well as on the tickets. Can you see what was bought? Can you have your money back today?', [], f'keep the money in an account in your own name where you can. If a platform holds it, take it through the <a href="{U["check"]}">8 questions at stop 6</a>.')]
    return f'''<p class="lead">No. The sum works only when both tickets are bought and both exchanges give the same answer. Four moments can change it, and each one has a simple check. The amounts are for 100 pairs at 48\u00a2 and 49\u00a2, which cost {usd(cost)} with fees.</p>
<ol class="wif">{''.join(L)}</ol>
<section class="sec" id="why"><h2>So Why Do People Do It?</h2><p>Because when all four checks hold and the gap beats the fees, you know what is left before you know the answer. The amounts are small, though. Take 100 pairs of a weather question at 42\u00a2 and 55\u00a2: {usd(wl)} is left. If both tickets lost just once, that round would cost {usd(wc)}, and it would take about {round(wc/wl)} good rounds to earn it back.</p><p>So the checks are the work. The buying is the easy part.</p></section>'''

CHECK = [
    ('Can you see the real trades?', 'Ask for the public wallet address or the exchange\u2019s own statement, then match a few trades and the totals yourself. A dashboard full of numbers is a display. On its own it doesn\u2019t show that a trade took place.', 'Where can I see your real trades, with a public wallet address or an exchange statement I can check myself?'),
    ('Has an outside firm checked the money?', 'Look for an audit by a named firm, with a date on it. Then confirm it on the audit firm\u2019s own website, or phone them.', 'Which independent firm audits you, and where can I read the latest report?'),
    ('Is the company licensed to look after people\u2019s money?', 'A company registration is not a licence. In South Africa, search the <a href="https://www.fsca.co.za/Entity-Persons-Search/?iframe_target=financial-services-providers" rel="noopener" target="_blank">FSCA\u2019s list of providers</a>. In the UK, use the <a href="https://www.fca.org.uk/consumers/fca-firm-checker" rel="noopener" target="_blank">FCA Firm Checker</a>. Elsewhere, ask your own country\u2019s regulator.', 'Which regulator licenses you to hold clients\u2019 money, and what is the licence number?'),
    ('Does your money stay in your own name?', 'Search the terms for the word \u201cloan\u201d. If your deposit is a loan to the company, the money is theirs to use and you wait in line with everyone else they owe.', 'Is my deposit held in my own name, or is it a loan to your company?'),
    ('Can you take it all out, without paying first?', 'Try it with a small amount: put it in, take all of it out, and time it. You should never need a new payment to release your own money.', 'Can I withdraw everything on any day, how long does it take, and is there any fee, lock or payment before I can?'),
    ('Do the results show losing days?', 'Stop 5 shows how a round can lose, even with both prices right. Results with hardly any bad days need stronger proof, so go back to question 1.', 'Can I see every day\u2019s result, including the losing days, and what caused them?'),
    ('Does the money come from trades?', 'Rewards for bringing in people have to be paid from somewhere. Ask how much of what is paid out was earned by trading, and ask to see it.', 'How much of what you pay out comes from trading, how much from new members\u2019 deposits, and how can I check that?'),
    ('Are the risks written in plain words?', 'Good terms say what you can lose, who carries the loss, and what happens to your money if the platform closes.', 'Where do your terms say what I can lose, and what happens to my money if you close?'),
]
def p_check():
    li = ''.join(f'<li data-ask="{esc(a)}"><h3>{i+1}. {q}</h3><p>{t}</p><fieldset class="ans"><legend class="sr">{q}</legend><button type="button" class="opt" data-v="y" aria-pressed="false">Yes, proven</button><button type="button" class="opt" data-v="n" aria-pressed="false">No</button><button type="button" class="opt" data-v="d" aria-pressed="false">Don\u2019t know yet</button></fieldset></li>' for i, (q, t, a) in enumerate(CHECK))
    return f'''<p class="lead">Ask for things you can check yourself: the trades, the audit, the licence, and your own money back. These 8 questions fit any bot, app or programme that says it does arbitrage for you, even one that comes from someone you trust.</p>
<div class="stage" style="margin-top:26px">{S.s6()}</div>
<div id="check"><ol class="ck8">{li}</ol><section class="sec" id="result" style="padding-top:20px"><h2>Your Answers</h2><div class="pan res" aria-live="polite"><div class="meter" aria-hidden="true">{"<i></i>"*8}</div><div class="cnt">Answer the 8 questions above</div><p data-verdict>Think of one platform, bot or programme while you answer. Your answers stay in this browser.</p>
<div data-msg hidden><p style="margin:16px 0 0"><b>Send them the open questions:</b></p><div class="msg"></div><button type="button" class="alt" data-copy><span>Copy The Message</span></button></div><div class="acts2" style="margin-top:10px"><button type="button" class="alt" data-clear hidden>Start Over</button></div></div></section></div>'''

def p_sim():
    o = lambda s: ''.join(f'<option value="{k}"{" selected" if k == s else ""}>{v["n"]}</option>' for k, v in TOPICS.items())
    kf, pf = fee(K, .48), fee(P5, .49)
    wait = lambda i, l: f'<div class="fld"><label for="{i}">{l}</label><select id="{i}"><option value="t">Buy at once</option><option value="w">Wait for my price</option></select></div>'
    r = lambda k, l, z='', b='': f'<tr{z}><td>{l}</td><td data-r="{k}">{b}</td></tr>'
    e = lambda k, t, s: f'<li><b>{t}</b><span class="v num" data-e="{k}"></span><small>{s}</small></li>'
    topics = json.dumps({k: dict(p=v['p'], kw=v['kw']) for k, v in TOPICS.items()})
    return f'''<p class="lead" style="text-align:center">Put in two prices. See both fees, what is left, and every way it can end.</p>
<div id="sim" data-topics='{topics}' data-pre='{json.dumps([{k: p[k] for k in "tyn"} for p in PRESETS])}'>
<div class="strip"><span>Left after fees<br><span class="mut" data-pairs>100 pairs</span></span><b class="num" data-r="left" aria-live="polite">$0.00</b></div>
<p style="margin:16px 0 0;font-weight:700">Start with an example</p><div class="pre" style="margin-top:8px">{''.join(f'<button type="button" class="opt" aria-pressed="false">{p["l"]}</button>' for p in PRESETS)}</div>
<div class="tin"><div class="t y"><div class="hd"><span>YES ticket</span><span data-ky>Kalshi</span></div><div class="bd sl"><label for="sy">Price</label><output>48\u00a2</output><input type="range" id="sy" min="1" max="99" value="48"></div></div>
<button type="button" class="alt swap" data-swap><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4v15M3.5 15.5L7 19l3.5-3.5M17 20V5M13.5 8.5L17 5l3.5 3.5"/></svg>Swap Exchanges</button>
<div class="t n"><div class="hd"><span>NO ticket</span><span data-kn>Polymarket</span></div><div class="bd sl"><label for="sn">Price</label><output>49\u00a2</output><input type="range" id="sn" min="1" max="99" value="49"></div></div></div>
<div class="pr2"><div class="fld"><label for="st">What is the question about?</label><select id="st">{o('btc15')}</select></div><div class="fld"><label for="sq">How many pairs?</label><input type="number" id="sq" inputmode="numeric" min="1" max="1000000" step="1" value="100"></div></div>
<details class="more"><summary>More costs and choices</summary><div class="pr2">{wait('oy','YES ticket')}{wait('on','NO ticket')}</div><p class="mut" style="margin:10px 0 0">An order that waits usually has no fee, and it may never be filled.</p><div class="pr2"><div class="fld"><label for="ssh">Share a bot or platform keeps (%)</label><input type="number" id="ssh" inputmode="decimal" min="0" max="100" value="0"></div><div class="fld"><label for="smv">Moving money in and out ($)</label><input type="number" id="smv" inputmode="decimal" min="0" value="0"></div></div></details>
<section class="sec" id="result"><h2>Where The Dollar Goes</h2><div class="pan" style="margin-top:14px">{dbar(.48,.49,kf,pf)}</div></section>
<section class="sec" id="receipt"><h2>The Receipt</h2><p class="mut">For <span data-pairs>100 pairs</span>, when both tickets are bought and both exchanges agree.</p><table class="tb"><tbody>{r('back','The winning side pays')}{r('cy','YES tickets')}{r('cn','NO tickets')}{r('ty','Fee on YES, <span data-ky>Kalshi</span>')}{r('tn','Fee on NO, <span data-kn>Polymarket</span>')}{r('cut','The platform\u2019s share',' data-row="cut" hidden')}{r('mv','Moving money',' data-row="mv" hidden')}{r('left','Left for you',' class="tot"')}</tbody></table>
<p class="say" data-per>For every $100 you put in, $0.00 is left when both tickets are bought and both exchanges agree.</p><p style="margin-top:14px">At these prices the pair must cost less than <b data-be>97.00\u00a2</b> before anything is left. Yours costs <b data-sum>97\u00a2</b>.</p></section>
<section class="sec" id="ends"><h2>Every Way It Can End</h2><ul class="ends">{e('ok','Both bought, both exchanges agree','The plan. The answer itself doesn\u2019t matter.')}{e('y1','Only YES was bought, and the answer is YES','The other side sold out or moved. You were lucky.')}{e('y0','Only YES was bought, and the answer is NO','The same mishap, the other way.')}{e('n1','Only NO was bought, and the answer is NO','One ticket is a bet, whichever one it is.')}{e('n0','Only NO was bought, and the answer is YES','Selling the ticket early can return part of this.')}{e('b2','The exchanges disagree, and both tickets win','Two sources, two answers, this time in your favour.')}{e('b0','The exchanges disagree, and both tickets lose','The reason to read both sets of rules first.')}</ul><p style="margin-top:16px">{alt(U['risk'],'See These Four Moments Drawn Out')}</p></section></div>
<section class="sec" id="how"><h2>How It Works Things Out</h2><p>Each fee is rate \u00d7 price \u00d7 (1 \u2212 price) for every ticket. Kalshi\u2019s general rate is 0.07. Polymarket\u2019s rate follows the topic you choose: 0.05, 0.01 or 0. It rounds to the cent on screen, and it can\u2019t see today\u2019s prices, so copy them from the two exchanges. It is a practice tool: it doesn\u2019t predict anything.</p></section>'''

def faqs():
    return [
        ('What is a prediction market?', 'A place where people buy and sell tickets on a question that ends in YES or NO. The winning ticket pays $1.00 and the losing ticket pays $0. The price in between shows what the crowd believes.', 'what'),
        ('What does a price of 48\u00a2 mean?', 'The crowd puts the chance at about 48%. A YES ticket costs 48\u00a2 now and pays $1.00 if the answer is YES. If the answer is NO, it pays $0.', 'price'),
        ('What is prediction market arbitrage?', 'Buying YES on one exchange and NO on another, for the same question, when the two cost less than $1.00 together. One of them pays $1.00, and the difference is yours after both fees.', 'arb'),
        ('Is prediction market arbitrage risk free?', 'No. You can end up with only one of the two tickets, the price can move before you buy the second, and the two exchanges can settle the same question differently, so both tickets can lose.', 'risk'),
        ('What fees do Kalshi and Polymarket charge?', 'For 100 tickets bought at once at 50\u00a2: $1.75 on Kalshi at its general rate, and $1.25 or $0.25 on Polymarket, depending on the topic. World events are free on Polymarket. The fee shrinks as the price moves away from 50\u00a2.', 'fees'),
        ('How big does the gap have to be?', 'Bigger than both fees. Near 50\u00a2 that is 3.00\u00a2 for the 15 minute Bitcoin question and 2.00\u00a2 for a weather question, before any cost of moving your money.', 'fees'),
        ('Do arbitrage bots work?', f'A bot can spot a gap and buy both tickets faster than a person. It can\u2019t make the gaps bigger. In our own check on {ASOF}, {W["after"]} of {W["n"]} readings had anything left after both fees. Whether one bot makes money is something its owner has to show you, trade by trade.', 'arb'),
        ('How do I check an arbitrage bot or platform?', 'Ask to see the real trades, an outside audit and a licence. Ask whether your money stays in your name, and take out a small amount in full before you add more. Stop 6 has all 8 questions and a message you can send.', 'check'),
        NBP.FAQ0, NBP.FAQ,
        ('Is this gambling?', 'Countries see it differently. In the US, Kalshi is overseen by the CFTC, a financial regulator. Polymarket lists gambling and prediction market laws among the reasons it is closed to some countries. If you hold only one side, you are betting on an outcome. Check the rules where you live.', None),
        ('Can I use Polymarket or Kalshi in South Africa?', f'South Africa was not on Polymarket\u2019s published list of restricted countries on {ASOF}. We could not confirm Kalshi\u2019s position, so read the restricted places in its member agreement before you send money. Neither list is a South African licence. For that, ask the FSCA.', None),
        ('Who made this guide, and does it sell anything?', 'MTG, for the MTG TRIBE. It has no sign-up link to any exchange, bot or programme. Elsewhere on mtgtribe.com MTG shares programmes through his own referral links, and one of them, Parity, works with prediction market arbitrage. He also has an affiliate account with Neural Bet. Take the same 8 questions to every one of them.', None)]
GLOSS = [('Ticket', 'What this guide calls one share (Polymarket) or one contract (Kalshi). It pays $1.00 or $0.'), ('Settlement', 'The moment the answer becomes official and the winning tickets are paid.'), ('Settlement source', 'The judge: the website, index or agency whose number decides the answer.'), ('Order book', 'The two queues behind a price: everyone offering to buy, and everyone offering to sell.'), ('Bid', 'The highest price a buyer is offering right now.'), ('Ask', 'The lowest price a seller will take right now. It is what you pay when you buy at once.'), ('Spread', 'The difference between the bid and the ask.'), ('Taker', 'Someone who buys or sells at once, at a price already on offer. Takers pay the fee.'), ('Maker', 'Someone who names a price and waits. Usually no fee, and no promise that it fills.'), ('Fill', 'When your order is matched and you own the ticket. An order can be filled in part.'), ('Limit', 'The highest price you agree to pay. The order never goes past it.'), ('Gap', '$1.00 minus the cost of the pair. It has to be bigger than both fees.'), ('USDC', 'A digital dollar on a blockchain, worth about $1.')]
def p_ans():
    f = ''.join(f'<details name="faq"><summary>{q}</summary><div><p>{a}</p>{f"<p><a href={U[k]}>" + {"what": "Try it at stop 1", "price": "See it at stop 2", "arb": "See it at stop 3", "fees": "Every fee, at stop 4", "risk": "The four moments, at stop 5", "check": "Open the 8 questions", "nb": "The facts, from its own documents"}[k] + "</a></p>" if k else ""}</div></details>' for q, a, k in faqs())
    return f'''<section class="sec faq" style="padding-top:26px" id="questions"><h2 class="sr">Questions</h2>{f}</section>
<section class="sec" id="words"><h2>The Words, In Plain English</h2><dl class="glo">{''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in GLOSS)}</dl></section>
<section class="next"><p>Something still not clear? Ask in the group. Someone will help you.</p>{btn('/group','Join The MTG TRIBE Free')}<div>{alt(U['guide'],'Back To The Guide')}<button type="button" class="alt" data-share><span>Share This Guide</span></button></div></section>'''

# ------------------------------------------------------------------ the frame around every page
SRC = {
    'pf': ('https://docs.polymarket.com/trading/fees', 'Polymarket: trading fees'), 'pr': ('https://docs.polymarket.com/concepts/resolution', 'Polymarket: how markets are settled'), 'pp': ('https://docs.polymarket.com/concepts/prices-orderbook', 'Polymarket: prices and the order book'), 'pg': ('https://docs.polymarket.com/api-reference/geoblock', 'Polymarket: restricted countries'),
    'k22': ('https://cftc.gov/filings/orgrules/rule091222kexdcm003.pdf', 'Kalshi\u2019s fee formula, filed with the CFTC in September 2022'), 'ks': ('https://kalshi.com/fee-schedule', 'Kalshi\u2019s current fee schedule (open it in a browser: it can\u2019t be read automatically)'), 'ka': ('https://api.elections.kalshi.com/trade-api/v2/series/KXBTC15M', 'Kalshi\u2019s public data: fee type and settlement source of each question series'), 'kh': ('https://help.kalshi.com/en/articles/13823805-fees', 'Kalshi help: fees'), 'kd': ('https://docs.kalshi.com/api-reference/market/get-series', 'Kalshi: what each fee type means'),
    'fs': ('https://www.fsca.co.za/Entity-Persons-Search/?iframe_target=financial-services-providers', 'FSCA: search for a provider'), 'fc': ('https://www.fca.org.uk/consumers/fca-firm-checker', 'FCA Firm Checker')}
SRC.update(NBP.SRC)
def sources(keys, note='Fees and rules change, so look at the exchange\u2019s own page before you trade.'): return f'<details class="src"><summary>Where these facts come from</summary><p>Checked on {ASOF}. {note}</p><ul>' + ''.join(f'<li><a href="{SRC[k][0]}" rel="noopener" target="_blank">{SRC[k][1]}</a></li>' for k in keys) + '</ul></details>'
ORDER = [k for k, *_ in STOPS]
def dock(cur):
    I = {'home': '<path d="M4 11l8-7 8 7v8.5a.5.5 0 0 1-.5.5H14v-6h-4v6H4.5a.5.5 0 0 1-.5-.5z"/>', 'guide': '<circle cx="6" cy="5" r="2"/><circle cx="6" cy="19" r="2"/><path d="M6 7v10M11 5h9M11 12h9M11 19h9"/>', 'check': '<rect x="5" y="4" width="14" height="17" rx="2.5"/><path d="M9 3h6v3H9zM8.5 13l2.5 2.5 4.5-5"/>', 'ans': '<path d="M4 5h16v11H10l-5 4v-4H4z"/><path d="M10 9.2a2 2 0 1 1 2.6 2c-.5.2-.6.5-.6 1"/>'}
    a = lambda k, t, u: f'<a href="{U[u]}"{" aria-current=page" if cur == k else ""}><svg viewBox="0 0 24 24" aria-hidden="true">{I[k]}</svg>{t}</a>'
    return f'<nav class="dock" aria-label="Guide"><div>{a("home","Home","home")}{a("guide","Guide","guide")}<a class="mid" href="{U["sim"]}"{" aria-current=page" if cur == "sim" else ""}><span>{CALC}</span>Simulator</a>{a("check","Check","check")}{a("ans","Answers","ans")}</div></nav>'
def menu(cur):
    l = lambda k, t, n='': f'<li><a href="{U[k]}"{" aria-current=page" if cur == k else ""}>{n}{t}</a></li>'
    return ('<dialog class="menu" id="menu" aria-label="Menu"><header><span>Menu</span><button type="button" class="mbtn" data-close>Close</button></header><h2>The guide</h2><ul>' + l('guide', 'All 6 Stops') + ''.join(l(k, h1, f'<span class="no">{i+1}</span>') for i, (k, _, sh, h1, *_x) in enumerate(STOPS))
            + '</ul><h2>Tools</h2><ul>' + l('sim', 'Arbitrage Simulator') + l('nb', 'What Is Neural Bet?') + l('ans', 'Quick Answers And Plain Words') + '</ul><h2>MTG TRIBE</h2><ul><li><a href="/group">Join The MTG TRIBE Free</a></li><li><a href="/dashboard/">More From MTG</a></li><li><button type="button" data-share><span>Share This Guide</span></button></li></ul></dialog>')
FOOT = f'<footer class="foot"><div><nav aria-label="Footer"><a href="{U["guide"]}">All 6 Stops</a><a href="{U["sim"]}">Simulator</a><a href="{U["ans"]}">Answers</a><a href="/">MTG TRIBE</a><a href="/disclaimer/">Disclaimer</a></nav><p>For learning, not financial advice. Trading can cost you the money you put in. Last updated {ASOF}.</p><p class="sig">MTG \U0001F451 | Your Digital Architect</p></div></footer>'

def page(key, url, title, desc, body, ld, cur=None, h1='', stop=False, og='home', src=(), bare=False):
    assert len(title) <= 60, (len(title), title); assert len(desc) <= 160, (len(desc), url)
    i = ORDER.index(key) if stop else -1; O = f'{SITE}/assets/og/prediction-markets-{og}.jpg'
    if stop:
        line = '<nav aria-label="Stops"><ol class="line">' + ''.join(f'<li data-s="{k}"><a href="{U[k]}" aria-label="Stop {j+1}: {esc(h)}"{" aria-current=page" if j == i else ""}><span>{j+1}</span>{S.busfront() if j == i else ""}</a></li>' for j, (k, _, sh, h, *_x) in enumerate(STOPS)) + '</ol></nav>'
        prev = alt(U[ORDER[i-1]], f'Back To Stop {i}', 'rel="prev"') if i else alt(U['guide'], 'All 6 Stops', 'rel="prev"')
        nxt = btn(U[ORDER[i+1]], f'Next Stop: {STOPS[i+1][3]}', 'rel="next"') if i < 5 else btn(U['sim'], 'Try The Simulator', 'rel="next"', CALC)
        end = f'<section class="next"><p>{"Stop %d of 6" % (i+1) if i < 5 else "That was the last stop. We learn best when we teach others, so pass it on."}</p>{nxt}<div>{prev}{"" if not i else alt(U["guide"], "All 6 Stops")}{"" if i < 5 else "<button type=button class=alt data-share><span>Share This Guide</span></button>"}</div></section>'
        body = f'{line}<div class="wrap"><header class="head"><h1>{h1}</h1></header><div style="height:16px"></div>{body}{sources(src)}{end}</div>'
    elif not bare:
        body = f'<div class="wrap"><header class="head"><h1>{h1}</h1></header><div style="height:12px"></div>{body}{sources(src) if src else ""}</div>'
    crumbs = [('MTG TRIBE', SITE + '/'), ('Prediction Markets', SITE + BASE)] + ([] if url == BASE else [(h1, SITE + url)])
    graph = [dict(ld, **{'@id': SITE + url + '#page', 'url': SITE + url, 'name': title, 'description': desc, 'inLanguage': 'en-ZA', 'dateModified': ISO, 'datePublished': ISO, 'image': O, 'isAccessibleForFree': True, 'author': {'@type': 'Person', 'name': 'MTG', 'url': SITE + '/'}, 'publisher': {'@type': 'Organization', 'name': 'MTG TRIBE', 'url': SITE + '/', 'logo': SITE + '/assets/icon-512.png'}}),
             {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': j + 1, 'name': n, 'item': u} for j, (n, u) in enumerate(crumbs)]}]
    if url == U['ans']: graph[0]['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a, _ in faqs()]; graph.append({'@type': 'DefinedTermSet', 'name': 'Prediction market words in plain English', 'hasDefinedTerm': [{'@type': 'DefinedTerm', 'name': a, 'description': b} for a, b in GLOSS]})
    H = f'''<!DOCTYPE html>
<html lang="en-ZA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<link rel="canonical" href="{SITE}{url}">
<meta property="og:type" content="{"website" if url == BASE else "article"}"><meta property="og:site_name" content="MTG TRIBE"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{SITE}{url}">
<meta property="og:image" content="{O}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{esc(h1 or 'Prediction Markets, Made Simple')}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{O}">
<meta name="theme-color" content="#0b1512"><link rel="icon" href="/assets/favicon-32.png?v=2" sizes="32x32"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=2">
<link rel="preload" href="{BASE}fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{BASE}fonts/hanken.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{BASE}pm.css?v={V('pm.css')}"></head>
<body data-order="{' '.join(ORDER)}"{f' data-stop="{key}"' if stop else ''}><a class="skip" href="#main">Skip to the page</a>
<header class="top"><div><a class="brand" href="{BASE}"><img src="/mint/img/mtg-tribe-logo-96.webp" width="36" height="36" alt="MTG TRIBE"><span><b>Prediction Markets</b><small>Made simple by MTG</small></span></a><button type="button" class="mbtn" data-menu aria-haspopup="dialog"><i aria-hidden="true"></i>Menu</button></div></header>
<main id="main">{body}</main>
{FOOT}{dock(cur or key)}{menu(cur or key)}
<script src="{BASE}pm.js?v={V('pm.js')}" defer></script><script src="/assets/updown.js?v=1" defer></script>
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False)}</script></body></html>'''
    bad = re.search('[\u2013\u2014]', H); assert not bad, (url, H[max(0, bad.start()-60):bad.start()+40])
    assert not re.search(r'ref317|neuralbettingbot|[?&](ref|start)=', H, re.I), url
    assert H.count('<h1') == 1, url
    f = os.path.join(OUT, url[len(BASE):], 'index.html'); os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w').write(H)
    words = len(re.sub(r'<[^>]+>', ' ', re.sub(r'<(svg|script|details|dialog)\b.*?</\1>', ' ', body, flags=re.S)).split())
    print(f'{url:58}{len(H)//1024:4} KB {words:5} words  title {len(title)}, description {len(desc)}'); return words

ART = lambda t='Article': {'@type': t}
BODY = dict(what=p_what, price=p_price, arb=p_arb, fees=p_fees, risk=p_risk, check=p_check)
SRCS = dict(what=('ka', 'pr', 'pg'), price=('pp',), arb=('ka', 'pf', 'k22'), fees=('pf', 'k22', 'ks', 'ka', 'kd', 'kh'), risk=('ka', 'pr', 'pf', 'k22'), check=('fs', 'fc'))
MIN = {}
for k, slug, sh, h1, t, dsc, one in STOPS:
    n = page(k, U[k], t, dsc, BODY[k](), dict({'@type': 'Article', 'headline': h1, 'isPartOf': {'@id': SITE + BASE + '#page'}, 'position': ORDER.index(k) + 1}), h1=h1, stop=True, og=slug, src=SRCS[k])
    MIN[k] = max(1, round(n / 220 + .4))
page('sim', U['sim'], 'Prediction Market Arbitrage Calculator, Fees Included', 'Free arbitrage calculator for prediction markets. Put in a YES and a NO price and see Kalshi and Polymarket fees, what is left, and every way it can end.', p_sim(), {'@type': 'WebApplication', 'applicationCategory': 'FinanceApplication', 'operatingSystem': 'Any', 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}}, h1='Arbitrage Simulator', og='simulator', src=('pf', 'k22', 'ks', 'ka', 'kd'))
page('ans', U['ans'], 'Prediction Market Questions, Answered In Plain Words', 'Short answers on prediction markets, arbitrage, Kalshi and Polymarket fees, risk, bots and South Africa, and 13 market words in plain English.', p_ans(), {'@type': 'FAQPage'}, h1='Quick Answers', og='answers', src=('pf', 'pg', 'ka', 'k22', 'pr'))

page('nb', U['nb'], 'What Is Neural Bet? How It Works And What Its Terms Say', 'Neural Bet in plain words: where your money goes, who gets the gain, its own example with every fee, and 8 questions answered from its documents.', NBP.body(S, CHECK, btn, alt, U, sources, fee, usd, ASOF, TICK, W), {'@type': 'Article', 'headline': 'What Is Neural Bet?', 'about': {'@type': 'Thing', 'name': 'Neural Bet', 'alternateName': 'NeuralBet', 'url': NBP.SITE}, 'isPartOf': {'@id': SITE + BASE + '#page'}}, h1='What Is Neural Bet?', og='what-is-neural-bet')

mins = S.minis(); tot = sum(MIN.values())
route = ''.join(f'<li data-s="{k}"><a href="{U[k]}"><span class="sg"><span>{i+1}</span>{S.busfront()}</span>{mins[i]}<span><h3>{h1}</h3><p>{one}</p><small>{MIN[k]} min</small></span></a></li>' for i, (k, _, sh, h1, _t, _d, one) in enumerate(STOPS))
Q3 = [('Is prediction market arbitrage risk free?', U['risk']), ('How do I check an arbitrage bot or platform?', U['check']), ('Can I use Polymarket or Kalshi in South Africa?', U['ans'])]
dash = f'''<div class="wrap"><header class="head"><h1>All 6 Stops</h1></header><div class="go">{btn(U['what'], 'Start At Stop 1', 'data-go data-sim="' + U['sim'] + '"')}<p data-count>About {tot} minutes in all</p></div>
<h2 class="sr">The route</h2><ol class="route">{route}</ol>
<section class="sec" id="tools"><h2>Put Your Own Numbers In</h2><a class="tool" href="{U['sim']}" style="margin-top:14px"><h3>Arbitrage Simulator</h3>{dbar(.48,.49,fee(K,.48),fee(P5,.49),rows=False)}<p>Two prices, both fees, what is left, and every way it can end.</p><span class="btn"><span>Open The Simulator</span>{CALC}</span></a></section>
<section class="sec" id="look"><h2>Looking Into Neural Bet?</h2><a class="lk" href="{U['nb']}">{S.nbmini()}<span><h3>What Is Neural Bet?</h3><p>Where your money goes, who gets the gain, and the 8 questions, answered.</p></span></a></section>
<section class="sec" id="quick"><h2>Quick Answers</h2><ul class="qs">{''.join(f'<li><a href="{u}">{q}{CHEV}</a></li>' for q, u in Q3)}<li><a href="{U['ans']}">All {len(faqs())} answers, and the words explained{CHEV}</a></li></ul></section>
<section class="next"><p>Learning is easier together. Ask your questions in the group.</p>{btn('/group','Join The MTG TRIBE Free')}<div><button type="button" class="alt" data-share><span>Share This Guide</span></button><button type="button" class="alt" data-reset hidden>Clear My Progress</button></div></section></div>'''
page('guide', U['guide'], 'Prediction Market Guide: 6 Short Stops And A Simulator', f'The whole guide on one page: what prediction markets are, prices, arbitrage, every fee, the risks and how to check a platform. About {tot} minutes, free.', dash, {'@type': 'CollectionPage', 'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': s[3], 'url': SITE + U[s[0]]} for i, s in enumerate(STOPS)]}}, h1='All 6 Stops', bare=True, og='guide')

steps = ['You buy a <b>YES</b> ticket on one exchange for <b>48\u00a2</b>.', 'You buy a <b>NO</b> ticket on another for <b>49\u00a2</b>. Together they cost <b>97\u00a2</b>.', 'When both exchanges give the same answer, one of them pays <b>$1.00</b>. That is a <b>3\u00a2</b> gap.', 'Then both exchanges take their fee: <b>1.75\u00a2</b> and <b>1.25\u00a2</b>.', 'What is left is less than <b>one cent on 100 pairs</b>. Now you know why this guide counts every fee.']
home = f'''<section class="hero"><div class="tx"><h1>Prediction Markets, Made Simple</h1><p class="lead">Six short stops show you what YES and NO prices mean, how arbitrage works, and what is left after every fee.</p><div class="acts">{btn(U['guide'],'Open The Guide')}</div></div>{S.hero().replace('class="scene"','class="scene wd"')}{S.hero_phone()}</section>
<div class="wrap"><section class="sec" id="gap"><h2>Where Does A 3\u00a2 Gap Go?</h2><div class="pan" id="story" style="margin-top:16px" data-steps='{esc(json.dumps(steps, ensure_ascii=False), quote=True)}'><div class="say" style="margin:0 0 18px;min-height:5.6em" aria-live="off">{steps[-1]}</div>{dbar(.48,.49,fee(K,.48),fee(P5,.49))}<p style="margin:14px 0 0"><button type="button" class="alt" data-again hidden>Play It Again</button></p></div></section>
<section class="sec" id="look"><h2>Looking Into Neural Bet?</h2><a class="lk" href="{U['nb']}">{S.nbmini()}<span><h3>What Is Neural Bet?</h3><p>Where your money goes, who gets the gain, and what is still unproven.</p></span></a></section></div>'''
page('home', BASE, 'Prediction Markets Made Simple: Free Guide And Simulator', 'What YES and NO prices mean, how arbitrage works and what is left after every fee. A free, short guide with a simulator, and no sign-up links.', home, {'@type': 'WebPage', 'about': [{'@type': 'Thing', 'name': 'Prediction market', 'sameAs': 'https://en.wikipedia.org/wiki/Prediction_market'}, {'@type': 'Thing', 'name': 'Arbitrage', 'sameAs': 'https://en.wikipedia.org/wiki/Arbitrage'}], 'hasPart': [{'@id': SITE + U[k] + '#page'} for k in ('guide', 'sim', 'ans', 'nb')]}, bare=True, og='home')
