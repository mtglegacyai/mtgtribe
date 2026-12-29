#!/usr/bin/env python3
"""The app walkthrough's tall cover for the page and the pop-up phone (9:16, the middle clear for the play button), and its wide picture for the search data (16:9, never on a page).
python3 neuralbet/_build/cover.py <the walkthrough MP4>   writes neuralbet/img/neural-bet-app-walkthrough-*.{webp,jpg}
The two phones are the video's own Home (0:24, all amounts $0.00) and Menu (2:27) screens: never a screen with earnings on it."""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); G = os.path.dirname(HERE); T = tempfile.mkdtemp(); SRC = os.path.abspath(sys.argv[1]); N = G + '/img/neural-bet-app-walkthrough'
for n, t in (('home', 24), ('menu', 147.5)):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', SRC, '-frames:v', '1', f'{T}/{n}.png'], check=True)
html = f'''<meta charset="utf-8"><style>
@font-face{{font-family:B;src:url(file://{G}/fonts/sora.woff2);font-weight:100 800}}@font-face{{font-family:H;src:url(file://{G}/fonts/manrope.woff2);font-weight:100 900}}
*{{box-sizing:border-box;margin:0}}body{{width:1280px;height:720px;overflow:hidden;position:relative;color:#fff;background:radial-gradient(660px 560px at 84% 42%,#4a2ea0,transparent 74%),radial-gradient(620px 520px at 6% 6%,#12627a,transparent 72%),#070f2b}}
h1{{position:absolute;left:52px;top:166px;font:700 96px/1.02 B;letter-spacing:-.05em}}h1 b{{font-weight:700;background:linear-gradient(95deg,#62cfff,#8f8bff 70%,#b79bff);-webkit-background-clip:text;color:transparent;padding-right:.06em}}
p{{position:absolute;left:54px;top:500px;font:700 38px/1.2 H;color:#dbe5ff}}
.p{{position:absolute;width:290px;height:586px;border-radius:46px;overflow:hidden;border:4px solid #a9bdf5;box-shadow:0 40px 70px -20px #000,0 0 0 1px #0008;background:#0a0f18}}
.p img{{position:absolute;width:444px;left:-79px;top:-90px}}
.a{{left:822px;top:84px;z-index:2;transform:rotate(-3deg)}}.m{{left:1046px;top:128px;transform:rotate(6deg)}}</style>
<h1>See<br>Every<br><b>Screen</b></h1><p>The app, step by step</p><div class="p m"><img src="file://{T}/menu.png"></div><div class="p a"><img src="file://{T}/home.png"></div>'''
open(T + '/c.html', 'w').write(html)
subprocess.run(['node', '-e', f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch(),p=await b.newPage({{viewport:{{width:1280,height:720}}}});await p.goto('file://{T}/c.html');console.log(await p.evaluate(async()=>{{await document.fonts.load('700 96px B');await document.fonts.ready;return [...document.fonts].map(f=>f.family+' '+f.status).join()}}));await p.waitForTimeout(200);await p.screenshot({{path:'{T}/c.png'}});await b.close()}})()"], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', T + '/c.png', '-q:v', '3', f'{N}-cover-1280.jpg'], check=True)
# the tall cover (720 x 1280): the same look as the deposit tutorial's (tools/neuralbet-tutorial/covers.js), its middle (y 520 to 760) clear for the play button
tall = f'''<meta charset="utf-8"><style>
@font-face{{font-family:B;src:url(file://{G}/fonts/sora.woff2);font-weight:100 800}}@font-face{{font-family:H;src:url(file://{G}/fonts/manrope.woff2);font-weight:100 900}}
*{{box-sizing:border-box;margin:0}}body{{width:720px;height:1280px;overflow:hidden;position:relative;color:#fff;background:#050b24;text-align:center}}.g{{position:absolute}}
.t{{position:absolute;left:0;top:96px;width:720px}}.t i{{font:800 46px/1.2 H;font-style:normal}}h1{{font:800 118px/1 B;letter-spacing:-.055em;margin-top:10px}}h1 b{{display:inline-block;padding:0 .06em .12em 0;margin-bottom:-.12em;background:linear-gradient(100deg,#5fe0e0,#76aaff 45%,#b698ff);-webkit-background-clip:text;color:transparent}}
p{{font:700 42px/1.2 H;color:#dbe6ff;margin-top:4px}}
.p{{position:absolute;width:310px;height:640px;border-radius:50px;overflow:hidden;border:4px solid #a9bdf5;box-shadow:0 40px 70px -10px rgba(0,2,20,.9);background:#0a0f18}}.p img{{position:absolute;width:475px;left:-85px;top:-96px}}
.bot{{position:absolute;left:245px;top:1000px;width:230px;height:230px;background:url(file://{G}/img/bot.webp) 87.5% 0/900% 100% no-repeat}}</style>
<div class="g" style="left:-40%;top:-6%;width:110%;height:62%;background:radial-gradient(closest-side,rgba(30,190,190,.5),transparent)"></div><div class="g" style="right:-40%;top:14%;width:120%;height:76%;background:radial-gradient(closest-side,rgba(122,72,232,.55),transparent)"></div>
<div class="t"><i>Inside The App</i><h1><b>See Every</b><br><b>Screen</b></h1><p>Neural Bet, step by step</p></div>
<div class="p" style="left:374px;top:822px;transform:rotate(7deg)"><img src="file://{T}/menu.png"></div><div class="p" style="left:44px;top:798px;transform:rotate(-5deg)"><img src="file://{T}/home.png"></div><div class="bot"></div>'''
open(T + '/v.html', 'w').write(tall)
subprocess.run(['node', '-e', f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch(),p=await b.newPage({{viewport:{{width:720,height:1280}}}});await p.goto('file://{T}/v.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({{path:'{T}/v.png'}});await b.close()}})()"], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', T + '/v.png', '-c:v', 'libwebp', '-quality', '86', f'{N}-poster.webp'], check=True)
print(*(f'{f} {os.path.getsize(G + "/img/" + f) // 1024} KB' for f in sorted(os.listdir(G + '/img'))), sep='\n')
