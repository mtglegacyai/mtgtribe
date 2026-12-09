"""Thumbnails, covers and vertical frames for PRENET's three official videos (MTG, 5 Dec 2026: "clean, not too busy, but ...
optimized for clicks"). python3 make.py writes <video>/thumb.html (YouTube 1920x1080), cover-9x16.html (TikTok, Reels: 1080x1920,
the grid-safe middle holds everything) and frame-9x16.html (the vertical post: the wide video sits in its hole). Then shoot.js,
shoot_cover.js and frame.js. Pictures are frames of PRENET's own videos; the four structures are drawn here."""
import os
D = os.path.dirname(os.path.abspath(__file__))
G = '#ffd955'; B = '#8fc1ff'
SV = {
 'Matrix': f'<svg viewBox="0 0 66 66"><circle cx="33" cy="12" r="8" fill="{G}"/><g fill="{B}"><circle cx="13" cy="40" r="7"/><circle cx="33" cy="40" r="7"/><circle cx="53" cy="40" r="7"/></g><g stroke="{B}" stroke-width="2.5"><line x1="33" y1="20" x2="13" y2="33"/><line x1="33" y1="20" x2="33" y2="33"/><line x1="33" y1="20" x2="53" y2="33"/></g><g fill="{B}" opacity=".55"><circle cx="9" cy="60" r="4"/><circle cx="17" cy="60" r="4"/><circle cx="29" cy="60" r="4"/><circle cx="37" cy="60" r="4"/><circle cx="49" cy="60" r="4"/><circle cx="57" cy="60" r="4"/></g></svg>',
 'Global Line': f'<svg viewBox="0 0 66 66"><line x1="6" y1="33" x2="60" y2="33" stroke="{B}" stroke-width="3"/><circle cx="10" cy="33" r="8" fill="{G}"/><g fill="{B}"><circle cx="28" cy="33" r="6"/><circle cx="43" cy="33" r="6"/><circle cx="57" cy="33" r="6"/></g></svg>',
 'Unilevel': f'<svg viewBox="0 0 66 66"><circle cx="33" cy="12" r="8" fill="{G}"/><g stroke="{B}" stroke-width="2.5"><line x1="33" y1="20" x2="8" y2="44"/><line x1="33" y1="20" x2="22" y2="44"/><line x1="33" y1="20" x2="33" y2="44"/><line x1="33" y1="20" x2="44" y2="44"/><line x1="33" y1="20" x2="58" y2="44"/></g><g fill="{B}"><circle cx="8" cy="48" r="6"/><circle cx="22" cy="48" r="6"/><circle cx="33" cy="48" r="6"/><circle cx="44" cy="48" r="6"/><circle cx="58" cy="48" r="6"/></g></svg>',
 'Binary': f'<svg viewBox="0 0 66 66"><circle cx="33" cy="12" r="8" fill="{G}"/><g stroke="{B}" stroke-width="2.5"><line x1="33" y1="20" x2="17" y2="38"/><line x1="33" y1="20" x2="49" y2="38"/><line x1="17" y1="44" x2="9" y2="58"/><line x1="17" y1="44" x2="25" y2="58"/><line x1="49" y1="44" x2="41" y2="58"/><line x1="49" y1="44" x2="57" y2="58"/></g><g fill="{B}"><circle cx="17" cy="42" r="7"/><circle cx="49" cy="42" r="7"/></g><g fill="{B}" opacity=".55"><circle cx="9" cy="60" r="4.5"/><circle cx="25" cy="60" r="4.5"/><circle cx="41" cy="60" r="4.5"/><circle cx="57" cy="60" r="4.5"/></g></svg>'}
