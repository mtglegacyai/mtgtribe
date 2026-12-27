#!/usr/bin/env python3
"""Extra social images for the weekly Canton report (MTG, 29 Nov 2026: "let's move like this from today going forward").

    python3.12 tools/canton-weekly/social.py tools/canton-weekly/data/DATE.json [OUT_DIR]

Writes (default OUT_DIR /tmp/canton-social/DATE, never committed, the site does not need them):
  canton-weekly-DATE-square.jpg              1080x1080  WhatsApp groups, Facebook post, WhatsApp Status
  canton-weekly-DATE-x-1600x900.jpg          1600x900   X (Twitter), wide, nothing near the edges so X never crops it
  canton-weekly-DATE-x-portrait-1080x1350.jpg 1080x1350 X on phones, shown big and uncropped
  canton-weekly-DATE-vertical-1080x1920.jpg  1080x1920  Facebook and Instagram Reels covers, Telegram and WhatsApp Status
                                                        (everything inside the middle 3:4, y 240 to 1680, so the Instagram grid keeps it)
  canton-weekly-DATE-pinterest-1000x1500.jpg 1000x1500  Pinterest pin (2:3)
Same look as thumb.py (price, weekly move, hook, MTG's photo, the week's chart, the report address). Run after thumb.py,
then send MTG the numbered files in OUT_DIR/pack/ (one thumbnail per platform, in his order) and og.jpg in the posting pack.
"""
import sys, json, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import thumb as T
d = json.load(open(sys.argv[1], encoding="utf-8"))
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join("/tmp/canton-social", d["date"])
os.makedirs(OUT, exist_ok=True)
move, move_label = T.move_from(d)
DOWN = move.startswith("-")
MOVE = (f'<span class="move {"dn" if DOWN else "up"}">{"▼" if DOWN else "▲"} {T.esc(move.lstrip("+-"))}<small>{T.esc(move_label.upper())}</small></span>' if move else "")
HOOK = T.esc(T.hook_from(d))
PRICE = T.esc(d["price_short"])
DATE_SHORT = re.sub(r"(\d+) (\w{3})\w* (\d{4})", lambda m: f"{m.group(1)} {m.group(2).upper()} {m.group(3)}", d["date_h"])
URL = "mtgtribe.com/canton-weekly/" + d["date"]
FONT="@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@500;700;800&family=Outfit:wght@700;800;900&display=block');"
BASE=""".bg{position:absolute;inset:0;background:radial-gradient(900px 640px at 0% -10%,rgba(242,173,60,.32),transparent 62%),radial-gradient(800px 560px at 100% 100%,rgba(242,173,60,.22),transparent 64%),linear-gradient(180deg,#0a0b0d,#050607)}
.chart{position:absolute;inset:0;width:100%;height:100%}
.frame{position:absolute;border-radius:40px;box-shadow:inset 0 0 0 3px rgba(242,173,60,.45)}
.pill{display:inline-flex;align-items:center;gap:12px;padding:14px 24px;border-radius:999px;border:2px solid rgba(242,173,60,.7);background:rgba(10,8,4,.75);color:#ffe2aa;font:800 22px/1 'DM Sans';letter-spacing:.14em}
.pill i{width:12px;height:12px;border-radius:50%;background:#f2ad3c;box-shadow:0 0 12px #f2ad3c}
.k{color:#e8b862;font:800 28px/1 'DM Sans';letter-spacing:.2em}
.price{font:900 190px/.92 'Outfit';letter-spacing:-.045em;background:linear-gradient(180deg,#fff6dd,#ffd47c 38%,#f2ad3c 70%,#c27a14);-webkit-background-clip:text;background-clip:text;color:transparent}
.move{display:inline-flex;flex-direction:column;gap:8px;padding:14px 20px;border-radius:18px;font:900 48px/1 'Outfit';color:#ffb4a2;background:rgba(255,110,90,.14);border:2px solid rgba(255,138,122,.55)}
.move small{font:800 17px/1 'DM Sans';letter-spacing:.16em}
.hook{font:900 64px/1.02 'Outfit';text-transform:uppercase;text-shadow:0 6px 24px rgba(0,0,0,.6)}
.ring{border-radius:50%;padding:9px;background:conic-gradient(from 210deg,#7a4a0c,#ffe2aa,#f2ad3c,#c27a14,#ffe2aa,#7a4a0c);box-shadow:0 0 0 6px rgba(4,5,6,.9),0 0 70px rgba(242,173,60,.45)}
.ring img{display:block;width:100%;height:100%;border-radius:50%;object-fit:cover}
.who{padding:12px 20px;border-radius:14px;background:rgba(6,6,7,.85);border:2px solid rgba(242,173,60,.45);font:800 23px/1 'Outfit';white-space:nowrap}.who span{color:#e8b862}
.url{display:inline-flex;align-items:center;gap:14px;height:66px;padding:0 28px 0 10px;border-radius:999px;background:linear-gradient(180deg,#ffe2aa,#f2ad3c);color:#1a1205;font:800 27px/1 'DM Sans';box-shadow:0 10px 30px rgba(242,173,60,.3);white-space:nowrap}
.url i{display:grid;place-items:center;width:46px;height:46px;border-radius:50%;background:#1a1205;color:#ffe2aa;font:900 19px/1 'DM Sans';font-style:normal}
.mtg{display:flex;flex-direction:column;align-items:center;gap:16px}.move.up{color:#9ff5c6;background:rgba(61,220,132,.13);border:2px solid rgba(61,220,132,.5)}"""
def page(W,H,css,body,box):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{FONT}*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#040506;color:#fff;font-family:'DM Sans',sans-serif;position:relative}}{BASE}{css}</style></head><body>
<div class="bg"></div>{T.chart(d, W, H, box)}<div class="vig"></div>{body}</body></html>'''
common=lambda: dict(logo=f'<img class="logo" src="file://{T.LOGO}" alt="">', ring=f'<div class="ring"><img src="file://{T.PHOTO}" alt=""></div>')
c=common()
# 16:9, 1600x900, everything inside a wide safe zone so any X crop keeps it
x169=page(1600,900,""".vig{position:absolute;inset:0;background:linear-gradient(90deg,rgba(4,5,6,.93) 0%,rgba(4,5,6,.55) 55%,rgba(4,5,6,.2) 85%)}
.frame{inset:20px}.logo{position:absolute;left:120px;top:96px;height:50px}.pill{position:absolute;right:120px;top:92px}
.k{position:absolute;left:120px;top:196px}.row{position:absolute;left:114px;top:236px;display:flex;align-items:flex-end;gap:24px}.move{margin-bottom:20px}
.hook{position:absolute;left:120px;top:460px;width:820px}.mtg{position:absolute;right:130px;top:220px}.ring{width:340px;height:340px}
.url{position:absolute;left:120px;bottom:96px}""",
f'''<div class="frame"></div>{c["logo"]}<div class="pill"><i></i>WEEKLY REPORT · {DATE_SHORT}</div><p class="k">CANTON COIN (CC)</p>
<div class="row"><p class="price">{PRICE}</p>{MOVE}</div>
<p class="hook">{HOOK}</p><div class="mtg">{c["ring"]}<div class="who">MTG 👑 <span>| Your Digital Architect</span></div></div>
<div class="url"><i>▶</i>{URL}</div>''',(60,1540,560,800))
# 4:5 portrait, 1080x1350: X shows this large and uncropped on phones
x45=page(1080,1350,""".vig{position:absolute;inset:0;background:linear-gradient(180deg,rgba(4,5,6,.92) 0%,rgba(4,5,6,.5) 50%,rgba(4,5,6,.2) 75%,rgba(4,5,6,.75) 100%)}
.frame{inset:20px}.logo{position:absolute;left:80px;top:84px;height:56px}.pill{position:absolute;right:80px;top:84px;font-size:20px}
.k{position:absolute;left:80px;top:200px}.row{position:absolute;left:74px;top:244px;display:flex;align-items:flex-end;gap:24px}.move{margin-bottom:20px}
.hook{position:absolute;left:80px;top:470px;width:920px;font-size:76px}.mtg{position:absolute;left:0;right:0;top:720px}.ring{width:330px;height:330px}
.url{position:absolute;left:50%;transform:translateX(-50%);bottom:90px}""",
f'''<div class="frame"></div>{c["logo"]}<div class="pill"><i></i>WEEKLY REPORT · {DATE_SHORT}</div><p class="k">CANTON COIN (CC)</p>
<div class="row"><p class="price">{PRICE}</p>{MOVE}</div>
<p class="hook">{HOOK}</p><div class="mtg">{c["ring"]}<div class="who">MTG 👑 <span>| Your Digital Architect</span></div></div>
<div class="url"><i>▶</i>{URL}</div>''',(40,1040,960,1180))

# 9:16, 1080x1920 (MTG, 13 Dec 2026: Instagram, Facebook, Pinterest and YouTube every week; no TikTok since 21 Dec 2026). Content stays in y 260 to 1660.
v916=page(1080,1920,""".vig{position:absolute;inset:0;background:linear-gradient(180deg,rgba(4,5,6,.95) 0%,rgba(4,5,6,.55) 45%,rgba(4,5,6,.2) 70%,rgba(4,5,6,.85) 100%)}
.frame{inset:24px}.logo{position:absolute;left:80px;top:270px;height:60px}.pill{position:absolute;right:80px;top:272px;font-size:20px}
.k{position:absolute;left:80px;top:400px;font-size:32px}.row{position:absolute;left:72px;top:448px;display:flex;align-items:flex-end;gap:24px}.price{font-size:200px}.move{margin-bottom:22px}
.hook{position:absolute;left:80px;top:690px;width:920px;font-size:84px}.mtg{position:absolute;left:0;right:0;top:1090px}.ring{width:330px;height:330px}
.url{position:absolute;left:50%;transform:translateX(-50%);top:1560px;font-size:30px}""",
f'''<div class="frame"></div>{c["logo"]}<div class="pill"><i></i>WEEKLY REPORT · {DATE_SHORT}</div><p class="k">CANTON COIN (CC)</p>
<div class="row"><p class="price">{PRICE}</p>{MOVE}</div>
<p class="hook">{HOOK}</p><div class="mtg">{c["ring"]}<div class="who">MTG 👑 <span>| Your Digital Architect</span></div></div>
<div class="url"><i>▶</i>{URL}</div>''',(40,1040,1180,1520))
# 2:3, 1000x1500, Pinterest pin
pin=page(1000,1500,""".vig{position:absolute;inset:0;background:linear-gradient(180deg,rgba(4,5,6,.93) 0%,rgba(4,5,6,.5) 50%,rgba(4,5,6,.2) 75%,rgba(4,5,6,.8) 100%)}
.frame{inset:20px}.logo{position:absolute;left:70px;top:80px;height:54px}.pill{position:absolute;right:70px;top:80px;font-size:18px}
.k{position:absolute;left:70px;top:200px}.row{position:absolute;left:64px;top:244px;display:flex;align-items:flex-end;gap:22px}.price{font-size:176px}.move{margin-bottom:20px}
.hook{position:absolute;left:70px;top:470px;width:860px;font-size:74px}.mtg{position:absolute;left:0;right:0;top:820px}.ring{width:320px;height:320px}
.url{position:absolute;left:50%;transform:translateX(-50%);bottom:84px;font-size:25px}""",
f'''<div class="frame"></div>{c["logo"]}<div class="pill"><i></i>WEEKLY REPORT · {DATE_SHORT}</div><p class="k">CANTON COIN (CC)</p>
<div class="row"><p class="price">{PRICE}</p>{MOVE}</div>
<p class="hook">{HOOK}</p><div class="mtg">{c["ring"]}<div class="who">MTG 👑 <span>| Your Digital Architect</span></div></div>
<div class="url"><i>▶</i>{URL}</div>''',(40,960,1060,1320))

S = 1080
h = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@500;700;800&family=Outfit:wght@700;800;900&display=block');
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:{S}px;height:{S}px;overflow:hidden;background:#040506;color:#fff;font-family:'DM Sans',sans-serif}}
.bg{{position:absolute;inset:0;background:radial-gradient(800px 600px at 0% -10%,rgba(242,173,60,.32),transparent 62%),radial-gradient(700px 520px at 100% 100%,rgba(242,173,60,.22),transparent 64%),linear-gradient(180deg,#0a0b0d,#050607)}}
.chart{{position:absolute;inset:0;width:100%;height:100%}}
.vig{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(4,5,6,.92) 0%,rgba(4,5,6,.55) 55%,rgba(4,5,6,.15) 80%,rgba(4,5,6,.7) 100%)}}
.frame{{position:absolute;inset:18px;border-radius:40px;box-shadow:inset 0 0 0 3px rgba(242,173,60,.45)}}
.logo{{position:absolute;left:70px;top:66px;height:56px}}
.pill{{position:absolute;top:68px;right:70px;display:flex;align-items:center;gap:12px;height:52px;padding:0 24px;border-radius:999px;border:2px solid rgba(242,173,60,.7);background:rgba(10,8,4,.75);color:#ffe2aa;font:800 21px/1 'DM Sans';letter-spacing:.14em}}
.pill i{{width:12px;height:12px;border-radius:50%;background:#f2ad3c;box-shadow:0 0 12px #f2ad3c}}
.k{{position:absolute;left:70px;top:178px;color:#e8b862;font:800 28px/1 'DM Sans';letter-spacing:.2em}}
.row{{position:absolute;left:64px;top:222px;display:flex;align-items:flex-end;gap:26px}}
.price{{font:900 196px/.92 'Outfit';letter-spacing:-.045em;background:linear-gradient(180deg,#fff6dd,#ffd47c 38%,#f2ad3c 70%,#c27a14);-webkit-background-clip:text;background-clip:text;color:transparent}}
.move{{margin-bottom:22px;display:inline-flex;flex-direction:column;gap:8px;padding:14px 20px;border-radius:18px;font:900 48px/1 'Outfit';color:#ffb4a2;background:rgba(255,110,90,.14);border:2px solid rgba(255,138,122,.55)}}
.move small{{font:800 17px/1 'DM Sans';letter-spacing:.16em}}
.hook{{position:absolute;left:70px;top:450px;width:600px;font:900 66px/1.02 'Outfit';text-transform:uppercase;text-shadow:0 6px 24px rgba(0,0,0,.6)}}
.mtg{{position:absolute;right:70px;top:440px;display:flex;flex-direction:column;align-items:center;gap:16px}}
.ring{{width:300px;height:300px;border-radius:50%;padding:9px;background:conic-gradient(from 210deg,#7a4a0c,#ffe2aa,#f2ad3c,#c27a14,#ffe2aa,#7a4a0c);box-shadow:0 0 0 6px rgba(4,5,6,.9),0 0 70px rgba(242,173,60,.45)}}
.ring img{{display:block;width:100%;height:100%;border-radius:50%;object-fit:cover}}
.who{{padding:12px 20px;border-radius:14px;background:rgba(6,6,7,.85);border:2px solid rgba(242,173,60,.45);font:800 23px/1 'Outfit';white-space:nowrap}}.who span{{color:#e8b862}}
.tags{{position:absolute;left:70px;top:820px;display:flex;gap:14px}}
.tags span{{padding:12px 20px;border-radius:14px;border:2px solid rgba(242,173,60,.4);background:rgba(10,8,4,.7);font:800 24px/1 'DM Sans';color:#f1e3c4}}
.url{{position:absolute;left:70px;bottom:62px;display:inline-flex;align-items:center;gap:14px;height:70px;padding:0 30px 0 12px;border-radius:999px;background:linear-gradient(180deg,#ffe2aa,#f2ad3c);color:#1a1205;font:800 29px/1 'DM Sans';box-shadow:0 10px 30px rgba(242,173,60,.3)}}
.url i{{display:grid;place-items:center;width:48px;height:48px;border-radius:50%;background:#1a1205;color:#ffe2aa;font:900 20px/1 'DM Sans';font-style:normal}}
.move.up{{color:#9ff5c6;background:rgba(61,220,132,.13);border:2px solid rgba(61,220,132,.5)}}</style></head><body>
<div class="bg"></div>{T.chart(d, S, S, (40, S-40, 640, 900))}<div class="vig"></div><div class="frame"></div>
<img class="logo" src="file://{T.LOGO}" alt="">
<div class="pill"><i></i>WEEKLY REPORT · {DATE_SHORT}</div>
<p class="k">CANTON COIN (CC)</p>
<div class="row"><p class="price">{PRICE}</p>{MOVE}</div>
<p class="hook">{HOOK}</p>
<div class="mtg"><div class="ring"><img src="file://{T.PHOTO}" alt=""></div><div class="who">MTG 👑 <span>| Your Digital Architect</span></div></div>
<div class="tags"><span>📐 Levels</span><span>🎯 3 scenarios</span><span>📈 CNTN</span></div>
<div class="url"><i>▶</i>{URL}</div>
</body></html>'''

