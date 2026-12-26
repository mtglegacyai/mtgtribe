#!/usr/bin/env python3
"""The social previews of the Prediction Markets guide (1200 x 630, one per page): python3 prediction-markets/_build/og.py [name ...]
Same drawings as the pages. Writes assets/og/prediction-markets-<name>.jpg; then run tools/og/check_og.py."""
import os, subprocess, sys, tempfile, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, HERE)
import scenes as S
B = 'mtgtribe.com/prediction-markets'
bar = '<div class="bar"><i style="width:48%;background:#1f9fae">YES 48¢</i><i style="width:49%;background:#e66a4a">NO 49¢</i><i style="flex:1;background:repeating-linear-gradient(135deg,#f2b93f 0 8px,#c98a22 8px 16px)"></i></div>'
crowd = S.crowd_symbols() + '<div class="crowd">' + ''.join(f'<svg viewBox="0 0 32 92" style="--c:{"#1f9fae" if i < 48 else "#e66a4a"}"><use href="#pc{(i*7+i//5)%5}"/></svg>' for i in range(100)) + '</div>'
rows = lambda *q: '<div class="qs">' + ''.join(f'<p>{x}<b>+</b></p>' for x in q) + '</div>'
P = {'home': ('Prediction Markets,<br>Made Simple', S.hero(), ''), 'guide': ('6 Short Stops.<br>One Clear Guide.', '<div class="route">' + ''.join(f'<div>{m}<span>{i+1}</span></div>' for i, m in enumerate(S.minis())) + '</div>', '/dashboard'),
     'what-is-a-prediction-market': ('What Is A<br>Prediction Market?', S.s1().replace('sc1"', 'sc1 go"'), ''), 'how-to-read-prices': ('48¢ Means A 48% Chance', crowd, ''),
     'what-is-arbitrage': ('Two Stalls. Two Tickets.<br>One Dollar.', S.s3(), ''), 'fees': ('Where Does A 3¢ Gap Go?', S.s4(), '/fees'), 'is-it-risk-free': ('Is Arbitrage Risk Free?', S.w1(), ''),
     'check-a-platform': ('8 Questions To Ask<br>Any Bot Or Platform', S.s6(), ''), 'simulator': ('What Is Left<br>After Every Fee?', f'<div class="sim">{bar}<div class="r"><span>The gap <b>3.00¢</b></span><span>The two fees <b>3.00¢</b></span><span class="l">Left for you <b>0.00¢</b></span></div></div>', '/simulator'),
     'answers': ('Quick Answers', rows('Is arbitrage risk free?', 'Do arbitrage bots work?', 'Can I use it in South Africa?'), '/answers'), 'what-is-neural-bet': ('What Is Neural Bet?', S.nb().replace('scn"', 'scn nbs"'), '')}
css = open(HERE + '/../pm.css').read().split('/* top bar */')[0].replace('url(fonts/', f'url(file://{ROOT}/prediction-markets/fonts/')
def html(k):
    h, art, u = P[k]
    return f'''<meta charset="utf-8"><style>{css}body{{width:1200px;height:630px;overflow:hidden;padding:0;position:relative;background:#0b1512}}.scene{{position:absolute;left:0;bottom:0;width:1200px;height:{dict(fees=430).get(k, 472)}px;-webkit-mask:linear-gradient(#0000,#000 34%)}}
h1{{position:absolute;left:0;right:0;top:78px;text-align:center;font-size:{84 if "<br>" in h else 92}px;line-height:.98;z-index:2;text-shadow:0 2px 26px #0b1512}}.pill{{position:absolute;left:50%;transform:translateX(-50%);top:20px;display:flex;gap:12px;align-items:center;font:800 25px "Hanken";color:#14211c;background:#f2b93f;border-radius:12px;padding:7px 20px;z-index:3;white-space:nowrap}}
.tk-s{{font:800 13px "Bricolage";letter-spacing:.06em}}.tk-p{{font:800 23px "Bricolage"}}.tk-m{{font:600 9.6px "Hanken"}}.bs-t{{font:700 8.5px "Hanken"}}.bs-s{{font:800 14px "Bricolage"}}.sl-h{{font:800 13px "Bricolage"}}.sl-r{{font:600 13px "Hanken"}}.sl-a{{font:800 15px "Bricolage"}}.sc-c{{font:800 15px "Bricolage"}}.mn{{font:800 11px "Bricolage"}}.lg{{fill:none}}.stamp{{display:none}}.walker{{transform:translateX(480px)}}
.crowd{{position:absolute;left:70px;right:70px;bottom:18px;display:grid;grid-template-columns:repeat(20,1fr)}}.crowd svg{{height:78px;width:100%}}.route{{position:absolute;left:60px;right:60px;bottom:26px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}}.route div{{position:relative}}.route .mini{{width:100%;height:152px;border-radius:18px}}.route span{{position:absolute;left:12px;top:12px;width:46px;height:46px;border-radius:50%;background:#f2b93f;color:#08120f;display:grid;place-items:center;font:800 25px "Bricolage"}}
.sim{{position:absolute;left:80px;right:80px;bottom:36px}}.bar{{display:flex;gap:4px;height:110px}}.bar i{{display:grid;place-items:center;font:800 42px "Bricolage";color:#08120f;border-radius:10px}}.r{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px;margin-top:20px}}.r span{{background:#152821;border-radius:14px;padding:16px 22px;font:600 26px/1.2 "Hanken";color:#f6f1e4}}.r b{{display:block;font:800 50px/1.1 "Bricolage"}}.r .l{{background:#f2b93f;color:#08120f}}
.nbs .sgn{{display:none}}.nbs .arm{{transform-origin:304px 250px;transform:rotate(-58deg)}}.nbs .cn0{{transform:translateX(46px)}}.nbs .cn1{{transform:translateX(116px)}}.nbs .cn2{{transform:translateX(186px)}}
.qs{{position:absolute;left:150px;right:150px;bottom:38px}}.qs p{{display:flex;justify-content:space-between;margin:12px 0 0;background:#152821;border:2px solid #3f5d51;border-radius:16px;padding:18px 28px;font:700 38px/1.2 "Bricolage"}}.qs b{{color:#f2b93f}}</style><span class="pill">{B}{u}</span><h1>{h}</h1>{art}'''
names = sys.argv[1:] or list(P); T = tempfile.mkdtemp()
for k in names: open(f'{T}/{k}.html', 'w').write(html(k))
js = f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();await Promise.all({json.dumps(names)}.map(async n=>{{const p=await b.newPage({{viewport:{{width:1200,height:630}},reducedMotion:'reduce'}});await p.goto('file://{T}/'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);await p.screenshot({{path:'{ROOT}/assets/og/prediction-markets-'+n+'.jpg',type:'jpeg',quality:86}})}}));await b.close()}})()"
subprocess.run(['node', '-e', js], check=True); print(*(f'{n} {os.path.getsize(f"{ROOT}/assets/og/prediction-markets-{n}.jpg")//1024} KB' for n in names), sep='\n')
