#!/usr/bin/env python3
"""mtgtribe.com/mintcopy: the order form for your own copy of MTG's MoveMint guide (MTG, 29 Nov 2026: "Yes, I can clone it
for anyone ... $30 once-off ... we will make an order form similar to the ones we made for other projects").

python3 mint/_build/order.py                 writes mintcopy/index.html
MINT_PREVIEW=1 python3 mint/_build/order.py <dir>   writes a private preview copy into <dir>/mintcopy.html (relative links)

Same design as /mint (mint.css), same flow as /bwcopy and /cbpcopy: the form opens WhatsApp to MTG with every answer filled in,
nothing is stored on the website. Every copy lives at mtgtribe.com/mint/<name>.
"""
import os, re, sys, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B

PREVIEW = os.environ.get('MINT_PREVIEW') == '1'
SITE, REF, REPO, HERE = B.SITE, B.REF, B.REPO, B.HERE
URL = SITE + '/mintcopy/'
PRICE_USD = 30
WA_MTG = 'https://wa.me/27721714626'
WA_NUM = '072 171 4626'
COPY_AT = 'mtgtribe.com/mint/'
TITLE = 'Your Own MoveMint Website With Your Link, $30 Once-Off'
DESC = ('Get MTG\'s MoveMint guide (the videos, the real contract address and the 4 steps) on your own page at mtgtribe.com/mint/yourname, '
        'with your MoveMint buy link on every button. $30 once-off, paid after it is built.')
OG_T = 'Your own MoveMint website, with your link on every button'
OG_D = 'MTG\'s MoveMint guide on your own page at mtgtribe.com/mint/yourname. $30 once-off, paid only after it is built.'
esc, a = B.esc, B.a
EXTRA = {
 'user': '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
 'globe': '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
 'pencil': '<path d="M21.174 6.812a1 1 0 0 0-3.986-3.987L3.842 16.174a2 2 0 0 0-.5.83l-1.321 4.352a.5.5 0 0 0 .623.622l4.353-1.32a2 2 0 0 0 .83-.497z"/><path d="m15 5 4 4"/>',
 'clock': '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
 'back': '<path d="m12 19-7-7 7-7"/><path d="M19 12H5"/>',
 'lock': '<rect width="18" height="11" x="3" y="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
}
ic = B.ic
SPRITE = B.SPRITE.replace('<defs>', '<defs>' + ''.join(
    f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in EXTRA.items()), 1)
def tick(): return f'<span class="tick" aria-hidden="true">{ic("check")}</span>'

PERKS = [('globe', 'Your Own Address', f'{COPY_AT}yourname: short, easy to share in your bio, your status and your group.'),
         ('link', 'Your Buy Link On Every Button', 'Every Get MINT button and every step uses your MoveMint buy link, so the people who join from your page are linked to you.'),
         ('play', 'Every Video, Every Step', 'The trailer, How It Works, Part 1 and Part 2, the founder call with its key moments, the 4 steps and the answers.'),
         ('shield', 'Safe And Accurate', 'The real contract address checked on chain and the official MoveMint channels, so your people buy the real MINT.'),
         ('users', 'Your Group And Socials', 'Your WhatsApp group and your social links on the page, if you want them there.'),
         ('pencil', '5 Free Edits', 'Change your name, links or socials later at no cost.')]
FAQ = [('Do I need my own MoveMint account first?', 'Yes. Your page uses your own MoveMint buy link, and you get that link inside the MoveMint app (Wallet, Buy link, Copy my buy link). Many people start small: MTG tested every step with $10.'),
       ('Where do I find my buy link?', 'Open the MoveMint app, go to your Wallet, tap Buy link at the top, then tap Copy my buy link. It looks like app.movemint.world/buy/yourname. Paste it in the form.'),
       ('How do I pay?', f'${PRICE_USD} once-off, in USDT (BEP20 or TRC20) or in SOL on Solana (the amount of SOL worth ${PRICE_USD} on the day you pay). You only pay once your website is built and you have seen it. USDT is a digital dollar: 1 USDT is worth about $1.'),
       ('What can I change later?', 'Your name, your links and your socials, with 5 free edits. Just message MTG on WhatsApp.'),
       ('Is this official MoveMint?', 'No. It is MTG\'s independent guide to MoveMint with your own links in it. It links to the official MoveMint channels for reference.')]

