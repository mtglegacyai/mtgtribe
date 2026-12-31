"""The Private Alpha (Alpha Wave) invite page: mtgtribe.com/private-alpha/ (MTG, 30 Dec 2026).
MTG: one beautiful page, laid out like firstwavealpha.com with the Private Alpha dashboard's colours, that invites his tribe to register
with his link and wait for a beta invitation. python3 private-alpha/_build/build.py writes ../index.html (style, script, drawings inlined).

Rules for this page:
- It speaks as MTG and says so: "Invited by MTG", "not the official website". It never passes for Alpha Wave's own site.
- Facts come from the project's public website, its open calls and MTG's own experience. The full meetings (meetings.py) are public on YouTube and
  shared in their public Telegram groups (MTG, 31 Dec 2026); the return figures are taken out.
- No return figures, no income promise, no made-up deadline. Registering does not guarantee an invitation: the page says it.
- LIVE = False keeps it out of search and shows the PRIVATE DRAFT line. Only MTG's word turns it on.
- The videos are never in this public repository (private-alpha/media/ is ignored by git): they play from media.mtgtribe.com, each with a
  fingerprint in its address. A new or changed video: tools/media/r2media.py sync first, then rebuild."""
import hashlib, html, json, os, re, sys
from urllib.parse import quote
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); REPO = os.path.dirname(ROOT)
sys.path.insert(0, HERE)
import scenes as S
import meetings as MT

LIVE = True      # MTG, 30 Dec 2026: "Publish it"
URL = 'https://mtgtribe.com/private-alpha/'
REF = 'https://www.firstwavealpha.com/join/aw-ftxv7qpqi5qi4n3m2zkj'
WA = 'https://wa.me/27721714626?text=' + quote("Hi MTG 👋 I'm on your Private Alpha page (mtgtribe.com/private-alpha) and I'd like to chat.")
TG = 'https://t.me/mtgalphawave'      # his Telegram channel, "PRIVATE ALPHA - Team MTG" (MTG, 31 Dec 2026)
TITLE = 'Private Alpha (Alpha Wave): Register Free With MTG'
DESC = 'Private Alpha is a new wealth app, still in private beta. See what it is, how the invitation works, who is behind it, and register free with MTG.'
esc = lambda s: html.escape(s, quote=True)


def media(s):
    """every media/x.mp4 on the page becomes its address on media.mtgtribe.com, with 8 characters of its MD5"""
    def one(m):
        p = os.path.join(ROOT, 'media', m[1]); v = hashlib.md5(open(p, 'rb').read()).hexdigest()[:8]
        return f'https://media.mtgtribe.com/private-alpha/media/{m[1]}?v={v}'
    return re.sub(r'(?:https://mtgtribe\.com/private-alpha/)?media/([\w.-]+\.mp4)', one, s)

IC = {'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>', 'left': '<path d="M19 12H5M11 6l-6 6 6 6"/>', 'up': '<path d="M12 19V5M5 12l7-7 7 7"/>', 'down': '<path d="M12 5v14M5 12l7 7 7-7"/>',
      'tick': '<path d="M5 12.5l4.5 4.5L19 7.5"/>', 'wait': '<path d="M7 3h10M7 21h10M8 3c0 5 8 5 8 9s-8 4-8 9M16 3c0 5-8 5-8 9s8 4 8 9"/>',
      'what': '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.2a2.6 2.6 0 1 1 3.6 2.6c-.8.4-1.1.9-1.1 1.8M12 16.8v.1"/>', 'steps': '<path d="M4 19h5v-5h5V9h6"/><path d="M17 5l4 4-4 4" transform="translate(-1 0)"/>',
      'team': '<circle cx="9" cy="8" r="3.4"/><path d="M2.8 20c.5-4 3-6 6.2-6s5.7 2 6.2 6M16 5.200a3.3 3.3 0 0 1 0 6M18 14.600c1.9.9 3 2.7 3.3 5.4"/>', 'ask': '<path d="M4 5h16v11H11l-5 4v-4H4z"/><path d="M8 9h8M8 12h5"/>',
      'play': '<circle cx="12" cy="12" r="9"/><path d="M10 8.600v6.800l5.600-3.400z"/>', 'max': '<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>', 'min': '<path d="M9 4v5H4M15 4v5h5M9 20v-5H4M15 20v-5h5"/>', 'x': '<path d="M6 6l12 12M18 6L6 18"/>'}
