"""Builds mtgtribe.com/cryptostocks/report/ (the full research behind the Crypto Stocks Radar) from report.md.

python3 cryptostocks/_build/report.py      (needs: pip install markdown)

The prices in the report are the closes of 11 Dec 2026; the live numbers are on the dashboard (/cryptostocks/).
"""
import json, os, re, sys, markdown

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "report.md")
OUT = os.path.join(HERE, "..", "report", "index.html")
URL = "https://mtgtribe.com/cryptostocks/report/"
OG = "https://mtgtribe.com/assets/og/crypto-stocks-report.jpg?v=1"
DESC = ("Research on about 40 small listed crypto companies (December 2026): AI miners, exchanges, crypto treasury companies "
        "and the JSE option, with market values, signed contracts, warning signs, and how to buy them from South Africa.")

md = open(SRC, encoding="utf-8").read()
lines = md.split("\n")
assert lines[0].startswith("# ")
h1 = lines[0][2:].strip()
body_md = "\n".join(lines[1:]).strip()

# official websites and where to buy, written from the radar's own data (MTG, 12 Dec 2026: "include and link the official websites ...
# make it easy to go to the buy page"), so the report and the dashboard always show the same links
D = json.load(open(os.path.join(HERE, "..", "data.json"), encoding="utf-8"))
EE, IB = "[EasyEquities](https://www.easyequities.co.za/)", "[Interactive Brokers](https://www.interactivebrokers.com/)"
def where(x):
    if x["g"] == "jse":
        return "EasyEquities (ZAR) or any JSE broker"
    if re.search(r"Hong Kong|TSX Venture|Tokyo|London", x["x"]):
        return IB
    return EE + " (USD account) or " + IB
GN = {k: v["n"] for k, v in D["groups"].items()}
# cheapest share first, in US dollars at the 11 Dec 2026 rates; CNTN stays first in its group (MTG, 17 Dec 2026: "from the cheapest ... to the
# most expensive one"; the tables in report.md are kept in the same order)
FXR = {"USD": 1, "HKD": 7.83, "JPY": 161.4, "CAD": 1.44, "ZAR": 17.63, "GBP": 1 / 1.29}
cheap = lambda x: (0 if x.get("feature") else 1, x["px"] / (x.get("unit") or 1) / FXR[x["cur"]])
# since 20 Dec 2026 every table runs strongest to riskiest by the Radar score (MTG: "sort all the stocks in descending order from the best
# stocks/companies with great potential ... to the most risky ones at the bottom"); the score comes from rank.py
cheap = lambda x: (x["sc"]["n"] if x.get("sc") else 999,)
# shares outstanding for every company on the radar, from data.json (MTG, 17 Dec 2026: "Include shares outstanding on all the radar
# stocks"), cheapest first like every other list; the change is about a year, so heavy dilution stands out
def cnt(n):
    return f"{n/1e9:.2f}bn" if n >= 1e9 else f"{n/1e6:.1f}m"
MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
def dl(d):
    y, m, dd = d.split("-"); return f"{int(dd)} {MON[int(m)-1]} {y}"
def chg(g):
    if g is None: return "n/a"
    s = ("+" if g > 0 else "minus " if g < 0 else "") + (f"{abs(g):.0f}" if abs(g) >= 10 else f"{abs(g):.1f}") + "%"
    return f"**{s}**" if g >= 20 else s
SH = ["", "## Shares outstanding, and how fast each company adds new shares", "",
      "Shares outstanding is how many shares of a company exist. When a company sells new shares to raise money (dilution), "
      "each existing share owns a smaller slice of the business, so the share price can fall even when the business grows. "
      "The number to watch is how fast the count rises: 20% or more in a year is shown in bold. A falling count means the company "
      "bought shares back. Counts come from each company's latest filing on the date shown; Class A and Class B shares are added together, "
      "warrants, options and preference shares are not. \"Average\" means the filing gave only the average for the quarter.", ""]