def page():
    css = open(os.path.join(HERE, 'mint.css')).read() + open(os.path.join(HERE, 'order.css')).read()
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S); css = re.sub(r'\s*\n\s*', '', css)
    js = open(os.path.join(HERE, 'mint.js')).read() + open(os.path.join(HERE, 'order.js')).read()
    G = 'https://mtgtribe.com' if PREVIEW else ''
    R = f'href="{REF}" target="_blank" rel="sponsored noopener"'
    f = lambda n, label, ph='', req=False, hint='', typ='text', mode='': (
        f'<div class="field"><label for="o-{n}">{label}{" <i>*</i>" if req else ""}</label>'
        f'<input id="o-{n}" name="{n}" type="{typ}" placeholder="{ph}" autocomplete="off"{" required" if req else ""}{f" inputmode=\"{mode}\"" if mode else ""}>'
        + (f'<small>{hint}</small>' if hint else '') + '</div>')
    pay = ''.join(f'<label class="opt"><input type="radio" name="pay" value="{v}"{" checked" if i == 0 else ""}><span>{t}</span></label>'
                  for i, (v, t) in enumerate([(f'${PRICE_USD} in USDT BEP20', f'${PRICE_USD} In USDT (BEP20)'), (f'${PRICE_USD} in USDT TRC20', f'${PRICE_USD} In USDT (TRC20)'),
                                              (f'${PRICE_USD} in SOL (Solana)', f'${PRICE_USD} In SOL (Solana)')]))
    perks = ''.join(f'<li class="perk rv">{ic(i)}<div><b>{esc(t)}</b><p>{esc(d)}</p></div></li>' for i, t, d in PERKS)
    faq = ''.join(f'<details><summary>{esc(q)}</summary><div class="a"><p>{esc(x)}</p></div></details>' for q, x in FAQ)
    phone = f'''<figure class="omock" aria-label="Preview of your own MoveMint website">
  <div class="om-ph"><div class="om-bz"><div class="om-sc"><span class="om-isl" aria-hidden="true"></span>
   <div class="om-bar">{ic('lock')}<span>{COPY_AT}<b data-out="slug">yourname</b></span></div>
   <img src="{a('/mint/img/mintcopy-phone.webp')}" width="540" height="881" alt="Your copy of the MoveMint guide: the hero, the trailer and the Get MINT buttons" loading="eager" decoding="async">
  </div></div></div>
  <figcaption>{tick()}Your link on every <b>Get MINT</b> button</figcaption></figure>'''
    body = f'''<a class="skip" href="#main">Skip to the form</a>
<div class="sky" aria-hidden="true"><i></i><i></i><i></i></div>
{SPRITE}
<header class="top"><div class="wrap">
 <a class="brand" href="{G}/mint/" aria-label="Back to MTG's MoveMint guide"><img class="logo" src="{a('/mint/img/mtg-tribe-logo-96.webp')}" srcset="{a('/mint/img/mtg-tribe-logo-96.webp')} 1x, {a('/mint/img/mtg-tribe-logo-192.webp')} 2x" width="44" height="44" alt="MTG TRIBE logo"><span class="bt"><b>MTG</b><small>MINT guide</small></span></a>
 <a class="btn btn-ghost cta-sm" href="{G}/mint/" aria-label="Back to the MoveMint guide">{ic('back')}<span class="lbl">Back To The Guide</span></a>
</div></header>

<main id="main">
<section class="hero ohero" id="top"><div class="wrap ohero-in">
 <div class="otext">
  <p class="eye"><i aria-hidden="true"></i>Your Own MoveMint Website</p>
  <h1>Congratulations. Let's Build <span class="k">Your Own MoveMint Website</span></h1>
  <p class="lead">Everything on mtgtribe.com/mint (the videos, the real contract address, the 4 steps) on your own page at <b>{COPY_AT}<wbr>yourname</b>, with your MoveMint buy link on every button. Fill this in and it goes straight to MTG on WhatsApp.</p>
  <ul class="trust"><li>{ic('badge')}${PRICE_USD} Once-Off</li><li>{ic('wallet')}Pay After It Is Built</li><li>{ic('clock')}Ready The Same Day</li><li>{ic('pencil')}5 Free Edits</li></ul>
  <div class="acts"><a class="btn btn-gold" href="#order">{ic('zap')}<span class="lbl">Fill In My Order</span>{ic('arrow', 'go')}</a><a class="btn btn-ghost" href="{G}/mint/yourname/">{ic('play')}<span class="lbl">See A Sample Page</span></a></div>
 </div>
 {phone}
</div></section>

<section class="sec"><div class="wrap">
 <p class="kick rv">{ic('spark')}What You Get</p>
 <h2 class="rv">The Whole Guide, <span class="k">With Your Name On It</span></h2>
 <ul class="perks">{perks}</ul>
</div></section>

<section class="sec" id="order"><div class="wrap">
 <p class="kick rv">{ic('pencil')}Your Order</p>
 <h2 class="rv">Two Minutes, <span class="k">Then It Goes To MTG</span></h2>
 <form class="oform" data-order novalidate>
  <fieldset><legend>{ic('user')}About You</legend>
   {f('name', 'Your name, as it should appear', 'Zizi', True)}
   {f('wa', 'Your WhatsApp number', '072 123 4567', True, typ='tel')}
  </fieldset>
  <fieldset><legend>{ic('globe')}Your Address</legend>
   {f('slug', 'The name at the end of your address', 'zizi', True, f'Letters and numbers only. Every copy lives at {COPY_AT}yourname.')}
   <p class="addrprev">{ic('link')}<span>Your website: <b data-out="addr">{COPY_AT}yourname</b></span></p>
  </fieldset>
  <fieldset class="key"><legend>{ic('link')}Your MoveMint Buy Link <span class="must">Most Important</span></legend>
   {f('ref', 'Paste your MoveMint buy link', 'https://app.movemint.world/buy/yourname', True, 'Every Get MINT and Join button on your page will use it, so the people who join from your page are linked to you.', mode='url')}
   <ol class="findlink" aria-label="Where to find your buy link"><li><b>1</b><span>Open the MoveMint app and go to your <b>Wallet</b></span></li><li><b>2</b><span>Tap <b>Buy link</b> at the top</span></li><li><b>3</b><span>Tap <b>Copy my buy link</b> and paste it above</span></li></ol>
   {f('ios', 'Your MoveMint World iPhone app invite link (optional)', 'https://themovemintapp.com/i/...', hint='If you have one. Your page then gets an iPhone App button with your invite.', mode='url')}
  </fieldset>
  <fieldset><legend>{ic('users')}Your Group And Socials</legend>
   {f('group', 'Your WhatsApp group link (optional)', 'https://chat.whatsapp.com/...', hint='No group yet? You can add it later.', mode='url')}
   <details class="more"><summary>{ic('users')}Add Your Social Links (Optional)</summary>
    {f('tiktok', 'TikTok', 'https://www.tiktok.com/@...', mode='url')}
    {f('fb', 'Facebook', 'https://www.facebook.com/...', mode='url')}
    {f('yt', 'YouTube', 'https://www.youtube.com/@...', mode='url')}
    {f('tg', 'Telegram', 'https://t.me/...', mode='url')}
    {f('ig', 'Instagram', 'https://www.instagram.com/...', mode='url')}
   </details>
  </fieldset>
  <fieldset><legend>{ic('wallet')}How You'd Like To Pay</legend>
   <div class="opts">{pay}</div>
   <small class="fine">${PRICE_USD} once-off. USDT is a digital dollar: 1 USDT is worth about $1. You only pay once your website is built and you've seen it, and you agree the details with MTG on WhatsApp.</small>
  </fieldset>
  <fieldset><legend>{ic('chat')}Anything Else?</legend>
   <div class="field"><label for="o-notes">Notes for MTG (optional)</label><textarea id="o-notes" name="notes" rows="3" placeholder="Anything you'd like on your page"></textarea></div>
  </fieldset>
  <div class="osend"><button type="submit" class="btn btn-gold">{ic('whatsapp')}<span class="lbl">Send My Order On WhatsApp</span>{ic('arrow', 'go')}</button>
   <p class="fine">This opens WhatsApp with your details filled in. Nothing is stored on this website. After sending, share your profile photo in the same chat.</p></div>
  <div class="sent" data-sent hidden>{tick()}<div><b>Almost Done</b><p>Press send in WhatsApp. MTG will reply on {WA_NUM}. Didn't open? <a class="lk" href="{WA_MTG}" target="_blank" rel="noopener">Open WhatsApp</a>.</p></div></div>
 </form>

 <div class="nolink rv">{ic('help')}<div><b>No MoveMint Buy Link Yet?</b>
  <p>You need your own MoveMint account to get your buy link. Join with MTG's invite (you get +20% bonus MINT on your buy, once approved), follow the 4 steps, then come back here.</p>
  <div class="acts"><a class="btn btn-ghost" {R}>{ic('zap')}<span class="lbl">Join MoveMint With MTG's Invite</span></a><a class="btn btn-ghost" href="{G}/mint/#start">{ic('steps')}<span class="lbl">See The 4 Steps</span></a></div></div></div>
</div></section>

<section class="sec" id="faq"><div class="wrap">
 <p class="kick rv">{ic('help')}Questions</p>
 <h2 class="rv">Short <span class="k">Answers</span></h2>
 <div class="faq rv">{faq}</div>
</div></section>
</main>

<footer class="foot"><div class="wrap">
 <img class="flogo" src="{a('/mint/img/mtg-tribe-logo-192.webp')}" width="96" height="96" alt="MTG TRIBE logo" loading="lazy" decoding="async">
 <p class="slog">We learn best when we teach others.</p>
 <p class="sig">Let's Get This Crypto! 💪</p>
 <div class="fl"><strong>MTG 👑 | Your Digital Architect</strong><span><a href="{G}/mint/">MoveMint guide</a><a href="{G}/">MTG TRIBE home</a><a href="{G}/group/">WhatsApp Group</a></span></div>
 <p class="fine">© 2026 MTG. Your copy is MTG's independent MoveMint guide with your own links, and you are responsible for how you share it. Not official MoveMint material. Education only, not financial advice.</p>
</div></footer>
<div class="ud" data-ud><button type="button" data-up aria-label="Back to the top">{ic('up')}</button><button type="button" data-down aria-label="Next section">{ic('down')}</button></div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script>window.__mtgUD=1;window.MINTCOPY={json.dumps({'wa': WA_MTG, 'at': COPY_AT, 'price': PRICE_USD})};</script>
<script>{js}</script>'''
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': URL + '#page', 'url': URL, 'name': TITLE, 'description': DESC, 'inLanguage': 'en',
         'isPartOf': {'@type': 'WebSite', 'name': 'MTG TRIBE', 'url': SITE + '/'}, 'primaryImageOfPage': {'@type': 'ImageObject', 'url': SITE + '/mint/img/og-mintcopy.jpg', 'width': 1200, 'height': 630}},
        {'@type': 'Service', 'name': 'Your own MoveMint website', 'serviceType': 'Personal copy of MTG\'s MoveMint guide with your buy link', 'provider': {'@type': 'Person', 'name': 'MTG', 'url': SITE + '/'},
         'offers': {'@type': 'Offer', 'price': str(PRICE_USD), 'priceCurrency': 'USD', 'url': URL, 'availability': 'https://schema.org/InStock'}},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': x}} for q, x in FAQ]},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'MTG TRIBE', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'MoveMint guide', 'item': SITE + '/mint/'}, {'@type': 'ListItem', 'position': 3, 'name': 'Your own MoveMint website', 'item': URL}]}]}, ensure_ascii=False)
    og = a('/mint/img/og-mintcopy.jpg')
    head = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(TITLE)}</title>