WAP = '<path fill="currentColor" stroke="none" d="M12 2.200a9.8 9.8 0 0 0-8.4 14.800L2.2 21.800l4.9-1.300A9.8 9.8 0 1 0 12 2.200zm0 1.800a8 8 0 1 1-4.1 14.900l-.3-.2-2.9.8.8-2.8-.2-.3A8 8 0 0 1 12 4zM8.6 7.600c-.2 0-.5.1-.7.4-.3.3-.9.9-.9 2.100s.9 2.4 1 2.600c.100.2 1.8 2.9 4.4 3.9 2.2.9 2.6.7 3.1.6.5 0 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.100-.100-.3-.2-.5-.3l-1.7-.8c-.2-.100-.4-.100-.6.100l-.8 1c-.100.2-.3.2-.5.1-.300-.100-1.1-.4-2-1.2-.8-.7-1.3-1.5-1.4-1.7-.100-.300 0-.4.1-.5l.4-.5.3-.4v-.5l-.8-1.900c-.200-.5-.4-.4-.600-.400z"/>'


TGP = '<path fill="currentColor" stroke="none" d="M21.300 3.300 2.900 10.500c-1 .4-.95 1.750.05 2.050l4.550 1.400 1.750 5.500c.25.8 1.250 1 1.800.4l2.550-2.600 4.600 3.400c.7.5 1.650.1 1.850-.7L23 4.700c.2-1-.75-1.800-1.700-1.400zM8.900 13.400l9.200-5.900-7.300 7-.3 3.200z"/>'


def ic(n, extra=''):
    b = WAP if n == 'wa' else TGP if n == 'tg' else IC[n]
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"{extra}>{b}</svg>'


def tg():
    return f'<a class="mini tg" href="{TG}" target="_blank" rel="noopener">{ic("tg")}Join My Telegram Channel</a>'


def btn(t='Register Now, It\'s Free'):
    return f'<a class="btn" href="{REF}" target="_blank" rel="sponsored noopener">{esc(t)}{ic("arrow")}</a>'


# ------------------------------------------------------------------ the words
# the heading says what the page is for (MTG, 31 Dec 2026: he picked it from three)
H1, H1B = 'Beta Testers Wanted.', 'Be One Of The First Inside Private Alpha.'
LEAD = "Private Alpha is a new wealth app that isn't open to the public yet. Register free, and your name goes on the list. Tester invitations come by email, in small groups, so watch your inbox."
NOPROMISE = "Registering doesn't guarantee an invitation."
# "What Is Private Alpha?" is a short film (MTG, 30 Dec 2026: "much better when explained through a short video. Use my voice, but not my intro
# and outro, no music background"). WHATX is the narration, word for word. The film and these words follow the rules above: open calls and MTG's own words.
WHAT = dict(code='what', t='What Is Private Alpha?', bar='What Is Private Alpha?', d='0:56', iso='PT56S', f='what-is-private-alpha')
WHATX = [
    'What is Private Alpha? They call it a wealth app, not a trading app.',
    "Think of a bus. You choose to get on, but you don't drive. Here, you put in your own money, and their team does the driving. So you don't trade, and you don't watch charts.",
    'How do they say it earns? Picture the money exchange at the airport. It buys a dollar for R17.80, sells it to the next person for R18.20, and keeps the 40 cents in between.',
    "That's called market making. They say it's one of the ways they earn, next to trading done by specialists. Markets move fast, so that gap is never guaranteed.",
    "You'll see two names. Alpha Wave is the waiting list you join first. Private Alpha is the app you enter once you're invited.",
    "Right now, a small group is inside, testing it before the doors open. I'm one of them.",
    "So, that's Private Alpha: a wealth app, driven by a team, and still being tested. Next, let me show you how to get your name on the list.",
]
STEPS = [
    (S.S1, 'Step 1: Tap Register', ["Any Register button on this page opens Alpha Wave's own website, with my invitation already attached. It costs $0."], '', btn('Register Free')),
    (S.S2, 'Step 2: Use Your Everyday Email', ['Create your account with an email address you check every day. Your invitation goes to that address, and later you log in with that same address. So type it carefully.']),
    (S.S3, 'Step 3: Wait For Your Batch', ["Invitations go out in small groups, called batches. On their December call, they said early arrivals and people who share their link come first. No account means no invitation, so get your name on the list."],
     "Registering puts you on the list. It doesn't guarantee an invitation."),
    (S.S4, 'Step 4: Open Your Invitation', ["Your invitation arrives by email, with the link and your own password. That password only works with the email address you registered with, and you can't change it. So keep it private. Check Spam and Promotions too, just in case."]),
    (S.S5, 'Step 5: Decide If You Want To Take Part', ['Taking part starts from $100. That\'s your choice, not a condition for registering. Look around first, ask me anything, and only use money you can leave alone.'],
     "When I joined in December, testers paid no deposit fee and no performance fee. That can change, so check your own screen."),
]
KNOWN = [('Registering costs $0.', 'No card, no deposit.'), ('The people show their faces.', 'They host live calls with their cameras on.'), ("I'm inside with my own money.", 'So I see what a beta tester sees.')]
WAITING = [("The company's registered name.", '"Alpha Wave" is a working name, they said so themselves.'), ('Their licences.', "On a call, they said they're applying where it's required. I haven't seen one yet."),
           ('An independent audit.', "So I don't repeat any return figures on this page."), ('My own withdrawal.', "I haven't tested one yet. When I do, I'll share how it went.")]