for g in GN:
    xs = sorted((x for x in D["stocks"] if x["g"] == g), key=cheap)
    if not xs: continue
    SH += ["### " + GN[g], "", "| Company | Shares outstanding | About a year earlier | Change |", "|---|---|---|---|"]
    for x in xs:
        so = x.get("so") or {}
        if not so.get("n"):
            SH.append(f"| {x['n']} ({x['t']}) | n/a | n/a | n/a |"); continue
        now = f"{cnt(so['n'])}{' (average)' if so.get('avg') else ''}, {dl(so['d'])} ([{so['src']}]({so['u']}))"
        prev = f"{cnt(so['p'])}, {dl(so['pd'])}" if so.get("p") else "n/a"
        note = "".join(f" {so[k]}." for k in ("note", "gNote") if so.get(k))
        SH.append(f"| {x['n']} ({x['t']}) | {now}{note} | {prev} | {chg(so.get('g'))} |")
    SH.append("")
SH += ["### ETFs", "", "For a fund, the share count rises and falls as money comes in and goes out. That is not dilution.", "",
       "| Fund | Fund shares outstanding |", "|---|---|"]
for e in D["etfs"]:
    so = e.get("so") or {}
    SH.append(f"| {e['n']} ({e['t']}) | " + (f"{cnt(so['n'])}, {dl(so['d'])} ([{so['src']}]({so['u']}))" if so.get("n") else "n/a (" + so.get("na", "not found").lower() + ")") + " |")
SH.append("")
# the ranking with ATH and ATL (rank.py, 20 Dec 2026)
def pr(x, v):
    c = x["cur"]
    if c == "GBP": return f"{v:,.2f}p"
    if c == "ZAR": return f"R{v/100:,.2f}"
    if c == "JPY": return f"¥{v:,.0f}"
    sym = {"USD": "$", "HKD": "HK$", "CAD": "C$"}[c]
    return sym + (f"{v:,.0f}" if v >= 10000 else f"{v:,.2f}" if v >= 1 else re.sub(r"(\.\d\d\d*?)0+$", r"\1", f"{v:.4f}"))
def dd(d):
    if not d: return "date not confirmed"
    if len(d) == 7: return MON[int(d[5:])-1] + " " + d[:4]
    return dl(d)
def ext(x, k):
    r = x.get(k)
    if not r: return "none yet, due to list " + dd(x["lists"]) if x.get("lists") else "not confirmed"
    b = {"i": ", intraday", "m": ", monthly close", "x": ", approximate"}.get(r.get("b"), "")
    return f"{pr(x, r['p'])} ({dd(r.get('d'))}{b})"
def usd(v):
    if v is None: return "n/a"
    a = abs(v); s = "minus " if v < 0 else ""
    return s + (f"${a/1e9:.2f}bn" if a >= 1e9 else f"${a/1e6:.1f}m" if a >= 1e6 else f"${a:,.0f}")
EMO = {"Strongest": "🟢", "Solid": "🟢", "Mixed": "🟡", "Risky": "🟠", "Highest risk": "🔴"}
RK = ["", "## Every stock ranked, with its ATH and ATL", "",
      "Every stock on the radar, from the strongest finances and potential at the top to the riskiest at the bottom. The Radar score "
      "gives up to 20 points each for money and debt, business results, size, new shares and catalysts, minus warning points (going concern "
      "warning, governance trouble, a share under $1, a recent reverse split, mining costs above the bitcoin price, costly preferred dividends, "
      "trading near its ATL). X's to ATH is the ATH divided by the research price: how many times the price would have to grow to reach its old high again. "
      "It is arithmetic, not a forecast, and the dashboard shows it on the live price. ATH and ATL are all-time high and low share prices, adjusted for splits, mostly daily closes; for a company that "
      "changed business they count from the change. Research of 18 to 20 December 2026 (stocks added later carry their own dates), with every source on the dashboard. "
      "Research, not financial advice: a high score means stronger finances today, not that the price will rise.", "",
      "| # | Company | Score | X's to ATH | Price used | ATH | ATL | Cash minus debt | Profit or loss, 12 months |", "|---|---|---|---|---|---|---|---|---|"]