base = os.path.join(OUT, "canton-weekly-" + d["date"])
res = {"square": T.shoot(h, S, S, base + "-square.jpg"),
       "x_wide": T.shoot(x169, 1600, 900, base + "-x-1600x900.jpg"),
       "x_portrait": T.shoot(x45, 1080, 1350, base + "-x-portrait-1080x1350.jpg"),
       "vertical": T.shoot(v916, 1080, 1920, base + "-vertical-1080x1920.jpg"),
       "pinterest": T.shoot(pin, 1000, 1500, base + "-pinterest-1000x1500.jpg")}
# One numbered thumbnail per platform, in MTG's order (MTG, 13 Dec 2026: "thumbnails for each social platform, all the time").
import shutil
yt = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "canton-weekly", d["date"], "poster.jpg")
PACK = [("1-pinterest-pin-1000x1500.jpg", res["pinterest"]),
        ("2-facebook-reels-cover-1080x1920.jpg", res["vertical"]), ("2-facebook-feed-1080x1080.jpg", res["square"]),
        ("3-telegram-status-1080x1920.jpg", res["vertical"]), ("4-instagram-reels-cover-1080x1920.jpg", res["vertical"]),
        ("5-youtube-thumbnail-1920x1080.jpg", yt if os.path.exists(yt) else None), ("6-x-1600x900.jpg", res["x_wide"]),
        ("7-whatsapp-group-1080x1080.jpg", res["square"]), ("8-whatsapp-status-1080x1350.jpg", res["x_portrait"])]
pack = os.path.join(OUT, "pack"); os.makedirs(pack, exist_ok=True)
res["pack"] = []
for name, src in PACK:
    if src:
        shutil.copyfile(src, os.path.join(pack, name)); res["pack"].append(os.path.join(pack, name))
    else:
        res.setdefault("warnings", []).append(f"{name}: poster.jpg missing, run thumb.py first")
print(json.dumps(res))