FAQ = [
    ('What do I pay to register?', "$0. Registering only creates your free account and puts you on the list."),
    ('When will my invitation come?', "Nobody can promise you a day. Invitations go out in batches, by email. On their December call, they said people who registered early and people who share their link come first. Without an account, you can't be in any batch."),
    ("What if my invitation doesn't come?", "First check Spam and Promotions, and make sure you registered with an email address you still use. Then message me on WhatsApp, and we'll look at it together."),
    ('How much do I need to take part?', "The minimum is $100. You decide after you're invited, never before."),
    ('Does my money start working right away?', "No. First there's a seven day cooling-off period. On their December call, they said you can take your money back out during those days, with no penalty in the first three. After day seven, it goes to work. Read the rules on your own screen first, because they're still improving this part."),
    ('What fees do I pay?', "When I joined in December, I paid no deposit fee and no performance fee. That can change, so read the fees on your own screen before you put anything in."),
    ('How much can I earn?', "I can't promise you anything, and neither can they. They've mentioned targets on their calls, and in the same breath said there are no guarantees. Crypto is risky, so your money can go down as well as up."),
    ('Do I have to invite people?', "No. You can register and simply use the app. They're building a referral plan for people who want to share it. That part is optional."),
    ('Do you earn something if I register?', "I might, later. My link places you in my team, and once their referral plan opens I could earn from it. You pay nothing extra."),
    ('Is this the official website?', "No. This is my own page, as a beta tester. The Register button takes you to the official website, firstwavealpha.com."),
]
# "What Is Beta Testing?" is a short film too (MTG, 31 Dec 2026, on a first version in text: "it makes ... the website look too big ... convert that
# section into an explainer video"; the clip button stays, under the film). BETAX is the narration, word for word.
BETA = dict(code='beta', t='What Is Beta Testing?', bar='What Is Beta Testing?', d='0:54', iso='PT54S', f='what-is-beta-testing')
BETAX = [
    'What is beta testing?',
    'Picture a big show, the night before it opens. The stage is ready. The singer is ready. But the seats are almost empty, because only a few people were invited.',
    'Then a light comes loose. The microphone goes quiet. And somebody in the front row puts up a hand, and says, "That\'s not working."',
    "Good! That's why they're there. The crew fixes it that same night, and when the whole town walks in, the show is ready.",
    "Beta testing is the same, for an app. A small group uses it before it opens to everyone. They try the buttons, they say what's not working, and the team makes it better.",
    "So don't expect perfect from day one. Something may be slow. Something may change. That's exactly what the testing is for.",
    'And the people in those first seats? They know the app before the crowd does. One day, they can say, "I was there from the start."',
    "So, that's beta testing. A few people try it first, so it's better for everyone who comes after.",
]
# people: key, name, what they do (as they introduce themselves on their calls), the quote, where it was said, clip (file, length, title) or None
from people import PEOPLE
from clips import GROUPS
CLIPS = [c for _, g in GROUPS for c in g]