def xs(x):
    if x.get("lists") and not x.get("ath"): return "n/a, not trading yet"
    if not x.get("ath"): return "n/a, ATH not confirmed"
    v = max(1, x["ath"]["p"] / x["px"])
    return (f"{v:,.0f}" if v >= 100 else f"{v:.1f}" if v >= 1.1 else f"{v:.2f}") + "x"
for x in sorted(D["stocks"], key=cheap):
    f = x.get("fin") or {}
    net = f["cash"] - f["debt"] if f.get("cash") is not None and f.get("debt") is not None else None
    era = f" Counted from {dd(x['era']['d'])}." if x.get("era") else ""
    if x.get("rs"): era += f" Prices are from before its 1 for {x['rs']['r']} reverse split of {dd(x['rs']['d'])}."
    RK.append(f"| {x['sc']['n']} | {x['n']} ({x['t']}){era} | {EMO[x['sc']['l']]} {x['sc']['s']}, {x['sc']['l']} | {xs(x)} | {pr(x, x['px'])} ({'offer price' if x.get('lists') else x.get('pxd') or '11 Dec'}) | {ext(x, 'ath')} | {ext(x, 'atl')} | {usd(net)} | {usd(f.get('ni'))} |")
RK.append("")
W = ["", "## Official websites, and where to buy each one", "",
     "Every company's own website, its investor relations page where it has one, and the simplest route from South Africa. "
     "Check the ticker and exchange on the company's own site before you buy.", ""]
for g in GN:
    xs = sorted((x for x in D["stocks"] if x["g"] == g and not x.get("added")), key=cheap)   # names added after the research (17 Dec) live on the dashboard
    if not xs or g == "tokenized":   # the report is the 11 Dec research set; the tokenized stocks (added 16 Dec) live on the dashboard
        continue
    W += ["### " + GN[g], "", "| Company | Ticker and exchange | Official website | Where to buy from South Africa |", "|---|---|---|---|"]
    for x in xs:
        dom = re.sub(r"^https?://(www\.)?", "", x.get("web") or "").split("/")[0]
        web = f"[{dom}]({x['web']})" if x.get("web") else "Not confirmed"
        if x.get("ir"):
            web += f" · [investors]({x['ir']})"
        guide = "".join(f" · [{n}]({'https://mtgtribe.com' + u if u.startswith('/') else u})" for n, u in x.get("guide", []))
        W.append(f"| {x['n']} | {x['t']} · {x['x']} | {web} | {where(x)}{guide} |")
    W.append("")
# the real share on platforms whose own page shows that company, checked 20 Dec 2026 (MTG: "include the buy button or buttons for where
# real stocks can be purchased, besides on Binance"); the same "real" field draws the dashboard's buttons (see platforms.py)
RPN = {"ee": "EasyEquities", "etoro": "eToro", "xtb": "XTB"}
W += ["### Buy the real share: platforms checked " + dd(D["realChecked"]), "",
      "Each company's real share (not a token or CFD) on the platforms whose own page lists it, checked on " + dd(D["realChecked"]) + " (Agility Robotics, WeRide, AEVEX, Hesai, Geek+ and Kraken Robotics on 23 Dec 2026; New Era and Youibot Robotics on 27 Dec 2026). "
      "EasyEquities has no public page per share, so it is named only where its own posts name the share. These are third-party "
      "platforms: availability depends on your country, and this is not financial advice.", "",
      "| # | Company | Ticker and exchange | Buy the real share on |", "|---|---|---|---|"]
for x in sorted(D["stocks"], key=lambda x: x["sc"]["n"] if x.get("sc") else 999):
    r = " · ".join(f"[{RPN[k]}{' (' + rest[0] + ')' if rest else ''}]({u})" for k, u, *rest in x.get("real", []))
    W.append(f"| {x['sc']['n'] if x.get('sc') else ''} | {x['n']} | {x['t']} · {x['x']} | {r or 'None we checked yet (see the dashboard profile for other routes)'} |")
