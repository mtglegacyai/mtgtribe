"""The sign-up page: mtgtribe.com/private-alpha/access/ (MTG, 31 Dec 2026). Name, email address, cell phone number, one button, then the main page.

python3 private-alpha/_build/access.py <dir>    the private preview: nothing is sent or kept, and the main page opens with a tap
python3 private-alpha/_build/access.py          writes ../access/index.html, connected to his form (live since 31 Dec 2026).

The answers go to his Google Form "Private Alpha Leads" and its own new Sheet, set up like the PRENET one (tools/prenet/README.md) and separate from it.
Rules: the heading matches the main page. The page says what people agree to, that this is MTG's own list and not the tester list, and what happens with
their details (his general privacy policy says "no sign-up forms", so it is not linked here). The notes at the foot are the main page's own (FOOT)."""
import ast, json, os, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build as B

# his own form "Private Alpha Leads" (connected 31 Dec 2026). It was copied from the PRENET form, so the five numbers are the same in both: only the address
# decides which list a sign-up lands on, and the check below stops the build if it is ever the PRENET one. The edit link and the Sheet never go in this repository.
FORM = dict(action='https://docs.google.com/forms/d/e/1FAIpQLSe5bKBcRRGBfOhB7SVw0E8ubRWV-wUm8TwXibFrnWMSjSbSNw/formResponse',
            f=dict(name='entry.341298952', email='entry.1783528745', phone='entry.824124076', source='entry.237360595', consent='entry.1744393339'))
assert not FORM['action'] or FORM['action'] not in open(os.path.join(B.REPO, 'prenet/_build/build.py'), encoding='utf-8').read(), 'this is the PRENET form: Private Alpha has its own'
URL = B.URL + 'access/'
BTN = 'Get Access'
LEAD = "It's a new wealth app that isn't open to the public yet. Leave your details, and I'll show you how to get on the list, free."
TITLE = 'Beta Testers Wanted: Private Alpha, With MTG'
DESC = "Private Alpha is a new wealth app that isn't open to the public yet. Leave your details, and MTG shows you how to get on the list, free."
WAIT = 8      # seconds before the main page opens by itself: time enough to see the Telegram button; tapping it stops the count
AGREE = f"By tapping {BTN}, you agree that I may email you about Private Alpha, and message you about it on WhatsApp. You can unsubscribe at any time."
AGREE_S = "You agree to my emails and WhatsApp..."                 # what stays in sight under the button: they must see that they agree, before they tap
FOOT_S = "MTG's own page, not the official website..."
OWN = "<b>This is my own list.</b> You join the tester list on the next page, free. Joining it doesn't guarantee an invitation."
WA = B.WA.split('?')[0] + '?text=' + B.quote('Hi MTG 👋 Please take me off your Private Alpha list.')
KEEP = ['I keep your name, email address and number in my own private Google Sheet, with the date and the link that brought you here. I use them for one thing: to tell you about Private Alpha.',
        "I don't sell them, and I don't share them with anyone, Alpha Wave included.",
        f'''Want to leave? Reply STOP to any email, or <a href="{WA}" target="_blank" rel="noopener">tell me on WhatsApp</a>, and I'll delete your details. You can also ask me what I have about you, or ask me to correct it. If you're not happy with my answer, you can go to South Africa's Information Regulator.''',
        'This page is for adults, 18 and over.']


def prenet(name, src):
    """the country lists live in the PRENET sign-up: one list for both pages"""
    s = open(os.path.join(B.REPO, 'prenet/_build', src), encoding='utf-8').read()
    if src.endswith('.py'):
        return next(ast.literal_eval(n.value) for n in ast.parse(s).body if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == name)
    return dict(re.findall(r"'([A-Z][A-Za-z]+/[A-Za-z_/]+)': '([A-Z]{2})'", s))


def fold(line, ps):
    """one short line and an arrow; the rest opens with a tap (MTG, 31 Dec 2026: "as minimal as possible, so that it doesn't take them time to read")"""
    s = line[:-3] + '<i class="el">...</i>' if line.endswith('...') else line
    return f'<details class="dt"><summary><span>{s}</span></summary>{"".join(f"<p>{x}</p>" for x in ps)}</details>'


def foot():
    """the main page's own notes, word for word, folded under one tiny line"""
    ps = re.findall(r'<p>(.*?)</p>', B.FOOT, re.S); assert len(ps) == 3
    return f'<footer>{fold(FOOT_S, ps)}</footer>'


def field(i, label, attrs, box=''):
    return (f'<div class="f"><div class="bx{" pn" if box else ""}">{box}<input id="f-{i}" name="{i}" {attrs} aria-describedby="e-{i}"><label for="f-{i}">{label}</label></div>'
            f'<p class="er" id="e-{i}" role="alert"></p></div>')