def deck(name, slides, more=''):
    n = len(slides)
    dots = ''.join(f'<button type="button" aria-label="{esc(name)}: {i + 1} of {n}"><i></i></button>' for i in range(n))
    return (f'<div class="{("deck " + more).strip()}" role="group" aria-roledescription="carousel" aria-label="{esc(name)}"><div class="rail" tabindex="0">{"".join(slides)}</div>'
            f'<div class="ctl"><button type="button" class="ar" aria-label="Previous">{ic("left")}</button><div class="dots">{dots}</div><button type="button" class="ar" aria-label="Next">{ic("arrow")}</button></div></div>')


def slide(sc, h, ps, note='', b=''):
    return f'<article class="sl">{sc}<div class="tx"><h3>{h}</h3>{"".join(f"<p>{p}</p>" for p in ps)}{f"<p class=nt>{note}</p>" if note else ""}{b}</div></article>'


def bar(l, r):
    return (f'<div class="pl-bar"><span class="pl-l"><span class="pl-tx">{esc(l)}</span><button type="button" class="pl-b pl-max" data-pl-max aria-label="Full Screen">{ic("max", chr(32) + "class=" + chr(34) + "ic i-max" + chr(34))}{ic("min", chr(32) + "class=" + chr(34) + "ic i-min" + chr(34))}'
            f'<span class="t t-max">Full Screen</span><span class="t t-min">Exit Full Screen</span></button></span><i class="pl-cam" aria-hidden="true"></i><span class="pl-r"><span class="pl-tx">{esc(r)}</span>'
            f'<button type="button" class="pl-b pl-x" data-pl-x aria-label="Close the video"><span class="t">Close</span>{ic("x", chr(32) + "class=" + chr(34) + "ic" + chr(34))}</button></span></div>')


PF = '<svg class="ic" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.2v13.6a1 1 0 0 0 1.5.860l11-6.800a1 1 0 0 0 0-1.720l-11-6.800A1 1 0 0 0 8 5.200z"/></svg>'


def person(p):
    img = f'<img src="img/{p["k"]}-640.webp" srcset="img/{p["k"]}-640.webp 640w, img/{p["k"]}-1280.webp 1280w" sizes="(max-width:760px) 88vw, 620px" width="1280" height="720" loading="lazy" decoding="async" alt="{esc(p["alt"])}">'
    b = (f'<button type="button" class="vplay pulse" style="{p.get("spot", "")}" data-code="{p["k"]}" data-src="media/{p["k"]}.mp4" aria-label="{esc("Play: " + p["vt"] + " (" + p["d"] + ")")}"><span class="pbtn">{PF}</span></button>' if p.get('d') else '')
    return (f'<article class="sl ps"><figure class="vid mtgp"><div class="pl pl-h"><div class="pl-dev">{bar(p["bar"], p.get("d", ""))}<div class="pl-scr">{img}{b}</div></div><i class="pl-deck" aria-hidden="true"><i></i></i></div></figure>'
            f'<div class="tx"><h3>{esc(p["name"])}</h3><p class="rl">{esc(p["role"])}</p></div><blockquote>"{esc(p["q"])}"<cite>{esc(p["at"])}</cite></blockquote></article>')


# the tutorial (MTG's voice, 9:16): a wide cover in the laptop, it plays in the pop-up phone. Kit: kept privately, never in this public repository
HOW = dict(code='how', t='How To Get In Early, Step By Step', bar='How To Get In Early', d='3:03', iso='PT3M3S', f='how-to-join-private-alpha')
HOWX = ("Private Alpha is a new wealth app that hasn't opened to everyone yet. MTG shows how to register, what your invitation looks like, how to log in with it, and why the testing phase matters.")