W.append("")
W += ["### The coins", "", "| Coin | Where to buy |", "|---|---|"]
for c in sorted(D["coins"], key=lambda c: c["k"] != "CC"):
    if c.get("buy"):
        W.append(f"| {c['n']} ({c['k']}) | " + " · ".join(f"[{n}]({'https://mtgtribe.com' + u if u.startswith('/') else u})" for n, u, *_ in c["buy"]) + " |")
W += ["", "VALR and Binance links are MTG's invite links."]
cut = body_md.index("\n## Conclusion")
body_md = body_md[:cut] + "\n".join(RK + SH + W) + "\n" + body_md[cut:]

# the summary and the note on figures come before the first ## heading
first = body_md.index("\n## ")
intro_md, rest_md = body_md[:first].strip(), body_md[first:].strip()

conv = lambda s: markdown.markdown(s, extensions=["tables"])
intro_html, rest_html = conv(intro_md), conv(rest_md)

# short labels for the section links, in report order
NAV = ["Market", "History", "Miners", "Exchanges", "Treasury firms", "JSE", "ETFs", "How to buy", "Ranking", "Shares", "Websites", "Conclusion"]
IDS = ["market", "history", "miners", "exchanges", "treasury", "jse", "etfs", "buy", "ranking", "shares", "websites", "conclusion"]
h2s = re.findall(r"<h2>(.*?)</h2>", rest_html)
assert len(h2s) == len(IDS), h2s
for i, t in zip(IDS, h2s):
    rest_html = rest_html.replace(f"<h2>{t}</h2>", f'</section><section class="sec" id="{i}"><h2>{t}</h2>', 1)
rest_html = rest_html.replace("</section>", "", 1) + "</section>"

# links open outside; tables get a scroll wrapper, wide ones stack on phones
rest_html = rest_html.replace('<a href="http', '<a rel="noopener" href="http')
intro_html = intro_html.replace('<a href="http', '<a rel="noopener" href="http')
rest_html = re.sub(r'<a rel="noopener" href="(https://(?:www\.valr\.com/invite|accounts\.binance\.com/register)[^"]*)"', r'<a rel="sponsored noopener" href="\1"', rest_html)
def wrap(m):
    t = m.group(0)
    cols = t.split("</thead>")[0].count("<th")
    cls = ' class="stack"' if cols >= 4 else ""
    return f'<div class="tw"><table{cls}>' + t[len("<table>"):] + "</div>"
rest_html = re.sub(r"<table>.*?</table>", wrap, rest_html, flags=re.S)

# the IPO chart: price now versus issue price
IPO = [("Circle", "CRCL", "$31", "$44.08", 42), ("Figure", "FIGR", "$25", "$25.51", 2),
       ("Bullish", "BLSH", "$37", "$21.15", -43), ("eToro", "ETOR", "$52", "$17.73", -66),
       ("HashKey", "3887 HK", "HK$6.68", "HK$1.255", -81), ("BitGo", "BTGO", "$18", "$3.17", -82),
       ("Gemini", "GEMI", "$28", "$1.24", -96)]
LO, HI = 100, 50
z = LO / (LO + HI) * 100
rows = []
for n, tk, ipo, now, v in IPO:
    w = abs(v) / (LO + HI) * 100
    left = z if v >= 0 else z - w
    cls = "up" if v >= 0 else "dn"
    sign = "+" if v > 0 else ("minus " if v < 0 else "")
    rows.append(f'<li><div class="lab"><b>{n}</b> <span>{tk} · {ipo} to {now}</span></div>'
                f'<div class="trk"><div class="in" style="--z:{z:.2f}%"><i class="{cls}" style="left:{left:.2f}%;width:{max(w,0.8):.2f}%"></i>'
                f'<em class="{cls}" style="{"left:calc(" + format(left + w, ".2f") + "% + 6px)" if v >= 0 else "right:calc(" + format(100 - left, ".2f") + "% + 6px)"}">{v:+d}%</em></div></div></li>')
