"""Simple MTG TRIBE pages built on the master design of cntn/index.html (head, icons, header, footer).

    python3 tools/pages/build_simple.py      (run from the repo root)

Writes:
    disclaimer/index.html     the site-wide disclaimer (MTG, 10 Dec 2026: ALTRUVA is off every menu, so the footer
                              Disclaimer link no longer opens the ALTRUVA guide's disclaimer)
    usdt-to-rand/index.html   the USDT to Rand Converter as a standalone MTG TRIBE tool (moved out of the ALTRUVA guide)

Social previews: tools/og/make_og.py (slugs tribe-disclaimer, tribe-usdt-to-rand). No em or en dashes anywhere.
"""
import html, json, os, re

ROOT = os.getcwd()
SITE = "https://mtgtribe.com"
MASTER = os.path.join(ROOT, "cntn", "index.html")
TODAY = "2026-12-10"
MTG = {"@id": SITE + "/altruva/#mtg"}   # MTG's Person entity, shared by every page on the site
ARROW = '<svg class="ic" aria-hidden="true" focusable="false"><use href="#i-arrow-right"/></svg>'

def esc(s):
    return html.escape(str(s), quote=True)

def master_parts():
    src = open(MASTER, encoding="utf-8").read()
    head = src[: src.index("<body")]
    body = src[src.index("<body"):]
    sprite = re.search(r'<svg width="0".*?</svg>', body, re.S).group(0)
    header = re.search(r'<a class="skip".*?</header>', body, re.S).group(0)
    header = header.replace('<a class="mn-btn mn-dash" href="/canton-weekly/">', '<a class="mn-btn mn-dash" href="/dashboard/">')
    footer = body[body.index('<footer class="foot">'):]
    footer = footer.replace('href="/altruva/dashboard/disclaimer/"', 'href="/disclaimer/"')
    # The Canton live price script is not needed here (canton-nav.css stays: it also fits the header at large text).
    head = re.sub(r'<script src="/assets/tribe/cntn-live\.js[^"]*" defer></script>\n?', "", head)
    return head, sprite, header, footer

def set_head(head, url, title, desc, keywords, og_title, og_desc, og_img, og_alt, ld, extra_css):
    h = re.sub(r"<title>.*?</title>", f"<title>{esc(title)}</title>", head, count=1)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(desc)}">', h, count=1)
    h = re.sub(r'<meta name="keywords" content="[^"]*">', f'<meta name="keywords" content="{esc(keywords)}">', h, count=1)
    h = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', h, count=1)
    h = h.replace('<meta property="og:type" content="article">', '<meta property="og:type" content="website">')
    h = re.sub(r'<meta property="article:published_time"[^>]*><meta property="article:modified_time"[^>]*>\n?', "", h)
    for prop, val in (("og:title", og_title), ("og:description", og_desc), ("og:url", url), ("og:image", og_img), ("og:image:secure_url", og_img), ("og:image:alt", og_alt)):
        h = re.sub(rf'(<meta property="{re.escape(prop)}" content=")[^"]*', lambda m: m.group(1) + esc(val), h, count=1)
    for name, val in (("twitter:title", og_title), ("twitter:description", og_desc), ("twitter:image", og_img)):
        h = re.sub(rf'(<meta name="{re.escape(name)}" content=")[^"]*', lambda m: m.group(1) + esc(val), h, count=1)
    h = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>", h, count=1, flags=re.S)
    return h.replace("</style>", extra_css + "</style>", 1)

def crumbs_ld(url, items):
    return {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}

def webpage_ld(url, name, desc, img):
    return {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": name, "description": desc, "inLanguage": "en-ZA",
            "isPartOf": {"@id": SITE + "/#website"}, "breadcrumb": {"@id": url + "#breadcrumb"},
            "primaryImageOfPage": {"@type": "ImageObject", "url": img, "width": 1200, "height": 630},
            "datePublished": TODAY, "dateModified": TODAY, "author": MTG, "publisher": {"@id": SITE + "/#tribe"}}

def page(head, sprite, header, main, footer):
    out = head + "<body>\n" + sprite + "\n" + header + "\n" + main + "\n" + footer
    assert "\u2014" not in out and "\u2013" not in out, "dash found"
    assert "/altruva/" not in re.sub(r'"@id": "https://mtgtribe\.com/altruva/#mtg"', "", out), "a link into /altruva/ is left"
    return out

