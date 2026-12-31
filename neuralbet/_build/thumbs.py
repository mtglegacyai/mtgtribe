#!/usr/bin/env python3
"""The small square thumbnails of every video of the guide (MTG, 30 Dec 2026: "Each video must have a clean thumbnail ... they can be a square shape so that they take a small space ... small, clean, professional, and fresh like they on a small app").
python3 neuralbet/_build/thumbs.py     writes neuralbet/img/sq-<key>.webp (480 x 480), no words on them: the title stands under each one
A film's square is a moment of its own tall picture; the two phone videos are drawn from their own screens (sample or zero amounts only). Needs the MP4s in neuralbet/media/ (not in git)."""
import os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); G = os.path.dirname(HERE); T = tempfile.mkdtemp(); M = G + '/media/'
FI = {'what': 'what-is-neural-bet-explained-2', 'how': 'how-neural-bet-works-explained-2', 'team': 'who-is-behind-neural-bet-explained', 'app': 'how-the-neural-bet-app-works-explained', 'track': 'neural-bet-daily-tracking-explained', 'money': 'where-your-money-goes-in-neural-bet-explained', 'io': 'how-neural-bet-deposits-and-withdrawals-work-explained'}
# key: file, second, how far down the square starts (the tall picture is 1080 x 1350). A second of None: the film's cover picture. A fourth number: a smaller square, in the middle
SQ = {'f-what': ('what', None, 63), 'f-how': ('how', None, 118), 'f-team': ('team', None, 314, 1036), 'f-app': ('app', 57.0, 222), 'x-what-y': ('what', 86.5, 12), 'x-what-n': ('what', 101.5, 12), 'x-how-one': ('how', 71.0, 262), 'x-how-day': ('how', 78.0, 228), 'x-team-co': ('team', 65.5, 268), 'x-app-log': ('app', 61.0, 268), 'f-track': ('track', 56.3, 230), 'x-track-pct': ('track', 72.8, 60), 'x-money-watch': ('money', 73.4, 262), 'f-io': ('io', None, 262), 'x-io-net': ('io', 85.4, 200)}
CV = {'what': 'what-is-neural-bet', 'how': 'how-neural-bet-works', 'team': 'who-is-behind-neural-bet', 'app': 'how-the-neural-bet-app-works', 'track': 'neural-bet-daily-tracking', 'money': 'where-your-money-goes-in-neural-bet', 'io': 'how-neural-bet-deposits-and-withdrawals-work'}
def one(k):
    f, t, y, z = (*SQ[k], 1080)[:4]; src = ['-i', f'{G}/img/{CV[f]}-explained-tall-cover.webp'] if t is None else ['-ss', str(t), '-i', f'{M}{FI[f]}-tall.mp4']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *src, '-frames:v', '1', '-vf', f'scale=1080:1350,crop={z}:{z}:{(1080 - z) // 2}:{y},scale=480:480:flags=lanczos,eq=brightness=.03:contrast=1.06:saturation=1.08', '-c:v', 'libwebp', '-quality', '84', f'{G}/img/sq-{k}.webp'], check=True)
with ThreadPoolExecutor(3) as p: list(p.map(one, SQ))
import shutil; shutil.copy(os.path.dirname(G) + '/tools/neuralbet-film/money/sq.webp', G + '/img/sq-f-money.webp')   # page 6's square is drawn for itself (money/film.js, SQF)
for n, t in (('home', 24), ('menu', 147.5)): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', M + 'neural-bet-app-walkthrough.mp4', '-frames:v', '1', f'{T}/{n}.png'], check=True)
css = f'''*{{box-sizing:border-box;margin:0}}body{{width:480px;height:480px;overflow:hidden;position:relative;background:radial-gradient(360px 330px at 8% 4%,#14788a,transparent 74%),radial-gradient(400px 380px at 98% 60%,#5a34c4,transparent 74%),#071030}}.a{{position:absolute}}
.p{{position:absolute;width:212px;height:416px;border-radius:36px;overflow:hidden;border:4px solid #b4c6fa;box-shadow:0 30px 50px -14px #000;background:#0a0f18}}.p img{{position:absolute;width:325px;left:-58px;top:-66px}}
.bot{{background:url(file://{G}/img/bot.webp) 0 0/900% 100% no-repeat}}.coin{{background:url(file://{G}/img/coin.webp) 0 0/1600% 100% no-repeat;filter:drop-shadow(0 12px 18px rgba(0,2,20,.6))}}.ph{{filter:drop-shadow(0 26px 40px rgba(0,2,20,.75))}}'''
coin = lambda x, y, s, f, r: f'<div class="a coin" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;background-position-x:{f / 15 * 100}%;transform:rotate({r}deg)"></div>'
D = {'v-app': f'<div class="p" style="left:246px;top:46px;transform:rotate(7deg)"><img src="file://{T}/menu.png"></div><div class="p" style="left:26px;top:26px;transform:rotate(-6deg)"><img src="file://{T}/home.png"></div>',
     'v-tut': f'<img class="a ph" src="file://{T}/back.png" style="left:250px;top:50px;width:206px;transform:rotate(8deg)"><img class="a ph" src="file://{T}/hm.png" style="left:26px;top:30px;width:212px;transform:rotate(-6deg)">' + coin(206, 14, 84, 1, -10) + coin(196, 372, 92, 14, 8) + coin(392, 384, 70, 2, 6)}
for k, h in D.items(): open(f'{T}/{k}.html', 'w').write(f'<!doctype html><meta charset="utf-8"><style>{css}</style>{h}')
js = f'''const{{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch(),s=await b.newPage({{viewport:{{width:1080,height:1920}},deviceScaleFactor:1}});await s.goto('file://{os.path.dirname(G)}/tools/neuralbet-tutorial/stage/stage.html');await s.evaluate(()=>window.READY);
await s.evaluate(()=>document.querySelectorAll('.smp').forEach(e=>e.style.color='#cbd8f8'));await s.addStyleTag({{content:'#bg,#scenes,#sidebot,#ann,#step,#hud,#emo,#cap,#fing,#rings{{display:none!important}}html,body,#stage{{background:transparent!important}}'}});
for(const [t,n] of [[46,'hm'],[191.3,'back']]){{await s.evaluate(t=>window.R(t),t);await s.locator('#phone').screenshot({{path:'{T}/'+n+'.png',omitBackground:true}})}}
for(const k of {list(D)}){{const p=await b.newPage({{viewport:{{width:480,height:480}}}});await p.goto('file://{T}/'+k+'.html');await p.waitForTimeout(300);await p.screenshot({{path:'{T}/'+k+'.png'}})}}await b.close()}})()'''
subprocess.run(['node', '-e', js], check=True)
for k in D: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{T}/{k}.png', '-c:v', 'libwebp', '-quality', '86', f'{G}/img/sq-{k}.webp'], check=True)
print(*(f'{f} {os.path.getsize(G + "/img/" + f) // 1024} KB' for f in sorted(os.listdir(G + '/img')) if f.startswith('sq-')), sep='\n')