ipo_chart = "\n".join(rows)

# the contracts chart for the miners section
CON = [("WhiteFiber", "WYFI", 385, 865, None), ("Digi Power X", "DGXX", 196, 402, 1070),
       ("HIVE Digital", "HIVE", 343, 575, None), ("Bitdeer", "BTDR", 820, 2900, None)]
MX = 2900
def money(m):
    return f"${m/1000:.2f}bn".replace(".00bn", "bn") if m >= 1000 else f"${m}m"
crow = []
for n, tk, mv, c, c2 in CON:
    ext = (f'<i class="ext" style="width:{c2/MX*100:.2f}%"></i>' if c2 else "")
    clab = money(c) + (f" (up to {money(c2)} if phase 2 starts)" if c2 else "")
    crow.append(f'<li><div class="lab"><b>{n}</b> <span>{tk}</span></div>'
                f'<div class="pair"><div class="bar"><i class="mv" style="width:{mv/MX*100:.2f}%"></i></div><small>Market value {money(mv)}</small>'
                f'<div class="bar">{ext}<i class="ct" style="width:{c/MX*100:.2f}%"></i></div><small>Signed contracts {clab}</small></div></li>')
con_chart = ('<figure class="chart con"><figcaption><b>Signed AI contracts versus market value</b>'
             '<span>Market value on 11 Dec 2026 (grey) and the value of signed, named-tenant AI contracts (gold). Contract value is income spread over up to ten years, not profit, and Bitdeer also owes about $2.08 billion.</span></figcaption>'
             f'<ul>{"".join(crow)}</ul></figure>')
# place it right after the first paragraph of the miners section
rest_html = re.sub(r'(<section class="sec" id="miners"><h2>.*?</h2>\s*<p>.*?</p>)', lambda m: m.group(1) + con_chart, rest_html, count=1, flags=re.S)
assert "chart con" in rest_html

LD = json.dumps({"@context": "https://schema.org", "@type": "Article", "@id": URL + "#article", "headline": h1, "description": DESC,
    "url": URL, "mainEntityOfPage": URL, "image": OG.split("?")[0], "inLanguage": "en-ZA", "datePublished": "2026-12-12T00:00:00+02:00",
    "dateModified": "2026-12-12T00:00:00+02:00", "author": {"@type": "Person", "name": "MTG", "url": "https://mtgtribe.com/"},
    "publisher": {"@type": "Organization", "name": "MTG TRIBE", "url": "https://mtgtribe.com/", "logo": {"@type": "ImageObject", "url": "https://mtgtribe.com/assets/icon-512.png"}},
    "isPartOf": {"@type": "WebPage", "@id": "https://mtgtribe.com/cryptostocks/#webpage", "name": "Crypto Stocks Radar", "url": "https://mtgtribe.com/cryptostocks/"}},
    ensure_ascii=False, separators=(",", ":"))
nav = "".join(f'<a href="#{i}">{t}</a>' for i, t in zip(IDS, NAV))