TILES = '<div class="tiles">' + ''.join(f'<div class="tile">{SV[n]}<b>{n}</b></div>' for n in SV) + '</div>'
V = {
 'teaser': dict(pill='OFFICIAL TEASER', l1='When Will You', l2='Join?', s1=160, s2=330, img='teaser.jpg', pos='50% 45%',
                chip=('🌍', '100K+ Already Joined', '229 COUNTRIES · FREE TO JOIN'), vtitle=('When Will You', 'Join?')),
 'intro': dict(pill='OFFICIAL INTRO', l1='Stop Starting', l2='From Zero', s1=160, s2=228, img='intro.jpg', pos='62% 40%',
               chip=('🏗️', 'Build Once', "CONNECT TO WHAT'S NEXT"), vtitle=('Stop Starting', 'From Zero')),
 'what': dict(pill='OFFICIAL EXPLAINER', l1='What Is', l2='PRENET?', s1=170, s2=280, img='mirror.jpg', pos='70% 50%',
              chip=('🔁', 'Never Start From Zero', "BUILD ONCE · CONNECT TO WHAT'S NEXT"), vtitle=('What Is', 'PRENET?')),
 'how': dict(pill='HOW IT WORKS', l1='1 Free Sign-Up', l2='4 Teams', s1=150, s2=300, img='city.jpg', pos='50% 50%', tiles=True,
             chip=('✔️', 'Placed In All 4 At Once', 'MATRIX · GLOBAL LINE · UNILEVEL · BINARY'), vtitle=('1 Free Sign-Up', '4 Teams')),
}
HEAD = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:'Anton';src:url(../../Anton-Regular.ttf)}
@font-face{font-family:'Manrope';font-weight:200 800;src:url(../../../../prenet/fonts/manrope-latin.woff2)}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:WWpx;height:HHpx;overflow:hidden}
body{font-family:'Manrope','Noto Color Emoji',sans-serif;color:#fff;position:relative;background:linear-gradient(170deg,#0a1440,#050a1e)}
.e{font-family:'Noto Color Emoji'}
.pic{position:absolute;background-size:cover}
.pill{position:absolute;display:inline-flex;align-items:center;gap:16px;height:78px;padding:0 34px;border-radius:999px;background:#ff3b5c;color:#fff;font:800 36px/1 'Manrope';letter-spacing:.1em;white-space:nowrap;box-shadow:0 0 50px rgba(255,59,92,.5)}
.pill i{width:18px;height:18px;border-radius:50%;background:#fff;display:inline-block}
.logo{position:absolute;filter:drop-shadow(0 0 24px rgba(255,190,60,.55)) drop-shadow(0 4px 10px rgba(0,0,0,.8))}
.h{position:absolute;font-family:'Anton';text-transform:uppercase;white-space:nowrap;transform:skewX(-9deg);line-height:1}
.w{color:#fff;filter:drop-shadow(0 7px 0 #7c8fbf) drop-shadow(0 18px 30px rgba(0,0,0,.85))}
.g{background:linear-gradient(180deg,#fffbe6 0%,#ffe27a 38%,#f5b60f 62%,#c98700 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 9px 0 #7a4a00) drop-shadow(0 0 40px rgba(255,190,40,.55)) drop-shadow(0 20px 30px rgba(0,0,0,.8))}
.card{position:absolute;display:flex;align-items:center;gap:22px;padding:0 32px 0 20px;height:140px;border-radius:30px;background:#fff;color:#0b1236;white-space:nowrap;box-shadow:0 0 0 5px rgba(245,192,42,.9),0 0 50px rgba(245,192,42,.4),0 26px 60px rgba(0,0,0,.6)}
.card .ic{width:100px;height:100px;border-radius:24px;display:grid;place-items:center;font-size:58px;flex:none;background:linear-gradient(160deg,#ffe27a,#f5b60f)}
.card b{display:block;font:800 46px/1.05 'Manrope'}.card small{display:block;margin-top:8px;font:800 24px/1 'Manrope';letter-spacing:.08em;color:#4d5b86}
.tiles{position:absolute;display:grid;grid-template-columns:1fr 1fr;gap:26px}
.tile{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;border-radius:30px;background:linear-gradient(180deg,rgba(20,34,90,.94),rgba(8,14,44,.94));border:3px solid rgba(245,192,42,.75);box-shadow:0 0 40px rgba(245,192,42,.25),0 24px 50px rgba(0,0,0,.6)}
.tile svg{width:46%;height:auto}.tile b{font:400 50px/1 'Anton';text-transform:uppercase;letter-spacing:1px}
.url{position:absolute;left:50%;transform:translateX(-50%);display:flex;align-items:center;padding:18px 40px;border-radius:999px;background:linear-gradient(180deg,#ffe58a,#ffd955 40%,#f5b60f);color:#1b1300;font:800 46px/1 'Manrope';white-space:nowrap;box-shadow:inset 0 2px 0 rgba(255,255,255,.6),0 14px 40px rgba(245,192,42,.45)}
canvas{position:absolute;inset:0}
</style></head><body><canvas id="cv" width="WW" height="HH"></canvas>
"""
DOTS = """<script>const c=document.getElementById('cv').getContext('2d');let s=11;const r=()=>(s=(s*16807)%2147483647)/2147483647;
const P=[];for(let i=0;i<90;i++)P.push([r()*WW,r()*HH,1+r()*3]);c.lineWidth=1;
for(const a of P)for(const b of P){const d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(d<170){c.strokeStyle=`rgba(143,193,255,${0.12*(1-d/170)})`;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke()}}
for(const[x,y,rr]of P){c.fillStyle='rgba(255,217,85,.7)';c.shadowColor='#ffd955';c.shadowBlur=12;c.beginPath();c.arc(x,y,rr,0,7);c.fill()}</script></body></html>"""
LOGO = '../../../../prenet/img/prenet-logo-352.webp'
def chip(v, style):
    e, b, sm = v['chip']
    return f'<div class="card" style="{style}"><div class="ic e">{e}</div><div><b>{b}</b><small>{sm}</small></div></div>'
def yt(k, v):
    h = HEAD.replace('WW', '1920').replace('HH', '1080')
    if v.get('tiles'):
        pic = (f'<div class="pic" style="inset:0;background-image:url({v["img"]});background-position:{v["pos"]};opacity:.28;filter:blur(3px)"></div>'
               '<div class="pic" style="inset:0;background:linear-gradient(90deg,#050a1e 0%,rgba(5,10,30,.75) 55%,rgba(5,10,30,.55) 100%)"></div>'
               + TILES.replace('class="tiles"', 'class="tiles" style="left:1110px;top:170px;width:740px;grid-auto-rows:330px"'))
    else:
        pic = (f'<div class="pic" style="left:700px;top:0;width:1220px;height:1080px;background-image:url({v["img"]});background-position:{v["pos"]}"></div>'
               '<div class="pic" style="left:700px;top:0;width:700px;height:1080px;background:linear-gradient(90deg,#060c26,rgba(6,12,38,0))"></div>'
               '<div class="pic" style="left:0;top:0;width:1920px;height:1080px;background:linear-gradient(0deg,rgba(5,10,30,.55),transparent 35%)"></div>')
    body = (pic + '</canvas>' +
            f'<div class="pill" style="left:70px;top:62px"><i></i>PRENET · {v["pill"]}</div>'
            f'<img class="logo" src="{LOGO}" style="right:60px;top:46px;height:92px" alt="">'
            f'<div class="h w" style="left:66px;top:200px;font-size:{v["s1"]}px">{v["l1"]}</div>'
            f'<div class="h g" style="left:66px;top:{200 + v["s1"] + 6}px;font-size:{v["s2"]}px">{v["l2"]}</div>'
            + chip(v, f'left:66px;top:{200 + v["s1"] + v["s2"] + 60}px;transform:rotate(-1.5deg)'))
    # the network dots sit under the picture for the photo thumbnails
    return h.replace('<canvas id="cv" width="1920" height="1080"></canvas>', '<canvas id="cv" width="1920" height="1080"></canvas>' + body.replace('</canvas>', '')) + DOTS.replace('WW', '1920').replace('HH', '1080')
def cover(k, v, frame=False):
    h = HEAD.replace('WW', '1080').replace('HH', '1920')
    t1, t2 = v['vtitle']; s1 = min(v['s1'], 150) if not frame else 120; s2 = int(v['s2'] * (0.9 if not frame else 0.66))
    if frame:   # the vertical post: title on top, the wide video in the middle (hole at y 700, 1080x608), the address below
        mid = '<div style="position:absolute;left:0;top:696px;width:1080px;height:616px;background:#000;border-top:4px solid #f5c02a;border-bottom:4px solid #f5c02a;box-shadow:0 0 60px rgba(245,192,42,.35)"></div>'
        foot = (f'<div style="position:absolute;left:0;width:1080px;top:1350px;text-align:center;font:800 40px \'Manrope\';color:#cfe0ff">Claim your free place <span class="e">👇</span></div>'
                f'<div class="url" style="top:1420px">mtgtribe.com/prenet</div>')
        top = 330
    else:
        mid = (TILES.replace('class="tiles"', 'class="tiles" style="left:160px;top:900px;width:760px;grid-auto-rows:255px;gap:20px"') if v.get('tiles') else
               f'<div class="pic" style="left:60px;top:930px;width:960px;height:600px;border-radius:36px;background-image:url({v["img"]});background-position:{v["pos"]};box-shadow:0 0 0 6px #f5c02a,0 0 70px rgba(245,192,42,.45),0 30px 70px rgba(0,0,0,.6)"></div>')
        foot = chip(v, 'left:50%;top:1500px;transform:translateX(-50%) rotate(-1.5deg)') + '<div class="url" style="top:1752px">mtgtribe.com/prenet</div>'
        top = 360
    body = (f'<img class="logo" src="{LOGO}" style="left:50%;top:108px;height:92px;transform:translateX(-50%)" alt="">'
            f'<div class="pill" style="left:50%;top:{top - 100}px;transform:translateX(-50%)"><i></i>PRENET · {v["pill"]}</div>'
            f'<div class="h w" style="left:0;width:1080px;text-align:center;top:{top}px;font-size:{s1}px;transform-origin:50% 100%">{t1}</div>'
            f'<div class="h g" style="left:0;width:1080px;text-align:center;top:{top + s1 + 4}px;font-size:{s2}px;transform-origin:50% 100%">{t2}</div>'
            + mid + foot)
    return h + body + DOTS.replace('WW', '1080').replace('HH', '1920')
for k, v in V.items():
    os.makedirs(os.path.join(D, k), exist_ok=True)
    for name, html in (('thumb.html', yt(k, v)), ('cover-9x16.html', cover(k, v)), ('frame-9x16.html', cover(k, v, True))):
        open(os.path.join(D, k, name), 'w').write(html.replace('url(' + v['img'] + ')', 'url(../' + v['img'] + ')'))
print('written')