def how():
    img = '<img src="img/how-cover-640.webp" srcset="img/how-cover-640.webp 640w, img/how-cover-1280.webp 1280w" sizes="(max-width:760px) 88vw, 620px" width="1280" height="720" loading="lazy" decoding="async" alt="How to get in early: register, wait for your batch, log in">'
    b = f'<button type="button" class="vplay pulse" data-play="how" aria-label="{esc("Play: " + HOW["t"] + " (" + HOW["d"] + ")")}"><span class="pbtn">{PF}</span></button>'
    return (f'<figure class="vid mtgp hw"><div class="pl pl-h"><div class="pl-dev">{bar(HOW["bar"], HOW["d"])}<div class="pl-scr">{img}{b}</div></div><i class="pl-deck" aria-hidden="true"><i></i></i></div>'
            f'<figcaption>Watch it once, then do it with me. {HOW["d"]}, in my own voice.</figcaption></figure>')


def film(v, alt):
    """one of the short films, in the laptop: it plays in place"""
    c = v['code']
    img = f'<img src="img/{c}-cover-640.webp" srcset="img/{c}-cover-640.webp 640w, img/{c}-cover-1280.webp 1280w" sizes="(max-width:760px) 88vw, 640px" width="1280" height="720" loading="lazy" decoding="async" alt="{esc(alt)}">'
    b = f'<button type="button" class="vplay pulse" data-code="{c}" data-src="media/{v["f"]}.mp4" data-src-hd="media/{v["f"]}-1080p.mp4" aria-label="{esc("Play: " + v["t"] + " (" + v["d"] + ")")}"><span class="pbtn">{PF}</span></button>'
    return f'<figure class="vid mtgp hw"><div class="pl pl-h"><div class="pl-dev">{bar(v["bar"], v["d"])}<div class="pl-scr">{img}{b}</div></div><i class="pl-deck" aria-hidden="true"><i></i></i></div></figure>'


def what():
    return (film(WHAT, 'What is Private Alpha? A phone with the name on it, and MTG waving from the street')
            + f'<div class="fq rd"><details><summary>Prefer To Read It?<i></i></summary><div>{"".join(f"<p>{esc(p)}</p>" for p in WHATX)}<p class="nt">The rand prices are only an example.</p></div></details></div>')


def beta():
    b = next(c for c in CLIPS if c['k'] == 'hear-beta')
    return (film(BETA, 'What is beta testing? A few people try an app on a stage before everyone else, and one of them puts up a hand')
            + f'<p class="pbw"><button type="button" class="mini pb" data-play="{b["k"]}"><i>{PF}</i>Hear It From Terrel ({b["d"]})</button></p>')


def hear():
    """each group is a deck like the ones above it (MTG, 31 Dec 2026: "a nice beautiful carousel so that people can swipe left and right"): one
    whole clip at a time on every screen, never a piece of the next one, and a badge with the number of clips. The whole card plays, in the pop-up laptop"""
    card = lambda c: (f'<article class="sl cd"><button type="button" class="cb" data-play="{c["k"]}" aria-label="{esc("Play: " + c["q"] + " " + c["who"] + ", " + c["d"])}"><span class="lp"><span><img src="img/{c["k"]}.webp" srcset="img/{c["k"]}.webp 480w, img/{c["k"]}-960.webp 960w" sizes="(max-width:699px) 84vw, 510px" width="480" height="270" loading="lazy" decoding="async" alt=""></span><i>{PF}</i></span>'
                      f'<b>{esc(c["q"])}</b><small>{esc(c["who"])} · {c["d"]}</small></button></article>')
    return ''.join(f'<h3 class="gh"><span>{esc(g)}</span> <small>{PF}{len(cs)} clips</small></h3>' + deck(g, [card(c) for c in cs], 'shelf') for g, cs in GROUPS)