html = f"""<!DOCTYPE html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Small Cap Crypto Stocks 2026: The Full Research | Crypto Stocks Radar | MTG TRIBE</title>
<meta name="description" content="{DESC}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<meta name="author" content="MTG">
<link rel="canonical" href="{URL}">
<meta name="theme-color" content="#050403">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="article"><meta property="og:site_name" content="MTG TRIBE">
<meta property="og:title" content="Small crypto stocks 2026: the full research">
<meta property="og:description" content="About 40 small crypto stocks checked one by one: what they do, what could lift them, what could sink them, and how to buy from South Africa.">
<meta property="og:url" content="{URL}"><meta property="og:locale" content="en_ZA">
<meta property="og:image" content="{OG}"><meta property="og:image:secure_url" content="{OG}">
<meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Small crypto stocks 2026, the full research by MTG">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{OG}">
<meta name="twitter:image:alt" content="Small crypto stocks 2026, the full research by MTG">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png?v=2">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=2">
<script>if(location.protocol==='http:'&&location.hostname==='mtgtribe.com')location.replace('https:'+location.href.slice(5));</script>
<script type="application/ld+json">{LD}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:dark;--bg:#050403;--bg2:#0d0a07;--panel:#15110c;--ink:#fbf8f2;--body:#ddd5c8;--muted:#a89e8c;--gold:#f2ad3c;--hi:#ffd98e;--champ:#f7e6bf;--line:rgba(255,255,255,.1);--lg:rgba(242,173,60,.34);--up:#46e08f;--dn:#ff7a6b;--d:'Anton',Impact,'Arial Narrow Bold',sans-serif;--b:'Manrope',system-ui,-apple-system,'Segoe UI',sans-serif}}
*{{box-sizing:border-box;min-width:0}}
html{{scroll-padding-top:72px;scroll-behavior:smooth}}
body{{margin:0;background:var(--bg);color:var(--body);font:16.5px/1.62 var(--b);overflow-x:clip}}
a{{color:var(--champ);text-decoration-color:var(--lg);text-underline-offset:3px}}
a:hover{{color:var(--hi);text-decoration-color:var(--hi)}}
a:focus-visible{{outline:2px solid var(--gold);outline-offset:3px;border-radius:4px}}
b,strong{{color:var(--ink)}}
.band{{padding-block:clamp(28px,4vw,64px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}}
.wrap{{max-width:1240px;margin-inline:auto}}
.top{{display:flex;flex-wrap:wrap;gap:6px 18px;justify-content:space-between;align-items:center;padding-block:14px;border-bottom:1px solid var(--line);font-size:14px;color:var(--muted)}}
.top .brand{{color:var(--ink);font-weight:800;font-size:15px}}
.cta{{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:999px;background:linear-gradient(180deg,var(--hi),var(--gold));color:#140c02;font-weight:800;text-decoration:none}}
.cta:hover{{color:#140c02;filter:brightness(1.06)}}
.endcta{{margin:26px 0 0;padding:22px;border:1px solid var(--lg);border-radius:18px;background:radial-gradient(120% 120% at 100% 0%,rgba(242,173,60,.16),transparent 60%),var(--panel)}}
.endcta p{{color:var(--ink);font-size:17px}}
.hero{{background:radial-gradient(120% 90% at 85% 0%,rgba(242,173,60,.20),transparent 55%),linear-gradient(180deg,#0f0b07,var(--bg));border-bottom:1px solid var(--lg)}}
.hero .wrap{{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:center}}
h1{{font:400 clamp(36px,5.4vw,58px)/1.04 var(--d);color:var(--ink);margin:0 0 18px;letter-spacing:.2px}}
.deck{{font-size:clamp(17px,1.6vw,19px);color:var(--body);margin:0 0 18px;max-width:34em}}
.note{{display:inline-block;font-size:14px;color:var(--champ);border:1px solid var(--lg);background:rgba(242,173,60,.08);padding:8px 12px;border-radius:10px}}
.chart{{margin:0;background:linear-gradient(160deg,#1a140d,#0c0906);border:1px solid var(--lg);border-radius:18px;padding:clamp(16px,2.4vw,26px);box-shadow:0 30px 60px -30px rgba(0,0,0,.8),inset 0 1px 0 rgba(255,217,142,.12)}}
figcaption b{{display:block;font:400 clamp(21px,2.2vw,26px)/1.1 var(--d);color:var(--ink);margin-bottom:6px}}
figcaption span{{display:block;font-size:14px;color:var(--muted);margin-bottom:14px}}
.chart ul{{list-style:none;margin:0;padding:0;display:grid;gap:12px}}
.lab{{font-size:14px;color:var(--muted);margin-bottom:4px}}
.lab b{{font-size:15px}}
.trk{{position:relative;height:26px;border-radius:6px;background:rgba(255,255,255,.04)}}
.trk .in{{position:absolute;top:0;bottom:0;left:48px;right:48px}}
.trk .in::before{{content:"";position:absolute;left:var(--z);top:-4px;bottom:-4px;width:2px;background:var(--champ);opacity:.7}}
.trk i{{position:absolute;top:3px;bottom:3px;border-radius:4px;animation:grow .9s cubic-bezier(.16,1,.3,1) both}}
.trk i.up{{background:linear-gradient(90deg,#2aa864,var(--up));transform-origin:left}}
.trk i.dn{{background:linear-gradient(270deg,#c2483b,var(--dn));transform-origin:right}}
.trk em{{position:absolute;top:50%;transform:translateY(-50%);font-style:normal;font-weight:800;font-size:14px}}
em.up{{color:var(--up)}}em.dn{{color:var(--dn)}}
.src{{font-size:13px;color:var(--muted);margin:14px 0 0}}
@keyframes grow{{from{{transform:scaleX(0)}}}}
.navw{{position:relative;background:rgba(5,4,3,.92);border-bottom:1px solid var(--line);z-index:5}}
.scroll{{display:flex;gap:6px;overflow-x:auto;padding-block:10px;scrollbar-width:thin}}
.scroll a{{flex:none;text-decoration:none;color:var(--champ);font-weight:700;font-size:14.5px;padding:10px 14px;min-height:44px;display:flex;align-items:center;border-radius:999px;border:1px solid var(--line);background:rgba(255,255,255,.03)}}
.scroll a:hover{{border-color:var(--lg);color:var(--hi)}}
@media(min-width:900px){{.navw{{position:sticky;top:0;backdrop-filter:blur(8px)}}}}
main .wrap{{max-width:980px}}
.sec{{padding-block:clamp(30px,4vw,56px);border-bottom:1px solid var(--line)}}
.sec:last-child{{border-bottom:0}}
h2{{font:400 clamp(28px,3.6vw,40px)/1.08 var(--d);color:var(--ink);margin:0 0 18px}}
h3{{font-size:clamp(19px,2vw,22px);line-height:1.25;color:var(--hi);margin:32px 0 12px}}
p{{margin:0 0 16px}}
.short{{font-size:17px}}
.short p:first-child{{font-size:clamp(17px,1.7vw,19px);color:var(--ink);line-height:1.6}}
.short p:last-child{{color:var(--muted);font-size:15px}}
.tw{{overflow-x:auto;margin:18px 0 22px;border:1px solid var(--line);border-radius:14px;background:var(--panel)}}
table{{border-collapse:collapse;width:100%;font-size:14.5px;line-height:1.45}}
th{{text-align:left;color:var(--gold);font-weight:800;font-size:13.5px;padding:12px 12px;border-bottom:1px solid var(--lg);background:rgba(242,173,60,.06);vertical-align:bottom}}
td{{padding:11px 12px;border-bottom:1px solid var(--line);vertical-align:top}}
tr:last-child td{{border-bottom:0}}
td:first-child{{color:var(--ink);font-weight:600}}
.con{{margin:22px 0 26px}}
.pair{{display:grid;gap:3px}}
.bar{{position:relative;height:14px;border-radius:4px;background:rgba(255,255,255,.04)}}
.bar i{{position:absolute;left:0;top:0;bottom:0;border-radius:4px;transform-origin:left;animation:grow .9s cubic-bezier(.16,1,.3,1) both}}
.bar .mv{{background:#7d7466}}
.bar .ct{{background:linear-gradient(90deg,var(--gold),var(--hi))}}
.bar .ext{{background:repeating-linear-gradient(135deg,rgba(242,173,60,.45) 0 5px,rgba(242,173,60,.15) 5px 10px)}}
.pair small{{font-size:13px;color:var(--muted);margin-bottom:4px}}
footer{{background:linear-gradient(180deg,var(--bg),#0f0b07);border-top:1px solid var(--lg)}}
footer .wrap{{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:28px;align-items:start}}
.disc{{font-size:14.5px;color:var(--muted)}}
.disc b{{color:var(--champ)}}
.sig{{font-size:16px;line-height:1.7;color:var(--ink)}}
.sig .sl{{font-weight:800;color:var(--hi)}}
@media(max-width:820px){{.hero .wrap,footer .wrap{{grid-template-columns:minmax(0,1fr)}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important;scroll-behavior:auto!important}}}}
@media(max-width:600px){{table{{font-size:13.5px}}.stack thead{{display:none}}.stack tr{{display:grid;padding:10px 12px;border-bottom:1px solid var(--line)}}.stack tr:last-child{{border-bottom:0}}.stack td{{display:flow-root;border:0;padding:3px 0;padding-inline-start:8em;text-align:start}}.stack td::before{{content:attr(data-l);float:inline-start;width:7.5em;margin-inline-start:-8em;white-space:normal;color:var(--gold);font-weight:700;font-size:12.5px;padding-top:1px}}.stack td:empty{{display:none}}}}
</style>
<script>new MutationObserver(()=>{{for(const c of document.querySelectorAll('.stack td:not([data-l])')){{let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}}}).observe(document,{{childList:true,subtree:true}})</script>
</head>
<body>
<header class="band hero">
<div class="wrap top" style="margin-bottom:clamp(22px,3.5vw,44px)"><a class="brand" href="/" style="text-decoration:none">MTG 👑 | Your Digital Architect</a><a class="cta" href="/cryptostocks/">Open the live dashboard</a></div>
<div class="wrap">
<div>
<h1>{h1}</h1>
<p class="deck">About 40 small listed crypto companies, checked one by one: what each does, its market value, what could lift it, what could sink it, and how to buy from South Africa.</p>
<p class="note">Prices on this page are the closes of 11 December 2026. Live prices are on the <a href="/cryptostocks/">Crypto Stocks Radar</a>. General information, not a recommendation to buy any company.</p>
</div>
<figure class="chart">
<figcaption><b>Crypto IPOs of 2025 and 2026: price now versus issue price</b><span>Closing prices on 11 December 2026. Only two of seven trade above the price they listed at.</span></figcaption>
<ul>
{ipo_chart}
</ul>
<p class="src">Sources: StockAnalysis quote pages, IPO pricing releases. 3887 HK is listed in Hong Kong.</p>
</figure>
</div>
</header>
<nav class="navw" aria-label="Sections"><div class="wrap scroll band" style="padding-block:10px">{nav}</div></nav>
<main class="band" style="padding-block:0">
<div class="wrap">
<section class="sec short" id="short"><h2>The short version</h2>
{intro_html}
</section>
{rest_html}
<div class="endcta"><p>Follow these companies with live prices, market values, mNAV and warning signs, updated every 60 seconds.</p><a class="cta" href="/cryptostocks/">Open the Crypto Stocks Radar</a></div>
</div>
</main>
<footer class="band">
<div class="wrap">
<div class="disc">
<p><b>Please read.</b> This page is general information for education, not financial advice and not a recommendation to buy or sell any share. Prices and market values are closing prices of 11 December 2026 unless another date is shown, and they change every trading day. Small crypto shares can lose most or all of their value. Check every figure at its source, and speak to a registered financial adviser or tax practitioner about your own situation.</p>
</div>
<div class="sig">
<div class="sl">Let's Get This Crypto! 💪</div>
<div style="margin-top:10px">Crypto-Regards,</div>
<div>MTG 👑 | Your Digital Architect</div>
<div>ℹ️ <a rel="noopener" href="https://mtgtribe.com">mtgtribe.com</a></div>
</div>
</div>
</footer>
<script src="/assets/tribe/bottom-nav.js?v=1" defer></script>
</body>
</html>
"""

for ch in "\u2013\u2014":
    assert ch not in html, "dash found"
open(OUT, "w", encoding="utf-8").write(html)
print(OUT, len(html))
