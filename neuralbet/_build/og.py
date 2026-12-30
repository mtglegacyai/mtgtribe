#!/usr/bin/env python3
"""The social previews of the Neural Bet guide (1200 x 630, one per page): python3 neuralbet/_build/og.py [name ...]
Each one is the page's own moving scene (or a picture from its film), stopped at its clearest moment, next to one short headline. Run build.py first (the pictures come from the built
pages, served from this folder for a moment). Writes assets/og/neuralbet-<name>.jpg; then run tools/og/check_og.py."""
import functools, http.server, json, os, subprocess, sys, threading
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); B = 'mtgtribe.com/neuralbet'
# name: (path, headline with its coloured part, one line, second of the scene or what to show, address after /neuralbet)
P = {'home': ('', 'Neural Bet, <em>Explained In Motion</em>', '14 short pages you can watch and touch. Free.', 6.6, ''),
     'dashboard': ('dashboard/', 'Every Page, <em>One Tap Away</em>', 'The Neural Bet guide, in one place.', '.gp .tls', '/dashboard'),
     'what-is-neural-bet': ('what-is-neural-bet/', 'What Is <em>Neural Bet?</em>', 'The whole idea, explained in 3D.', '/tools/neuralbet-film/what/og.webp', ''),
     'how-it-works': ('how-it-works/', 'How Does <em>Neural Bet Work?</em>', 'Five steps, explained in 3D.', '/tools/neuralbet-film/how/og.webp', ''),
     'founders': ('founders/', 'Who Is Behind <em>Neural Bet?</em>', 'Meet the two co-founders. Explained in 3D.', '/tools/neuralbet-film/team/og.webp', ''),
     'the-app': ('the-app/', 'Inside The <em>Neural Bet App</em>', 'Open it, fund it, follow it. In 3D.', '/tools/neuralbet-film/app/og.webp', ''),
     'daily-tracking': ('daily-tracking/', 'What Will You <em>See Each Day?</em>', 'One day, line by line. In 3D.', '/tools/neuralbet-film/daily/og.webp', ''),
     'where-your-money-goes': ('where-your-money-goes/', 'Where Does <em>Your Money Go?</em>', 'Your wallet, the switch, the loan. In 3D.', '/tools/neuralbet-film/money/og.webp', ''),
     'deposits-and-withdrawals': ('deposits-and-withdrawals/', 'Deposits And <em>Withdrawals</em>', 'From $100 in, from $5 out. In 3D.', '/tools/neuralbet-film/io/og.webp', ''),
     'profit-split': ('profit-split/', 'Who Gets <em>The Gain?</em>', '50, 35 and 15, in dollars.', 14.6, '/profit-split'),
     'results': ('results/', '290 Days, <em>One By One</em>', 'What Neural Bet publishes, in 3D.', 4.6, '/results'),
     'numbers': ('numbers/', 'It Starts <em>At $100</em>', 'Every number, at a glance.', 3.4, '/numbers'),
     'risks': ('risks/', 'What Are <em>The Risks?</em>', 'Four real ones, in plain words.', 8.4, '/risks'),
     'terms': ('terms/', 'What Do The <em>Terms Say?</em>', 'Ten lines that matter, in plain words.', 12.6, '/terms'),
     'is-neural-bet-legit': ('is-neural-bet-legit/', 'Is Neural Bet <em>Legit?</em>', '8 questions, 8 short answers.', 8.6, ''),
     'get-started': ('get-started/', 'Get Started In <em>5 Steps</em>', 'One easy step at a time, from $100.', 6.6, ''),
     'simulator': ('simulator/', 'What Could It <em>Add Up To?</em>', 'You choose the percentage. Not a forecast.', '.smx .stg', '/simulator'),
     'answers': ('answers/', 'Neural Bet: <em>Quick Answers</em>', 'Minimum, withdrawals, login, legit?', 'QA', '/answers'),
     'basics-what-is-a-prediction-market': ('basics/what-is-a-prediction-market/', 'What Is A <em>Prediction Market?</em>', 'One rainy question explains it.', 15.6, ''),
     'basics-how-to-read-prices': ('basics/how-to-read-prices/', '48¢ Means A <em>48% Chance</em>', 'Picture 100 people.', '.sec .pan', ''),
     'basics-fees': ('basics/fees/', 'What Do The <em>Fees Take?</em>', 'Both exchanges, at every price.', '#fees', ''),
     'basics-check-two-prices': ('basics/check-two-prices/', 'Is There <em>A Gap?</em>', 'Two prices in, both fees counted.', '#sim .pan', '')}