def ld():
    x = {'@type': 'VideoObject', 'name': 'What Is Private Alpha (Alpha Wave)?', 'description': DESC, 'thumbnailUrl': URL + 'img/what-cover-1280.webp', 'uploadDate': '2026-12-30T20:00:00+02:00', 'duration': WHAT['iso'],
         'contentUrl': URL + f'media/{WHAT["f"]}-1080p.mp4', 'transcript': ' '.join(WHATX), 'inLanguage': 'en', 'creator': {'@type': 'Person', 'name': 'MTG', 'url': 'https://mtgtribe.com/'}}
    z = {'@type': 'VideoObject', 'name': 'What Is Beta Testing?', 'description': "Beta testing in under a minute: a small group uses an app before it opens to everyone, says what isn't working, and the team makes it better.", 'thumbnailUrl': URL + 'img/beta-cover-1280.webp',
         'uploadDate': '2026-12-31T09:00:00+02:00', 'duration': BETA['iso'], 'contentUrl': URL + f'media/{BETA["f"]}-1080p.mp4', 'transcript': ' '.join(BETAX), 'inLanguage': 'en', 'creator': {'@type': 'Person', 'name': 'MTG', 'url': 'https://mtgtribe.com/'}}
    v = {'@type': 'VideoObject', 'name': 'How To Join Private Alpha (Alpha Wave), Step By Step', 'description': HOWX, 'thumbnailUrl': URL + 'img/how-cover-1280.webp', 'uploadDate': '2026-12-31T05:30:00+02:00', 'duration': HOW['iso'],
         'contentUrl': URL + f'media/{HOW["f"]}-1080p.mp4', 'inLanguage': 'en', 'creator': {'@type': 'Person', 'name': 'MTG', 'url': 'https://mtgtribe.com/'}}
    f = {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': [{'@type': 'WebPage', 'url': URL, 'name': TITLE, 'description': DESC, 'inLanguage': 'en'}, x, z, v, f]}, ensure_ascii=False).replace('</', '<\\/') + '</script>'


def lst(rows, icon):
    return '<ul>' + ''.join(f'<li><i class="c">{ic(icon)}</i><p><b>{esc(a)}</b> <span>{esc(b)}</span></p></li>' for a, b in rows) + '</ul>'


NAV = [('what', 'What', 'what'), ('steps', 'Steps', 'steps'), None, ('team', 'Team', 'team'), ('answers', 'Answers', 'ask')]


# the independence and earnings notes: the same words on every page of this guide
FOOT = """<footer><p>This page belongs to MTG 👑 | Your Digital Architect, an independent beta tester. It isn't Alpha Wave's or Private Alpha's official website. The official website is firstwavealpha.com.</p>
<p>It's shared for education, and it isn't financial advice. Crypto can go down as well as up. If you register with my link, I may earn from it later.</p><!--draft--><p><a href="https://mtgtribe.com/">mtgtribe.com</a></p></footer>"""


def shell(main, vids, nav, title=TITLE, desc=DESC, url=URL, og='img/og.jpg', robots='', ld='', more='', home='#start', skip='#what'):
    css = open(os.path.join(HERE, 'style.css'), encoding='utf-8').read()
    pcss = open(os.path.join(REPO, 'assets/tribe/mtg-player.css'), encoding='utf-8').read()
    js = open(os.path.join(HERE, 'page.js'), encoding='utf-8').read()
    pjs = open(os.path.join(REPO, 'assets/tribe/mtg-player.js'), encoding='utf-8').read()
    robots = 'noindex,nofollow' if not LIVE else robots or 'index,follow,max-image-preview:large'
    draft = '' if LIVE else '<p>Private draft for MTG. Not published.</p>'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0b0e12">
<meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:site_name" content="MTG TRIBE"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{URL}{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon-32.png?v=2" sizes="32x32"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=2">
<link rel="preload" href="fonts/instrument-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>{pcss}</style>
<style>{css}</style>
</head>
<body>
<a class="skip" href="{skip}">Skip to the videos</a>
<div class="sky" aria-hidden="true"><video muted loop playsinline preload="none" tabindex="-1" data-hd="media/room-loop-720.mp4" data-sd="media/room-loop-480.mp4"></video></div>
<svg width="0" height="0" style="position:absolute" aria-hidden="true">{S.DEFS}</svg>
<header class="top"><div><a class="who" href="{home}"><img src="img/mtg-face-96.webp" width="40" height="40" alt="MTG"><span><b>Private Alpha</b><small>Invited by MTG 👑</small></span></a><a class="wa" href="{WA}" target="_blank" rel="noopener" aria-label="Chat with me on WhatsApp">{ic("wa")}<span>WhatsApp Me</span></a></div><i class="read"></i></header>
<main>
{main}
</main>
{FOOT.replace("<!--draft-->", draft)}
<nav class="bb" aria-label="Sections"><ul>{nav}</ul></nav>
<div class="ud off" data-ud><button type="button" aria-label="Up">{ic("up")}</button><button type="button" aria-label="Down">{ic("down")}</button></div>
<div class="sheet player" id="player" role="dialog" aria-modal="true" aria-label="Video player" hidden><div class="sheet-in"><div class="pl pl-v" id="pl-pop"><div class="pl-dev">{bar("", "")}<div class="pl-scr"></div></div><i class="pl-deck" aria-hidden="true"><i></i></i></div></div></div>
{ld}
<script>window.MTGV={vids};</script>
<script>{pjs}</script>
<script>{js}</script>{more}
</body>
</html>
'''


def navbar(items):
    """the bottom bar: (address, words, icon) and None for the Register button in the middle"""
    return ''.join(f'<li><a href="{x[0]}"{" data-s=" + chr(34) + (x[3] if len(x) > 3 else x[0][1:]) + chr(34) if x[0][0] == "#" else ""}>{ic(x[2])}{x[1]}</a></li>' if x else f'<li class="go"><a href="{REF}" target="_blank" rel="sponsored noopener"><span>{ic("arrow")}</span>Register</a></li>' for x in items)


def mjs():
    return '\n<script>' + open(os.path.join(HERE, 'meet.js'), encoding='utf-8').read() + '</script>'


def mv(ms):
    return ''.join(f',"{m["code"]}":{{"t":"{esc(m["t"])}","bar":"Meeting {m["n"]}","d":"{m["d"]}","o":"h"}}' for m in ms)


def page():
    vids = '{' + ','.join(f'"{p["k"]}":{{"t":"{p["vt"]}","bar":"{p["bar"]}","d":"{p["d"]}","o":"h"}}' for p in PEOPLE if p.get('d')) + ''.join(f',"{c["k"]}":{{"t":"{c["q"]}","bar":"{c["q"]}","d":"{c["d"]}","o":"h","s":"media/{c["k"]}.mp4"}}' for c in CLIPS) + f',"how":{{"t":"{HOW["t"]}","bar":"{HOW["bar"]}","d":"{HOW["d"]}","o":"v","s":"media/{HOW["f"]}.mp4","h":"media/{HOW["f"]}-1080p.mp4","p":"img/how-poster.webp"}},"what":{{"t":"{WHAT["t"]}","bar":"{WHAT["bar"]}","d":"{WHAT["d"]}","o":"h"}},"beta":{{"t":"{BETA["t"]}","bar":"{BETA["bar"]}","d":"{BETA["d"]}","o":"h"}}' + mv([MT.M24]) + '}'
    nav = navbar([('#' + x[0], x[1], x[2]) if x else None for x in NAV])
    main = f'''<section class="hero" id="start"><div class="sec">
<p class="pill"><i></i>Private beta, by invitation</p>
<h1><span class="h">{H1}</span> <span class="hb">{H1B}</span></h1>
<p class="lead">{LEAD}</p>
{btn()}
<p class="fine"><b>{NOPROMISE}</b> Opens the official Alpha Wave website, with my link attached.</p>
<ul class="tiles"><li><b>$0</b>to register</li><li><b>Email</b>brings your invitation</li><li><b>$100</b>to take part, if you choose</li></ul>
</div></section>

<section class="sec" id="what"><h2>What Is Private Alpha?</h2><p class="lead">Press play. It takes less than a minute, and I explain it in my own voice.</p>{what()}</section>

<section class="sec" id="beta"><h2>What Is Beta Testing?</h2><p class="lead">Think of a big show, the night before it opens. Press play, it's under a minute.</p>{beta()}</section>

<section class="sec" id="steps"><h2>How You&nbsp;Get&nbsp;In, Step&nbsp;By&nbsp;Step</h2><p class="lead">You do the first two today. It takes a few minutes.</p>{how()}{deck("How you get in", [slide(*x) for x in STEPS])}</section>

<section class="sec" id="team"><h2>Who Is Behind It?</h2><p class="lead">These are the people who show up on their calls. I'm sharing how they introduce themselves. I haven't checked their backgrounds yet.</p>{deck("Who is behind it", [person(p) for p in PEOPLE])}</section>

<section class="sec" id="hear"><h2>Hear It From Them</h2><p class="lead">Real questions, in their own words, from their open calls. Swipe, press play, then make up your own mind.</p>{hear()}</section>

{MT.section(sys.modules[__name__])}

<section class="sec" id="honest"><h2>What I Know, And What I'm Still Waiting For</h2><p class="lead">You're my tribe, so you get the same list I keep for myself.</p>
<div class="ls"><h3>What I know</h3>{lst(KNOWN, "tick")}<h3>What I'm still waiting for</h3><div class="w">{lst(WAITING, "wait")}</div></div></section>

<section class="sec st" id="story"><img class="me" src="img/mtg-face-200.webp" width="200" height="200" loading="lazy" alt="MTG, Your Digital Architect"><h2>Why I'm Sharing This With You Now</h2>
<p>I usually hear about things when everybody's already inside. This time I was invited while they're still testing. I've never been this early in anything.</p>
<p>I don't know yet how big it gets, or if it works out the way they plan. What I can do is hold the door open for you, so you can look for yourself from day one, just like me.</p>
{btn()}<p class="fine">It's free. You decide the rest later.</p></section>

<section class="sec" id="answers"><h2>Quick Answers</h2><div class="fq">{"".join(f'<details name="faq"><summary>{esc(q)}<i></i></summary><div><p>{esc(a)}</p></div></details>' for q, a in FAQ)}</div></section>

<section class="sec end" id="register">{S.S3}<h2>Get Your Name On The List</h2><p class="lead">No account, no invitation. Register with your everyday email, then watch your inbox. If you get stuck, I'm one message away.</p>
{btn()}<div class="two"><a class="mini" href="{WA}" target="_blank" rel="noopener">{ic("wa")}Chat With Me On WhatsApp</a>{tg()}</div></section>'''
    return shell(main, vids, nav, ld=ld(), more=mjs())


def meetings():
    """/private-alpha/meetings/: reached through the button under Meeting 24, so it stays out of search (MTG: "they mustn't be available immediately")"""
    nav = navbar([('../#what', 'What', 'what'), ('../#steps', 'Steps', 'steps'), None, ('#list', 'Meetings', 'play', 'list stage'), ('../#answers', 'Answers', 'ask')])
    out = shell(MT.page(sys.modules[__name__]), '{' + mv(MT.MEET)[1:] + '}', nav, title='Private Alpha: Five Full Meetings To Watch', desc='Sit in on five full Private Alpha meetings: what it is, how they protect capital, the rules, the office and a look inside. Your place is kept.',
                url=URL + 'meetings/', og='img/og-meetings.jpg', robots='noindex,follow', more=mjs(), home='../', skip='#stage')
    return re.sub(r'(?<=[\s"\'(,])(img|fonts)/(?=[\w-]+\.(?:webp|jpg|woff2))', r'../\1/', out)


if __name__ == '__main__':
    pcss = open(os.path.join(REPO, 'assets/tribe/mtg-player.css'), encoding='utf-8').read()
    for name, out in (('index.html', media(page())), ('meetings/index.html', media(meetings()))):
        assert not re.search(r'(?<!mtgtribe\.com/private-alpha/)media/[\w.-]+\.mp4', out), 'a video still points at the page folder'
        for bad in ('—', '–'):
            assert bad not in out.replace(pcss, ''), 'a dash is on the page'
        for bad in ('wallet', 'vault', 'usdc', 'usdt'):      # words kept off these pages
            assert bad not in re.sub(r'<style>.*?</style>', '', out, flags=re.S).lower(), 'a word that stays off this page: ' + bad
        assert out.count(REF) >= (4 if name == 'index.html' else 2) and 'rel="sponsored noopener"' in out
        os.makedirs(os.path.dirname(os.path.join(ROOT, name)), exist_ok=True)
        open(os.path.join(ROOT, name), 'w', encoding='utf-8').write(out)
        print('private-alpha/' + name, round(len(out.encode()) / 1024), 'KB')