<meta name="description" content="{esc(DESC)}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<meta name="author" content="MTG">
<link rel="canonical" href="{URL}">
<meta name="theme-color" content="#031110">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="website"><meta property="og:site_name" content="MTG TRIBE"><meta property="og:locale" content="en_GB">
<meta property="og:title" content="{esc(OG_T)}">
<meta property="og:description" content="{esc(OG_D)}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{SITE}{og}"><meta property="og:image:secure_url" content="{SITE}{og}">
<meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Your own MoveMint website with your link on every button, $30 once-off, at mtgtribe.com/mintcopy">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(OG_T)}">
<meta name="twitter:description" content="{esc(OG_D)}">
<meta name="twitter:image" content="{SITE}{og}">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png?v=2">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=2">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Manrope:wght@500;600;700;800&family=JetBrains+Mono:wght@500&display=swap">
<script>if(location.protocol==='http:'&&location.hostname==='mtgtribe.com')location.replace('https:'+location.href.slice(5));if('IntersectionObserver' in window&&!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches))document.documentElement.classList.add('js');</script>
<style>{css}</style>
<script type="application/ld+json">{ld}</script>
</head>
<body class="orderpage">
'''
    return head + body + '\n</body>\n</html>\n'

if __name__ == '__main__':
    out = page()
    bad = [c for c in ('\u2014', '\u2013') if c in out]
    if bad: sys.exit('em or en dash found in the page: ' + repr(bad))
    if PREVIEW:
        dst = sys.argv[1]
        out = out.replace('href="/assets/favicon-32.png?v=2"', 'href="assets/favicon-32.png?v=2"').replace('href="/assets/apple-touch-icon.png?v=2"', 'href="assets/apple-touch-icon.png?v=2"')
        out = re.sub(r'(src|href|srcset)="/(mint|assets)/', r'\1="\2/', out); out = re.sub(r'(, )/(mint|assets)/', r'\1\2/', out)
        out = out.replace('<title>' + esc(TITLE) + '</title>', '<title>MoveMint Website Order</title>\n<link rel="artifact-thumbnail" href="mint/img/og-mintcopy.jpg">')
        open(os.path.join(dst, 'mintcopy.html'), 'w').write(out); print('preview written to', dst)
    else:
        os.makedirs(os.path.join(REPO, 'mintcopy'), exist_ok=True)
        open(os.path.join(REPO, 'mintcopy', 'index.html'), 'w').write(out)
        print('mintcopy/index.html', len(out) // 1024, 'KB')
