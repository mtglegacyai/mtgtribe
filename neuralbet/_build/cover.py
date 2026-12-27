#!/usr/bin/env python3
"""The cover of the app walkthrough (16:9, the middle clear for the play button) and its 9:16 poster for the pop-up phone.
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
for w in (640, 960, 1280): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', T + '/c.png', '-vf', f'scale={w}:-1:flags=lanczos', '-c:v', 'libwebp', '-quality', '84', f'{N}-cover-{w}.webp'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', T + '/c.png', '-q:v', '3', f'{N}-cover-1280.jpg'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', T + '/home.png', '-vf', 'scale=480:-1:flags=lanczos', '-c:v', 'libwebp', '-quality', '78', f'{N}-poster.webp'], check=True)
print(*(f'{f} {os.path.getsize(G + "/img/" + f) // 1024} KB' for f in sorted(os.listdir(G + '/img'))), sep='\n')