QA = ''.join(f'<p>{q}<b>+</b></p>' for q in ('Is Neural Bet legit?', 'What is the minimum deposit?', 'How long does a withdrawal take?', 'Who is behind Neural Bet?'))
CSS = '''html,body{overflow:hidden!important;height:630px}body *{visibility:hidden!important}#og,#og *,.OGX,.OGX *{visibility:visible!important}.OGX .ctl,.OGX .chips,.OGX .say0,.OGX .sub,.OGX [hidden]{display:none!important}
#og{position:fixed;inset:0;z-index:50;pointer-events:none}#og .l{position:absolute;left:56px;top:0;bottom:0;width:470px;display:flex;flex-direction:column;justify-content:center;gap:20px}
#og h1{margin:0;padding:0;text-align:left;font:700 66px/1.04 "Sora",sans-serif;letter-spacing:-.045em;text-wrap:balance}#og h1 em{display:block;width:max-content;white-space:nowrap}.mtg-ud{display:none!important}.OGX .out{display:none!important}.OGX.free{transform:translateX(24px) scale(.88)!important}#og .s{margin:0;font:600 28px/1.32 "Manrope",sans-serif;color:#dbe5ff;text-wrap:balance}
#og .p{position:absolute;left:56px;top:40px;font:700 25px/1 "Manrope",sans-serif;color:#fff;background:linear-gradient(100deg,#2468e5,#7048e8);border-radius:14px;padding:13px 20px}#og .i{position:absolute;left:56px;bottom:40px;font:600 21px/1 "Manrope",sans-serif;color:#aab8dc}
#og .q{position:absolute;right:48px;top:112px;width:600px;display:grid;gap:18px}#og .q p{margin:0;display:flex;justify-content:space-between;padding:27px 30px;border-radius:24px;font:700 28px/1.2 "Sora",sans-serif;background:linear-gradient(150deg,rgba(150,180,255,.2),rgba(150,180,255,.05)),#0b1634;box-shadow:inset 0 0 0 1px rgba(170,195,255,.34)}#og .q b{color:#6db2ff}
.stg.OGX{position:fixed!important;left:520px!important;right:auto!important;top:0!important;width:680px!important;height:630px!important;min-height:0!important;border-radius:0!important;box-shadow:none!important;background:none!important;z-index:40;overflow:visible!important}
#og .f{position:absolute;right:0;top:0;width:720px;height:630px;object-fit:cover;-webkit-mask:linear-gradient(90deg,transparent,#000 26%);mask:linear-gradient(90deg,transparent,#000 26%)}#og .l,#og .p,#og .i{z-index:2}
.OGB{position:fixed!important;z-index:40;margin:0!important;transform-origin:100% 50%}'''
JS = r'''const {chromium}=require('playwright');const [base,out,css,qa,P,names]=JSON.parse(process.argv[1]);(async()=>{const b=await chromium.launch();const one=async n=>{const [u,h,s,x,a]=P[n];const p=await b.newPage({viewport:{width:1200,height:630}});p.on('pageerror',e=>console.log(n,'ERROR',e.message));await p.goto(base+u,{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(700);
await p.addStyleTag({content:css});await p.evaluate(([h,s,x,a,qa,addr])=>{const o=document.createElement('div');o.id='og';o.innerHTML=`<span class="p">${addr}${a}</span><div class="l"><h1>${h}</h1><p class="s">${s}</p></div><span class="i">An independent guide, by MTG \u{1F451}</span>`+(x==='QA'?`<div class="q">${qa}</div>`:x[0]==='/'?`<img class="f" src="${x}" alt="">`:'');
if(typeof x==='number'||x==='.smx .stg'){const e=document.querySelector(typeof x==='number'?'.stg':x);e.classList.add('OGX');for(let q=e.parentElement;q;q=q.parentElement){q.style.transform='none';q.style.filter='none';q.style.animation='none';q.style.contain='none';q.style.overflow='visible';q.style.isolation='auto';q.style.zIndex='auto'}document.body.append(e)}
else if(x!=='QA'&&x[0]!=='/'){const e=document.querySelector(x).cloneNode(true);e.classList.add('OGX','OGB');document.body.append(e);e.style.width=(x==='.gp .tls'?620:560)+'px';const r=e.getBoundingClientRect(),k=Math.min(612/r.width,560/r.height);e.style.right='40px';e.style.top=(315-r.height/2)+'px';e.style.transform=`scale(${k})`}
document.body.append(o);const H=o.querySelector('h1'),E=H.querySelector('em');let f=66;while(E.offsetWidth>476&&f>40)H.style.fontSize=--f+'px'},[h,s,x,a,qa,'mtgtribe.com/neuralbet']);await p.waitForTimeout(500);if(typeof x==='number')await p.evaluate(x=>(window.NBSTAGE||[]).forEach(s=>{s.pause();s.seek(x)}),x);await p.waitForTimeout(400);await p.screenshot({path:`${out}/neuralbet-${n}.jpg`,type:'jpeg',quality:84});await p.close()};
for(let i=0;i<names.length;i+=5)await Promise.all(names.slice(i,i+5).map(one));await b.close()})()'''
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=ROOT)); threading.Thread(target=srv.serve_forever, daemon=True).start()
names = sys.argv[1:] or list(P)
subprocess.run(['node', '-e', JS, json.dumps([f'http://127.0.0.1:{srv.server_port}/neuralbet/', f'{ROOT}/assets/og', CSS, QA, P, names])], check=True)
print(*(f'{n} {os.path.getsize(f"{ROOT}/assets/og/neuralbet-{n}.jpg")//1024} KB' for n in names), sep='\n')