def write(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(text)
    print("built", rel)

SIMPLE_CSS = """
.prose .sec{margin:0 0 44px}
.prose .sec>h2{font-size:clamp(1.4rem,3vw,1.9rem)}
.ask{display:flex;flex-wrap:wrap;gap:12px;margin:8px 0 0}
.ghost{display:inline-flex;align-items:center;gap:10px;min-height:52px;padding:12px 18px;border:1px solid rgba(242,173,60,.35);border-radius:14px;color:var(--gold-t);font:700 15px/1.2 var(--f-b);background:rgba(242,173,60,.05)}
.ghost:hover{background:rgba(242,173,60,.12)}
"""

# ---------------------------------------------------------------- the disclaimer

def disclaimer(head, sprite, header, footer):
    url = SITE + "/disclaimer/"
    title = "Disclaimer | MTG TRIBE by MTG"
    desc = "Plain words about mtgtribe.com: independent guides by MTG, education and not financial advice, referral links, risk, facts that can change, and your privacy."
    img = SITE + "/assets/og/tribe-disclaimer.jpg"
    ld = {"@context": "https://schema.org", "@graph": [webpage_ld(url, "Disclaimer", desc, img),
          crumbs_ld(url, [("MTG TRIBE", SITE + "/"), ("Disclaimer", url)])]}
    h = set_head(head, url, title, desc, "MTG TRIBE disclaimer, mtgtribe.com disclaimer, not financial advice, referral links, MTG Your Digital Architect",
                 "Disclaimer: plain words about mtgtribe.com", "Independent guides by MTG. Education, not financial advice. Referral links, risk and privacy in plain words.",
                 img, "MTG TRIBE disclaimer: independent guides, education only, referral links explained", ld, SIMPLE_CSS)
    secs = [
        ("Independent guides", "Every guide on mtgtribe.com is written by MTG, Your Digital Architect, to help you understand an opportunity before you decide anything. These are not official websites or official material of any company, platform or exchange named here."),
        ("Education, not advice", "Everything here is for learning. Nothing on this site is financial, legal or tax advice, and nothing is a recommendation to buy, sell or join anything. Look at the facts, ask your questions, and make your own decision. If you are unsure, speak to a registered financial or tax adviser."),
        ("Referral links", "Some buttons and links are MTG's own referral links. If you join or buy through one, MTG may earn a commission or a bonus from that company. It never changes your price. Invited by someone else? Use their link: that is only fair."),
        ("Risk, in plain words", "Crypto, shares and online programs can go down as well as up, and nothing here is guaranteed: not prices, not earnings, not returns. Start small, learn as you go, and only use money you can afford to put at risk. MTG shows what he does with his own money; your results will be your own."),
        ("Facts and figures", "Prices, fees, rules and screens were checked when each page was written. Companies and apps change things, so the app or website on your screen is always the final word. Examples and calculators are illustrations to help you understand, not forecasts."),
        ("Your privacy", "This site has no sign-up and no advertising trackers, and it sets no cookies of its own. Some pages remember small things on your own device only, such as your Tribe Path progress, which videos you have watched and whether you closed the menu. Fonts load from Google Fonts, live prices and charts load from CoinGecko and TradingView, and some videos play from YouTube: those services see your visit the way any website does."),
        ("Names and logos", "Company names, coin names and logos belong to their owners and are used here only to show what a guide is about. The guides, videos and pictures are MTG's own work unless a page says otherwise."),
    ]
    body = "".join(f'<section class="sec" aria-labelledby="d{i}"><h2 id="d{i}">{esc(t)}</h2><p>{esc(p)}</p></section>' for i, (t, p) in enumerate(secs))
    main = f'''<main id="main">
<section class="hero" aria-labelledby="h1"><div class="grid" aria-hidden="true"></div><div class="hero-in wrap">
  <ol class="crumbs" aria-label="Breadcrumb"><li><a href="/">MTG TRIBE</a></li><li aria-current="page">Disclaimer</li></ol>
  <p class="kicker"><i class="dot" aria-hidden="true"></i>Plain words</p>
  <h1 id="h1"><span class="w">MTG TRIBE</span>Disclaimer</h1>
  <p class="lede">What mtgtribe.com is, and what it isn't. Short and clear, so you can learn with confidence.</p>
  <ul class="meta"><li><svg class="ic" aria-hidden="true"><use href="#i-calendar"/></svg><time datetime="{TODAY}">Updated 10 Dec 2026</time></li></ul>
</div></section>
<div class="content"><div class="wrap narrow prose">
 <section class="answer" aria-labelledby="qa"><h2 id="qa">In short</h2><p>These are MTG's own independent guides, made to help you learn. Education only, not financial advice. Some links are MTG's referral links, and nothing is guaranteed.</p></section>
 {body}
 <section class="sec" aria-labelledby="dq"><h2 id="dq">Questions?</h2><p>Ask in the MTG TRIBE WhatsApp group, or send MTG a WhatsApp message or a voice note.</p>
  <div class="ask"><span class="cta-w"><span class="halo" aria-hidden="true"></span><a class="cta" href="/group/"><span class="wa"><svg class="ic" aria-hidden="true" focusable="false"><use href="#i-whatsapp"/></svg></span>Join the MTG TRIBE{ARROW}</a></span>
  <a class="ghost" href="https://wa.me/27721714626?text=Hi%20MTG%2C%20I%20have%20a%20question%20about%20mtgtribe.com." target="_blank" rel="noopener"><svg class="ic" aria-hidden="true" focusable="false"><use href="#i-message-circle"/></svg>WhatsApp MTG</a></div></section>
</div></div>
</main>'''
    return page(h, sprite, header, main, footer)

# ---------------------------------------------------------------- the USDT to Rand Converter

CALC_CSS = """
.calc{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:18px;align-items:start;margin:0 0 56px}
@media (max-width:760px){.calc{grid-template-columns:minmax(0,1fr)}}
.panel{border:1px solid var(--line);border-radius:22px;background:var(--panel);padding:22px}
.seg{display:flex;gap:6px;padding:5px;border:1px solid var(--line);border-radius:14px;background:#06080a;margin:0 0 18px}
.seg button{flex:1 1 0;min-width:0;min-height:46px;padding:8px 10px;border:0;border-radius:10px;background:transparent;color:var(--body);font:700 15px/1.2 var(--f-b);cursor:pointer}
.seg button[aria-pressed="true"]{background:linear-gradient(180deg,#f6bd59,#dfa02d);color:#1b1102}
.fl{margin:0 0 16px}
.fl label{display:block;margin:0 0 7px;font:700 14px/1.3 var(--f-b);color:var(--text)}
.inwrap{display:flex;align-items:center;border:1px solid rgba(255,255,255,.14);border-radius:14px;background:#06080a;overflow:hidden}
.inwrap:focus-within{border-color:var(--amber)}
.field{flex:1 1 auto;min-width:0;width:100%;min-height:52px;padding:10px 14px;border:0;background:transparent;color:#fff;font:600 18px/1.2 var(--f-m);outline:none}
.field.bad{color:var(--warn)}
.unit{flex:none;padding:0 14px;color:var(--muted);font:700 13px/1 var(--f-b);letter-spacing:.06em}
.hint{display:block;margin:7px 0 0;color:var(--muted);font-size:13.5px;line-height:1.5}
.err{display:block;color:var(--warn);font-size:13.5px}
.err:empty{display:none}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 16px}
.chips button{min-height:42px;padding:8px 14px;border:1px solid rgba(242,173,60,.3);border-radius:11px;background:rgba(242,173,60,.06);color:var(--gold-t);font:700 14px/1 var(--f-b);cursor:pointer}
.chips button:hover{background:rgba(242,173,60,.14)}
.ratebox{display:flex;gap:10px;align-items:flex-start;margin:0 0 10px;padding:12px 14px;border-radius:12px;border:1px solid var(--line);background:rgba(255,255,255,.02);color:var(--body);font-size:14px;line-height:1.5}
.ratebox.ok{border-color:rgba(61,220,132,.3);background:rgba(61,220,132,.06)}
.ratebox.bad,.ratebox.old{border-color:rgba(242,173,60,.35);background:rgba(242,173,60,.06)}
.refresh{display:inline-flex;align-items:center;gap:8px;min-height:44px;margin:0 0 18px;padding:8px 14px;border:1px solid var(--line);border-radius:11px;background:transparent;color:var(--text);font:700 14px/1 var(--f-b);cursor:pointer}
.refresh:hover{border-color:rgba(242,173,60,.4)}
.result{position:sticky;top:16px;border:1px solid rgba(242,173,60,.35);border-radius:22px;padding:24px 22px;background:radial-gradient(420px circle at 100% 0,rgba(242,173,60,.12),transparent 60%),#0c0b08}
.result small{display:block;color:var(--muted);font:700 12.5px/1.2 var(--f-b);letter-spacing:.14em;text-transform:uppercase}
.result .big{display:block;margin:8px 0 18px;font:800 clamp(2rem,8vw,2.8rem)/1.05 var(--f-d);letter-spacing:-.02em;color:var(--amber-l);overflow-wrap:anywhere}
.result .row{display:flex;justify-content:space-between;gap:12px;padding:12px 0;border-top:1px solid var(--line);color:var(--body);font-size:15px}
.result .row b{color:#fff;font-family:var(--f-m);text-align:right;overflow-wrap:anywhere}
.result .how{margin:12px 0 0;color:var(--muted);font-size:14px;line-height:1.55;overflow-wrap:anywhere}
.steps{margin:0;padding-left:1.3em;color:var(--body)}
.steps li{margin:0 0 10px}
.prose .sec{margin:0 0 48px}
"""

CALC_JS = r"""<script>
(function(){
 var F=document.querySelector('[data-calc]'),R=document.querySelector('[data-result]');if(!F||!R)return;
 function $(s,c){return (c||document).querySelector(s)}function $$(s,c){return [].slice.call((c||document).querySelectorAll(s))}
 function num(s){s=String(s==null?'':s).trim().replace(/[\s R$]/g,'').replace(/USDT|ZAR/gi,'');if(!s)return null;
  if(s.indexOf('.')>-1&&s.indexOf(',')>-1)s=s.replace(/,/g,'');
  else if(s.indexOf(',')>-1){var p=s.split(',');s=(p.length===2&&p[1].length!==3)?p[0]+'.'+p[1]:s.replace(/,/g,'')}
  if(!/^-?\d*\.?\d+$/.test(s)&&!/^-?\d+\.?$/.test(s))return NaN;return parseFloat(s)}
 function f2(n,dp){dp=dp==null?2:dp;return n.toLocaleString('en-US',{minimumFractionDigits:dp,maximumFractionDigits:dp})}
 function val(id){var el=$('[data-in="'+id+'"]',F),err=$('[data-err="'+id+'"]',F),v=num(el.value),bad=v!==null&&(isNaN(v)||v<0);
  el.classList.toggle('bad',bad);el.setAttribute('aria-invalid',bad?'true':'false');
  if(err)err.textContent=bad?'Type a number of zero or more, like '+(el.getAttribute('placeholder')||'100')+'.':'';return bad?NaN:v}
 function out(k,t){var el=$('[data-out="'+k+'"]',R);if(el)el.textContent=t}
 var u2z=true;
 function go(){
  $('[data-in="amt"]',F).nextElementSibling.textContent=u2z?'USDT':'ZAR';
  $('[data-amts]',F).hidden=!u2z;
  var amt=val('amt'),rate=val('zrate'),fee=val('fee')||0;
  if(amt===null||rate===null||isNaN(amt)||isNaN(rate)||isNaN(fee)||!rate){
   out('biglab',u2z?'Value in rand':'USDT needed');out('main',u2z?'R0.00':'$0.00 USDT');out('netlab',u2z?'After fees':'To receive');out('net','R0.00');
   out('how',rate===0?'The rate must be more than zero.':'Type an amount and a rate.');return}
  if(u2z){var g=amt*rate,n=Math.max(0,g-fee);
   out('biglab','Value in rand');out('main','R'+f2(g));out('netlab','After R'+f2(fee)+' fees');out('net','R'+f2(n));
   out('how','$'+f2(amt)+' USDT × R'+f2(rate,4)+' = R'+f2(g)+(fee?', minus R'+f2(fee)+' fees = R'+f2(n):'')+'.')}
  else{var need=(amt+fee)/rate;
   out('biglab','USDT needed');out('main','$'+f2(need)+' USDT');out('netlab','To receive R'+f2(amt)+' after fees of');out('net','R'+f2(fee));
   out('how','(R'+f2(amt)+' + R'+f2(fee)+' fees) ÷ R'+f2(rate,4)+' = $'+f2(need)+' USDT.')}
 }
 $$('[data-dir]',F).forEach(function(b){b.addEventListener('click',function(){
  $$('[data-dir]',F).forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});u2z=b.getAttribute('data-dir')==='u2z';go()})});
 $$('input',F).forEach(function(i){i.addEventListener('input',go)});
 $$('[data-amt]',F).forEach(function(b){b.addEventListener('click',function(){$('[data-in="amt"]',F).value=b.getAttribute('data-amt');go()})});
 var st=$('[data-out="status"]',F),rateIn=$('[data-in="zrate"]',F),own=false,ic='<svg class="ic" aria-hidden="true"><use href="#i-clock"/></svg> ';
 rateIn.addEventListener('input',function(){own=true});
 function load(force){
  st.innerHTML=ic+'<span>Loading the live rate…</span>';st.className='ratebox';
  var ctl=window.AbortController?new AbortController():null,tm=setTimeout(function(){ctl&&ctl.abort()},8000);
  fetch('https://api.coingecko.com/api/v3/simple/price?ids=tether&vs_currencies=zar&include_last_updated_at=true',ctl?{signal:ctl.signal}:{})
   .then(function(r){if(!r.ok)throw 0;return r.json()})
   .then(function(j){clearTimeout(tm);var r=j&&j.tether&&j.tether.zar,at=j&&j.tether&&j.tether.last_updated_at;if(!r)throw 0;
    if(!own||force){rateIn.value=r.toFixed(4);own=false}
    var when=at?new Date(at*1000):new Date(),old=at&&(Date.now()/1000-at>7200);
    st.className='ratebox ok'+(old?' old':'');
    st.innerHTML=ic+'<span>Live rate from CoinGecko: <b>R'+f2(r,4)+'</b> per USDT, updated '+when.toLocaleString([],{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'})+(old?'. It may be out of date.':'.')+'</span>';go()})
   .catch(function(){clearTimeout(tm);st.className='ratebox bad';st.innerHTML=ic+"<span>Couldn't load the live rate right now. Type the rate your exchange shows.</span>";go()})}
 $('[data-refresh]',F).addEventListener('click',function(){load(true)});
 if(!$('[data-in="amt"]',F).value)$('[data-in="amt"]',F).value='100';
 go();load(false);
})();
</script>"""

FAQ = [
    ("What is USDT?", "USDT (Tether) is a digital dollar: 1 USDT is worth about $1. Many online programs, including ClickBaitPays, pay and charge in USDT, so this converter shows what an amount means in rand."),
    ("Why does my exchange show a slightly different rate?", "The live rate here comes from CoinGecko, an average across markets. Exchanges such as VALR and Binance show their own price, and it moves all day. Type your exchange's rate into the Rate box to see its exact figure."),
    ("Which fees should I type?", "Whatever your exchange shows before you confirm: a trading or convert fee, and the withdrawal fee to your bank. Type them in rand. If you are not sure yet, leave the box empty for a value before fees."),
    ("How do I work out how much USDT I need?", "Tap Rand to USDT, type the rand amount you want to receive, and add the fees in rand. The converter shows how many USDT you need to sell."),
]

def converter(head, sprite, header, footer):
    url = SITE + "/usdt-to-rand/"
    title = "USDT to Rand Converter: USDT to ZAR, live rate | MTG TRIBE"
    desc = "Free USDT to rand converter with a live rate: see what your USDT is worth in South African rand, take off your exchange fees, or work out the USDT you need."
    img = SITE + "/assets/og/tribe-usdt-to-rand.jpg"
    app = {"@type": "WebApplication", "@id": url + "#app", "name": "USDT to Rand Converter", "url": url, "applicationCategory": "FinanceApplication",
           "operatingSystem": "Any (web browser)", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "ZAR"},
           "description": desc, "author": MTG, "publisher": {"@id": SITE + "/#tribe"}}
    faq = {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    ld = {"@context": "https://schema.org", "@graph": [webpage_ld(url, "USDT to Rand Converter", desc, img), app, faq,
          crumbs_ld(url, [("MTG TRIBE", SITE + "/"), ("Dashboard", SITE + "/dashboard/"), ("USDT to Rand Converter", url)])]}
    h = set_head(head, url, title, desc, "USDT to rand, USDT to ZAR, USDT to ZAR converter, Tether to rand, convert USDT to rand, USDT price in rand, ClickBaitPays USDT",
                 "USDT to Rand Converter: what is your USDT worth in rand?", "Live rate, your exchange fees, and Rand to USDT too. Free, on your phone.",
                 img, "USDT to Rand Converter by MTG: live rate and your own fees", ld, CALC_CSS + SIMPLE_CSS)
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in FAQ)
    amts = "".join(f'<button type="button" data-amt="{a}">${a}</button>' for a in (10, 50, 100, 500))
    main = f'''<main id="main">
<section class="hero" aria-labelledby="h1"><div class="grid" aria-hidden="true"></div><div class="hero-in wrap">
  <ol class="crumbs" aria-label="Breadcrumb"><li><a href="/">MTG TRIBE</a></li><li><a href="/dashboard/">Dashboard</a></li><li aria-current="page">USDT to Rand</li></ol>
  <p class="kicker"><i class="dot" aria-hidden="true"></i>Free tool</p>
  <h1 id="h1"><span class="w">USDT to Rand</span>Converter</h1>
  <p class="lede">Earned or holding USDT? See what it is worth in rand with the live rate, then take off the fees your exchange shows you.</p>
</div></section>
<div class="content"><div class="wrap narrow prose">
 <div class="calc">
  <form class="panel" data-calc="zar" novalidate onsubmit="return false" aria-label="USDT to rand converter">
   <div class="seg" role="group" aria-label="Direction"><button type="button" data-dir="u2z" aria-pressed="true">USDT to rand</button><button type="button" data-dir="z2u" aria-pressed="false">Rand to USDT</button></div>
   <div class="fl"><label for="amt">Amount</label><div class="inwrap"><input id="amt" class="field" type="text" inputmode="decimal" autocomplete="off" placeholder="100" data-in="amt"><span class="unit">USDT</span></div><span class="err" data-err="amt"></span></div>
   <div class="chips" data-amts role="group" aria-label="Quick amounts in USDT">{amts}</div>
   <div class="fl"><label for="zrate">Rate</label><div class="inwrap"><input id="zrate" class="field" type="text" inputmode="decimal" autocomplete="off" placeholder="18.50" data-in="zrate"><span class="unit">R per USDT</span></div><span class="err" data-err="zrate"></span></div>
   <p class="ratebox" data-out="status" aria-live="polite"><svg class="ic" aria-hidden="true"><use href="#i-clock"/></svg> <span>Loading the live rate…</span></p>
   <button type="button" class="refresh" data-refresh><svg class="ic" aria-hidden="true" focusable="false"><use href="#i-clock"/></svg>Refresh the live rate</button>
   <div class="fl"><label for="fee">Fees in rand (optional)</label><div class="inwrap"><input id="fee" class="field" type="text" inputmode="decimal" autocomplete="off" placeholder="0" data-in="fee"><span class="unit">ZAR</span></div><span class="hint">Exchange and bank fees, as shown on your exchange's screen.</span><span class="err" data-err="fee"></span></div>
  </form>
  <div class="result" data-result="zar" aria-live="polite">
   <small data-out="biglab">Value in rand</small><b class="big" data-out="main">R0.00</b>
   <div class="row"><span data-out="netlab">After fees</span><b data-out="net">R0.00</b></div>
   <p class="how" data-out="how">Type an amount.</p>
  </div>
 </div>
 <section class="answer" aria-labelledby="qa"><h2 id="qa">Good to know</h2><p>USDT is a digital dollar: 1 USDT is worth about $1. The live rate comes from CoinGecko. Your exchange (for example VALR or Binance) shows its own price and fees, so its screen is always the final word.</p></section>
 <section class="sec" aria-labelledby="hw"><h2 id="hw">How to use it</h2><ol class="steps">
  <li>Type your USDT amount, or tap a quick amount.</li>
  <li>The live rate fills itself in. Prefer your exchange's rate? Type it over the live one.</li>
  <li>Add the fees your exchange shows, in rand, to see what reaches your bank.</li>
  <li>Need a rand amount instead? Tap <b>Rand to USDT</b> to see how many USDT to sell.</li>
 </ol></section>
 <section class="sec faq" aria-labelledby="faq-h"><h2 id="faq-h">Questions people ask</h2>{faq_html}</section>
 <section class="sec" aria-labelledby="more"><h2 id="more">Earn your USDT</h2><p>ClickBaitPays pays in USDT: advertise any link you promote and earn while you do it. MTG's guide shows every step.</p>
  <div class="ask"><span class="cta-w"><span class="halo" aria-hidden="true"></span><a class="cta" href="/cbp/">Read the ClickBaitPays guide{ARROW}</a></span><a class="ghost" href="/dashboard/">Back to the dashboard</a></div></section>
 <p class="disc">Education only, not financial advice. Rates change all the time. <a class="tx" href="/disclaimer/">Disclaimer</a>.</p>
</div></div>
</main>
{CALC_JS}'''
    return page(h, sprite, header, main, footer)

if __name__ == "__main__":
    head, sprite, header, footer = master_parts()
    write("disclaimer/index.html", disclaimer(head, sprite, header, footer))
    write("usdt-to-rand/index.html", converter(head, sprite, header, footer))