def page(preview):
    rd = lambda f: open(os.path.join(HERE, f), encoding='utf-8').read()
    cfg = dict(form=FORM if not preview else dict(action='', f={}), page='mtgtribe.com/private-alpha/access', next='../', wait=WAIT, btn=BTN, tz=prenet('', 'prenet.js'), cc=prenet('CC', 'build.py'),
               yes=f'Yes, by tapping {BTN}: email and WhatsApp about Private Alpha')
    if preview: cfg['preview'] = 1
    nxt = f'href="{B.URL}" target="_blank" rel="noopener"' if preview else 'href="../"'
    end = ('<p class="pv">Preview only: nothing was sent or saved. On the website, the main Private Alpha page opens by itself after ' + str(WAIT) + ' seconds. Here, tap the button.</p>' if preview
           else '<p class="cn">The main page opens in <b id="d-sec">' + str(WAIT) + '</b></p>')
    cc = '<div class="cc"><span id="cc-show" aria-hidden="true">🇿🇦 +27</span><select id="f-cc" name="country" autocomplete="off" aria-label="Country code"></select></div>'
    head = f'''<title>{B.esc(TITLE)}</title>
<meta name="description" content="{B.esc(DESC)}">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="website"><meta property="og:url" content="{URL}"><meta property="og:site_name" content="MTG TRIBE"><meta property="og:title" content="{B.esc(TITLE)}"><meta property="og:description" content="{B.esc(DESC)}">
<meta property="og:image" content="{B.URL}img/og-access.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon-32.png?v=2" sizes="32x32"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=2">'''
    if preview:
        head = '''<title>Private Alpha sign-up</title>
<meta name="claude:search" content="A private preview of a sign-up page for a beta test: a big heading, a short description, boxes for a name, an email address and a cell phone number with a country picker, one button, and a short note on what people agree to. Nothing typed here is sent or saved.">
<link rel="icon" href="img/favicon-32.png" sizes="32x32">'''
    out = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
{head}
<meta name="theme-color" content="#0b0e12">
<link rel="preload" href="fonts/instrument-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>{rd("style.css")}</style>
<style>{rd("access.css")}</style>
</head>
<body>
<div class="sky" aria-hidden="true"><video muted loop playsinline preload="none" tabindex="-1" data-hd="media/room-loop-720.mp4" data-sd="media/room-loop-480.mp4"></video></div>
<header class="top"><div><span class="who"><img src="img/mtg-face-96.webp" width="40" height="40" alt="MTG"><span><b>Private Alpha</b><small>Invited by MTG 👑</small></span></span></div></header>
<main>
<section class="hero"><div class="sec">
<div id="ask">
<p class="pill"><i></i>Private beta, by invitation</p>
<h1><span class="h">{B.H1}</span> <span class="hb">{B.H1B}</span></h1>
<p class="lead">{LEAD}</p>
<form id="sign" method="post" novalidate>
{field("name", "Name", 'autocomplete="given-name" autocapitalize="words" maxlength="60" placeholder="Your first name"')}
{field("email", "Email Address", 'type="email" inputmode="email" autocomplete="email" autocapitalize="off" spellcheck="false" maxlength="120" placeholder="you@example.com"')}
{field("phone", "Cell Phone Number", 'type="tel" inputmode="tel" autocomplete="tel-national" maxlength="20" placeholder="82 123 4567"', cc)}
<div class="hp" aria-hidden="true"><label for="f-web">Leave this empty</label><input id="f-web" name="website" tabindex="-1" autocomplete="off"></div>
<div class="f"><button class="btn send" type="submit" id="f-send">{BTN}{B.ic("arrow")}</button><i id="f-send-e" hidden></i><p class="er" id="e-send-e" role="alert"></p></div>
</form>
<div class="dts">
{fold(AGREE_S, [AGREE, OWN])}
{fold("What Happens With Your Details?", KEEP)}
</div>
</div>
<div class="done" id="done" tabindex="-1" hidden>
<svg class="ok" viewBox="0 0 84 84" aria-hidden="true"><circle cx="42" cy="42" r="38"/><path d="M26 43l11 11 21-23"/></svg>
<h2 id="d-title">Thank You!</h2>
<p>You're on my list. Next, see what Private Alpha is, then register free to get on the tester list.</p>
{end}
<a class="btn" {nxt}>Open The Main Page{B.ic("arrow")}</a>
{B.tg()}
</div>
</div></section>
</main>
{foot()}
<script>window.PA={json.dumps(cfg, ensure_ascii=False, separators=(",", ":"))};</script>
<script>{rd("access.js")}</script>
</body>
</html>
'''
    words = re.sub(r'<(style|script)>.*?</\1>', '', out, flags=re.S)
    for bad in ('—', '–', 'wallet', 'vault', 'usdc', 'usdt'):
        assert bad not in words.lower(), 'keep this off the page: ' + bad
    if preview:
        return out
    return re.sub(r'(?<=[\s"\'(,])(img|fonts)/(?=[\w-]+\.(?:webp|jpg|woff2))', r'../\1/', B.media(out))


if __name__ == '__main__':
    if len(sys.argv) > 1:
        out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True)
        assert not out.startswith(B.REPO), 'the preview goes outside the repository'
        for f in ('img/mtg-face-96.webp', 'img/room-poster.jpg', 'fonts/instrument-sans-latin.woff2', 'media/room-loop-480.mp4', 'media/room-loop-720.mp4'):
            os.makedirs(os.path.join(out, os.path.dirname(f)), exist_ok=True); shutil.copy2(os.path.join(B.ROOT, f), os.path.join(out, f))
        shutil.copy2(os.path.join(B.REPO, 'assets/favicon-32.png'), os.path.join(out, 'img/favicon-32.png'))
        dst = os.path.join(out, 'index.html')
    else:
        if not FORM['action'].endswith('/formResponse') or not all(re.fullmatch(r'entry\.\d+', x) for x in FORM['f'].values()):
            sys.exit("Connect MTG's own Google Form first (FORM in access.py): without it, sign-ups would be lost.")
        dst = os.path.join(B.ROOT, 'access/index.html'); os.makedirs(os.path.dirname(dst), exist_ok=True)
    s = page(len(sys.argv) > 1); open(dst, 'w', encoding='utf-8').write(s); print(dst, round(len(s.encode()) / 1024), 'KB')
