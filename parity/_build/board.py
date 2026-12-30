"""The Parity dashboard, mtgtribe.com/parity/dashboard/ (MTG, 29 Dec 2026: "give Parity a decent, nice, clean dashboard like we have on
bellveraffiliates.com, clickbaitpays, bitcoinwealthpays.com ... change the hamburger icon at the top right ... an icon of a dashboard, such that when
clicked it takes the visitor into the professionally designed dashboard that lists all the topics on the left, that has the expand and collapse menu
button ... even more professional, more clean, more elegant, and more sleek ... Once you've done it, put it live").

One page of screens, one topic each, like his other dashboards, but instant: every topic is already there, with its own address (#/timing), so Back works.
- The menu on the left lists every topic in GROUPS. Its handle folds it to a strip of icons on a computer (remembered); under 1024 px it slides in over the page.
- Find: type a word, and the topics and the answers that have it are listed.
- Read topics get a tick, and Welcome always offers the next one. Ticks stay in the visitor's own browser (parity-dash-read).
- Nothing is written twice: the screens are the app's (app.py), and those are the website's own sections (sections.py), answers and videos. Change the words there.
- It replaced the pull-down menu of the main page (29 Dec 2026): the top bar's dashboard icon opens it.
- noindex: the website's own pages are the ones for search. Client copies get their own at mtgtribe.com/parity/<slug>/dashboard/ (copykit.dashboard).
Look: board.css, after parity.css, sections.css, the video dashboard's and app.css. Behaviour: board.js, plus the parts of app.js it shares (shared()).
MTG's rules hold: one gold Join button on a screen of its own, a face on every WhatsApp link, the independent member line, no returns, no dashes."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'dashboard'
PATH = '/parity/dashboard/'
TITLE = 'Parity Arbitrage Dashboard: Every Topic, In Order'
DESC = 'Every Parity Arbitrage topic in one clean dashboard: how it works, the steps, the terms, the timing, the videos and quick answers.'

ICONS = {
 'compass': '<circle cx="12" cy="12" r="10"/><path d="m16.2 7.8-2.1 6.3-6.3 2.1 2.1-6.3z"/>',
 'info': '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/>',
 'map': '<path d="M9 4 3 6.5v14L9 18l6 2.5 6-2.5V4l-6 2.5z"/><path d="M9 4v14"/><path d="M15 6.5v14"/>',
 'mail': '<rect width="20" height="16" x="2" y="4" rx="2.4"/><path d="m22 7.5-8.9 5.7a2 2 0 0 1-2.2 0L2 7.5"/>',
}

# (group, [(key, icon, title, one line, the video whose picture stands for it, the questions shown under it)])
GROUPS = [
 ('Start Here', [
    ('what', 'info', 'What Is Parity?', 'The whole idea, in 2 minutes', 'explainer', ['Is Parity Arbitrage legit?', 'Are returns guaranteed?']),
    ('how', 'scale', 'How It Works', 'One event, two prices, one gap', 'arb', ['What is a prediction market?', 'How does prediction market arbitrage work?']),
    ('diff', 'zap', 'Not Crypto Trading', 'Measuring, not guessing', 'diff', ['Is Parity crypto trading?', 'Is Parity gambling?'])]),
 ('Why Now', [
    ('now', 'chart', 'A Booming Market', 'The numbers behind it', 'whynow', ['How big are prediction markets?']),
    ('who', 'user', 'Who Is Behind Parity', 'Meet JD Osorio, founder and CEO', 'whynow', ['Who is the founder and CEO of Parity Arbitrage?']),
    ('road', 'rocket', 'The Road To Launch', 'What happened, and what comes next', 'whynow', ['When does Parity launch?'])]),
 ('Get Started', [
    ('join', 'mail', 'Your Invitation', 'What you get, and where to join', 'week', ['How do I join Parity?', 'Can I talk to someone first?']),
    ('start', 'steps', '3 Simple Steps', 'From your account to your first deposit', 'week', ['How much do I need to start?', "I've never bought crypto. Can I still join?"]),
    ('twofa', 'shield', 'Secure With 2FA', 'A second lock on your account', 'twofa', ['How is my account protected?', 'I already have an account. Where do I log in?']),
    ('fund', 'wallet', 'Make A Deposit', 'A real one, tap by tap', 'deposit', ['How do deposits and withdrawals work?', 'What are the minimum deposit and withdrawal amounts?']),
    ('proof', 'receipt', 'Proof Of Payment', 'So your deposit gets credited', 'proof', ['When will my deposit show, and when does it start trading?']),
    ('terms', 'file', 'The Terms', 'Fees, minimums and withdrawals', 'week', ['What are the minimum deposit and withdrawal amounts?', 'Are returns guaranteed?']),
    ('timing', 'calendar', 'Timing', 'When a deposit starts trading', 'timing', ['When will my deposit show, and when does it start trading?'])]),
 ('For Builders', [
    ('plan', 'net', 'Compensation Plan', '3 levels, plain and simple', 'plan', ['Do I have to recruit anyone?']),
    ('eligible', 'coins', 'Who Earns Commissions', 'The one thing you need first', 'plan', ['Do I earn commissions just by sharing my link?']),
    ('lead', 'users', 'Build Your Team Of 10', 'Leadership, step by step', 'lead', ['Do I have to recruit anyone?']),
    ('invite', 'plane', 'Invite, Never Chase', 'The exact words to send', 'invite', ['Do I earn commissions just by sharing my link?'])]),
 ('Videos And Answers', [
    ('watch', 'play', 'All Videos', 'In the order to watch them', 'predict', []),
    ('answers', 'help', 'Quick Answers', 'Search, or choose a topic', 'luck', [])]),
]
TOPICS = [(g, t) for g, ts in GROUPS for t in ts]
# lines that open a page of their own instead of a topic: last in their group, in the menu, on Welcome and in Find (MTG, 30 Dec 2026: "add the Team Room to the menu").
# They have no tick and are not counted. group -> [(folder under the main page, icon, title, one line, the short line in the menu, more words people may search for)]
DOORS = {'For Builders': [('team-room/', 'door', 'The Team Room', 'Your first 7 days, and every message to copy', 'Your first 7 days', 'members messages whatsapp 10 names list follow up live calls')]}


# the marks on MTG's own buttons at the foot of the menu (never in a client copy)
SOCIAL = '''<symbol id="i-tiktok" viewBox="0 0 24 24" fill="currentColor"><path d="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"/></symbol><symbol id="i-youtube" viewBox="0 0 24 24" fill="currentColor"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></symbol><symbol id="i-telegram" viewBox="0 0 24 24" fill="currentColor"><path d="M21.6 3.4 2.9 10.6c-1.3.5-1.3 1.2-.2 1.6l4.8 1.5 1.8 5.6c.2.6.4.8.9.8.4 0 .6-.2.9-.5l2.3-2.2 4.8 3.5c.9.5 1.5.2 1.7-.8l3.1-14.7c.3-1.3-.5-1.9-1.4-1.5ZM9.8 14.4l-.4 4 -1.4-4.6 10.1-6.4-8.3 7Z"/></symbol>'''


# the same line, short enough for the menu (one line at 360px)
SHORT = {'how': 'Two prices, one gap', 'who': 'Meet the founder and CEO', 'road': 'What comes next', 'join': 'What you get', 'start': 'From account to deposit', 'twofa': 'Lock your account',
         'proof': 'Get your deposit credited', 'terms': 'Fees and withdrawals', 'timing': 'When trading starts', 'eligible': 'What you need first'}


# MTG's own dashboard speaks as him (30 Dec 2026; build.say): the lines and the questions that differ from the client copies'
LINE_MINE = {'fund': 'My own $1,000 deposit', 'join': 'What you get when you join me', 'lead': 'My seven steps to find your 10'}
ASK_MINE = {'how': ['What are Polymarket and Kalshi?'], 'plan': ['Do you earn something if I join?']}


def groups(B):
    if not B.MINE: return GROUPS
    return [(g, [(k, i, t, LINE_MINE.get(k, l), v, q + ASK_MINE.get(k, [])) for k, i, t, l, v, q in ts]) for g, ts in GROUPS]


def shared():
    """the parts of the app's script the dashboard uses as they are: what was watched, the two prices of The Gap, the search in the answers, the clock"""
    s = open(os.path.join(HERE, 'app.js'), encoding='utf-8').read()
    a, b = s.index('  /* ------------------------------------------------------------ watched, and'), s.index('  /* ------------------------------------------------------------ installing')
    return s[a:b]


def page(B, W, home='/parity/', own=True):
    """home: the address of the main page (a client copy's own); own=False leaves out the links only MTG has (the app, the downloads)"""
    import app as A, dash as D, sections as SEC
    say1, GR = B.say, groups(B)                                # his words or the copies'; and the menu that goes with them
    TP = [(g, t) for g, ts in GR for t in ts]
    esc, ic, a, V = B.esc, B.ic, B.a, B.VIDEOS
    app = A.page(B, W)                                          # the app's screens are the source
    X = B.page.X
    R, L, NT, WA = X['R'], X['L'], X['NT'], X['W']
    body = app.split('<main id="main" tabindex="-1">', 1)[1].split('</main>', 1)[0]
    scr = {re.search(r'id="s-([a-z]+)"', p).group(1): p for p in re.split(r'\n(?=<section class="scr)', body.strip())}
    inner = lambda k: re.sub(r'<ul class="rows nx">.*?</ul>', '', re.sub(r'^<section class="scr[^>]*>|</section>\s*$', '', scr[k]), flags=re.S)
    full = SEC.build(B, X)
    sec = lambda k: A.one(full, rf'<section class="sec[^"]*" id="{k}".*?</section>', 'section #' + k)
    join = f'<a class="cta" {R}>Join Parity Now{NT} {ic("arrow", "go")}</a>'
    faq = dict(B.FAQ)

    def cover(k):
        pat = V[k]['cover'] if 'cover' in V[k] else B.COVER if k == 'explainer' else '/parity/img/' + W.ART[k]['cover'] + '-{}.webp'
        return ' '.join([f'src="{a(pat.format(640))}"', f'srcset="{a(pat.format(640))} 640w, {a(pat.format(1280))} 1280w"', 'sizes="(max-width:820px) 90vw, 760px"'])
    def lap(k):
        """a video in the big laptop; a vertical one opens the pop-up's phone"""
        return (f'<div class="big1"><div class="pl pl-h"><div class="pl-dev"><div class="pl-bar"><span class="pl-l"><span class="pl-tx">{esc(V[k]["bar"])}</span></span><i class="pl-cam" aria-hidden="true"></i>'
                f'<span class="pl-r"><span class="pl-tx">{V[k]["d"]}</span></span></div><div class="pl-scr"><img {cover(k)} width="1280" height="720" loading="lazy" decoding="async" alt="">'
                f'<button type="button" class="vplay pulse" data-play="{k}" aria-label="{esc("Play: " + V[k]["t"] + " (" + V[k]["d"] + ")")}"><span class="pbtn">{ic("pf")}</span></button></div></div><i class="pl-deck" aria-hidden="true"><i></i></i></div></div>')
    def moments(k):
        """the moments of a tutorial, each one starts the video there; a client's cut has other times, so not there"""
        if not own or not V[k]['moments']: return ''
        rows = ''.join(f'<li><button type="button" data-play="{k}" data-at="{s}"><b>{s // 60}:{s % 60:02d}</b><span>{esc(t)}</span></button></li>' for s, t in V[k]['moments'] if s)
        return f'<div class="mom"><h3>Jump To A Moment</h3><ol>{rows}</ol></div>'
    def head(t, sub=''): return f'<header class="hd"><h2>{t}</h2>' + (f'<p class="sub">{sub}</p>' if sub else '') + '</header>'
    wrap = lambda c, h: f'<div class="sec {c}">{h}</div>'
    tiles = (f'<div class="tiles"><p class="tile tl-min"><span class="tk2">Minimum To Start</span><b>{B.MIN}</b></p><p class="tile tl-rise"><span class="tk2">Expected To Rise</span><b>{B.RISE_PILL}</b></p>'
             f'<p class="tile tl-free"><span class="tk2">Free Account</span><b>{say1("I'll Help You", "MTG Helps You")}</b></p></div>')

    # ------------------------------------------------------------------ the screens
    S = {}
    S['what'] = wrap('s-te', head('What Is Parity?', esc(faq['What is Parity Arbitrage?'])) + f'<div class="big1">{B.hero_video().replace("loading=" + chr(34) + "eager" + chr(34) + " fetchpriority=" + chr(34) + "high" + chr(34), "loading=" + chr(34) + "lazy" + chr(34))}</div>' + tiles)
    S['how'] = inner('gap')
    S['diff'] = inner('diff')
    now = sec('now')
    who = A.one(now, r'<div class="who rv" id="who">.*?\n </div>', 'the founder')
    road = A.one(now, r'<h3 class="tlh rv">.*?(?=\n</section>)', 'the road to launch')
    S['now'] = A.swap(A.swap(now, who, ''), road, '')
    S['who'] = wrap('s-go', who)
    S['road'] = wrap('s-go', head('The Road To Launch', say1("Parity is in pre-launch today. Here's where it started, and where it goes next.", 'Parity is in pre-launch today. Here is what already happened, and what comes next.')) + road.split('</h3>', 1)[1])
    S['join'] = sec('join')
    start = sec('start')
    S['start'] = A.swap(start, A.one(start, r'<div class="terms rv" id="terms">.*?</p></div>', 'the terms'), '').replace('<li class="rv', '<li class="now rv')
    S['twofa'] = wrap('s-go', head('Secure Your Account With 2FA', say1("Think of it as a second lock on your door: even with your password, nobody gets in without your phone. It takes a few minutes with Google Authenticator, and I'll show you every tap.", 'Two-factor authentication is a second lock: even with your password, nobody gets in without your phone. It takes a few minutes with Google Authenticator.')) + lap('twofa') + moments('twofa'))
    S['fund'] = wrap('s-go', head('Make Your First Deposit', say1("I filmed my own first deposit, so that you can follow it tap by tap. In your Parity dashboard, tap <b>Funds</b>. You send USDT or USDC, two digital dollars (1 USDT is worth about $1). ERC20 and BEP20 are the two roads they can travel on: choose the same one on both sides, every time. There's no deposit fee.", 'In your Parity dashboard, tap <b>Funds</b>: USDT or USDC on ERC20 or BEP20, no deposit fee.') + f' {B.MIN} is today\'s minimum, expected to rise to <b>{B.RISE}</b>. Already funded? Add more from <b>{B.ADD_MIN}</b>.')
                     + lap('deposit') + moments('deposit'))
    steps = '<ol class="psteps">' + ''.join(f'<li><span class="pn" aria-hidden="true">{l}</span><p>{B.rich(t)}</p></li>' for l, t in zip('abc', B.PROOF_STEPS)) + '</ol>'
    S['proof'] = wrap('s-go', head('Submit Your Proof Of Payment', say1('When you hand in a suitcase at the airport, you get a slip with a number, so that everyone knows which one is yours. Your deposit has a number like that too: the <b>Transaction hash</b>. ', '') + f'{esc(B.PROOF_LEAD)} Under <b>Funds</b> in your Parity dashboard:') + steps
                      + f'<div class="pns"><p class="pnote">{ic("hash")}<span>{B.rich(B.PROOF_HASH)}</span></p><p class="pnote">{ic("shield")}<span>{esc(B.PROOF_KEEP)}</span></p></div>' + lap('proof'))
    S['terms'] = inner('terms').replace(f'<div class="mid">{join}</div>', '')
    S['timing'] = inner('timing')
    plan = inner('plan')
    elig = A.one(plan, r'<div class="elig rv" id="eligible">.*?\n </div>', 'who earns commissions')
    S['plan'] = A.swap(plan, elig, '')
    S['eligible'] = wrap('s-te', elig)
    room = f'<p class="ldt"><a href="{home}team-room/">{ic("users")}<span><b>Open The Team Room</b>Every message written out, ready to copy, and your first 7 days</span>{ic("arrow", "go")}</a></p>'
    S['lead'] = sec('lead').replace('href="/parity/team-room/"', f'href="{home}team-room/"')
    S['invite'] = wrap('s-go', head('Invite People. <span class="g">Never Chase Them.</span>', say1("Invite people to your business the way you'd invite them to your birthday. I'll give you the exact words, from the first message to a kind no, in six simple steps.", 'Invite people to your business the way you invite them to your birthday: the exact words, from the first message to a kind no, in six simple steps.')) + lap('invite') + moments('invite') + room)
    S['watch'] = A.swap(inner('watch'), 'id="h-watch">Watch</h2>', 'id="h-watch">All Videos</h2>')
    S['answers'] = A.swap(inner('answers'), 'id="h-answers">Answers</h2>', 'id="h-answers">Quick Answers</h2>')
    assert set(S) == {t[0] for _, t in TP}, 'every topic has its screen'
    # the app's own words, said for a dashboard
    say = lambda h: (h.replace('his photo is in this app', 'his photo is on this page').replace('shows it in this app', 'shows it on this page')
                     .replace('Tap Log In at the top of this app', 'Tap Log In at the top of this page'))
    if B.MINE: say = lambda h: h.replace('at the top of this app', 'at the top of this page').replace('in this app', 'in this dashboard').replace('on this page', 'in this dashboard').replace('this app', 'this dashboard').replace('so this page is', 'so this dashboard is')
    S = {k: say(v) for k, v in S.items()}
    qs = {q: say(h) for q, h in X['faq'].items()}

    n, screens = len(TP), ''
    for i, (g, (k, icon, t, line, vid, ask)) in enumerate(TP):
        rel = f'<div class="sec s-te rel"><h3 class="relh">Quick Answers On This</h3>{"".join(qs[q] for q in ask)}</div>' if ask else ''
        def card(j, cls, word):
            if not 0 <= j < n: return f'<a class="pn1 {cls}" href="#/home"><span><small>{word}</small><b>{"Welcome" if j < 0 else "Back To Welcome"}</b></span>{ic("arrow")}</a>'
            return f'<a class="pn1 {cls}" href="#/{TP[j][1][0]}"><span><small>{word}</small><b>{esc(TP[j][1][2])}</b></span>{ic("arrow")}</a>'
        screens += (f'\n<section class="scr deep{" wv" if k == "watch" else ""}" id="s-{k}" data-title="{esc(t)}" data-group="{esc(g)}" aria-label="{esc(t)}">{S[k]}{rel}'
                    f'<nav class="pager" aria-label="Topics before and after this one">{card(i - 1, "pv1", "Previous")}{card(i + 1, "nx1", "Next" if i < n - 1 else "All Done")}</nav></section>')

    clock = A.one(scr['home'], r'<a class="cutc".*?</a>', 'the deposit clock')
    grid = ''.join(f'<h2 class="gh2">{esc(g)}</h2><ul class="cards">' + ''.join(
        f'<li><a href="#/{k}" data-c="{k}"><span class="ci1">{ic(i)}</span><span class="ct"><b>{esc(t)}</b><small>{esc(l)}</small></span><span class="tkd">{ic("check")}<span class="sr">Read</span></span></a></li>' for k, i, t, l, _, _ in ts) + ''.join(
        f'<li class="dr"><a href="{home}{u}"><span class="ci1">{ic(i)}</span><span class="ct"><b>{esc(t)}</b><small>{esc(l)}</small></span>{ic("chev", "rt")}</a></li>' for u, i, t, l, _, _ in DOORS.get(g, [])) + '</ul>' for g, ts in GR)
    pic = lambda k: a('/parity/img/' + W.THUMBS[k])
    f0 = TP[0][1]
    mine = (f'<li><a href="/parity/downloads/"><span class="ri">{ic("download")}</span><span><b>Downloads</b>Every video, to keep or share</span>{ic("chev", "rt")}</a></li>'
            f'<li><a href="/parity/app/"><span class="ri">{ic("i-app")}</span><span><b>Get The App</b>Free, and no app store needed</span>{ic("chev", "rt")}</a></li>'.replace('i-i-app', 'i-phone') if own else '')
    welcome = f'''<section class="scr" id="s-home" data-title="Welcome" data-group="" aria-labelledby="h-home">
<header class="wel"><p class="wk1"><span id="greet">Welcome</span>, And Welcome To</p><h1 id="h-home">Your Parity <span class="g">Dashboard</span></h1>
<p class="wl">{say1("I put everything about Parity in one place, one topic at a time. Start at the top and I'll walk you through it, or go straight to what you need.", "Everything about Parity Arbitrage, one topic at a time. Start at the top, or go straight to what you need.")}</p>
<p class="wj">{join}</p></header>
<a class="nxt" id="nxt" href="#/{f0[0]}"><span class="th" aria-hidden="true"><img id="nx-i" src="{pic(f0[4])}" width="400" height="225" decoding="async" alt=""></span>
<span class="nxw"><small id="nx-k">Start Here</small><b id="nx-t">{esc(f0[2])}</b><span id="nx-l">{esc(f0[3])}</span><em>Open {ic("arrow")}</em></span></a>
<div class="prog"><p><b id="rn">0</b> of {n} topics read<button type="button" class="vreset" id="rreset" hidden>Start over</button></p><span class="pb" aria-hidden="true"><i id="rbar"></i></span></div>
{tiles}
{grid}
{clock}
<ul class="rows">
<li><a {WA}>{B.wav(46)}<span><b>{B.say("Chat With Me", "Chat With MTG")}</b>A real person, on WhatsApp</span>{ic("chev", "rt")}</a></li>
<li><a {L}><span class="ri">{ic("login")}</span><span><b>Log In To Parity</b>Opens your account on parity.club{NT}</span>{ic("chev", "rt")}</a></li>
{mine}
<li><a href="{home}"><span class="ri">{ic("home")}</span><span><b>The Main Page</b>The whole story, from top to bottom</span>{ic("chev", "rt")}</a></li>
</ul>
</section>'''

    # ------------------------------------------------------------------ the menu
    item = lambda k, i, t, l: f'<li><a href="#/{k}" data-t="{k}"><span class="mi" aria-hidden="true">{ic(i)}</span><span class="mt"><b>{esc(t)}</b><small>{esc(SHORT.get(k, l))}</small></span>{ic("check", "rd") if k != "home" else ""}</a></li>'
    door = lambda u, i, t, _, l, __: f'<li class="dr"><a href="{home}{u}"><span class="mi" aria-hidden="true">{ic(i)}</span><span class="mt"><b>{esc(t)}</b><small>{esc(l)}</small></span>{ic("chev", "go1")}</a></li>'
    menu = f'<ul class="mg0">{item("home", "dash", "Welcome", "Everything in one place")}</ul>' + ''.join(
        f'<div class="mg"><button type="button" class="mgh" aria-expanded="true" aria-controls="mg{j}"><span>{esc(g)}</span>{ic("chev")}</button><ul id="mg{j}">{"".join(item(*t[:4]) for t in ts)}{"".join(door(*x) for x in DOORS.get(g, []))}</ul></div>' for j, (g, ts) in enumerate(GR))
    EXT = 'target="_blank" rel="noopener"'
    # the coloured buttons at the foot of the menu (MTG, 29 Dec 2026, on his Bellver dashboard: "it has the beautiful buttons at the bottom")
    sk = [f'<a class="k-lg" {L}>{ic("login")}<span>Log In</span>{NT}</a>', f'<a class="k-wa" {WA}>{B.wav(28)}<span>{B.say("WhatsApp", "WhatsApp MTG")}</span></a>']
    if own:
        sk += [f'<a class="k-tg" href="https://t.me/mtgtribe" {EXT}>{ic("telegram")}<span>My Telegram</span>{NT}</a>', f'<a class="k-mp" href="{home}">{ic("home")}<span>Main Page</span></a>',
               f'<a class="k-tt" href="https://www.tiktok.com/@musathegiant" {EXT}>{ic("tiktok")}<span>TikTok</span>{NT}</a>', f'<a class="k-yt" href="https://www.youtube.com/@mtgtribe" {EXT}>{ic("youtube")}<span>YouTube</span>{NT}</a>']
    else: sk += [f'<a class="k-mp" href="{home}">{ic("home")}<span>Main Page</span></a>', f'<a class="k-vd" href="#/watch">{ic("play")}<span>All Videos</span></a>']
    side = f'''<aside class="side" id="side" aria-label="Dashboard menu">
<div class="sb"><a class="brand" href="{home}" aria-label="Parity Arbitrage, the main page">{B.mark()}<span class="bw"><span class="bn">Parity</span><small>Dashboard by MTG 👑</small></span></a></div>
<div class="sscr" id="sscr">
<form class="sfind" role="search" action="#/answers"><label class="sr" for="fq">Find a topic or an answer</label><button type="button" class="fic" id="fic" aria-label="Find a topic or an answer">{ic("search")}</button><input type="search" id="fq" placeholder="Find a topic or answer" autocomplete="off" enterkeyhint="search"><kbd aria-hidden="true">/</kbd></form>
<div class="fres" id="res" hidden><p class="rc" id="rc" aria-live="polite"></p><ul id="rl"></ul></div>
<nav class="topics" id="topics" aria-label="Topics">{menu}</nav>
</div>
<div class="sfoot"><a class="cta" {R} aria-label="Join Parity Now: opens Parity's sign-up page in a new tab">{ic("userplus", "uj")}<span>Join Parity Now</span></a>
<div class="sl2">{"".join(sk)}</div></div>
</aside>
<button type="button" class="hnd" id="hnd" aria-controls="side" aria-expanded="false" aria-label="Open the menu">{ic("back")}</button>
<div class="shade" id="shade"></div>'''
    dock = (f'<nav class="dock" aria-label="Quick links"><a href="{home}">{ic("home")}<span>Main Page</span></a><button type="button" id="dmenu" aria-controls="side" aria-expanded="false">{ic("dash")}<span>Topics</span></button>'
            f'<a class="go" {R} aria-label="Join Parity: opens Parity\'s sign-up page in a new tab"><span class="disc">{ic("userplus")}</span><span>Join</span></a>'
            f'<a href="#/watch" data-k="watch">{ic("play")}<span>Videos</span></a><a href="#/answers" data-k="answers">{ic("help")}<span>Answers</span></a></nav>')

    data = {'order': [k for s in D.SECTIONS for k in s['keys']], 'card': {}, 'topics': [[t[0], t[2], t[3], pic(t[4])] for _, t in TP],
            'doors': [[home + x[0], x[2], x[3], x[5], g] for g, xs in DOORS.items() for x in xs]}
    old = json.loads(re.search(r'window\.PAPP=(\{.*?\})</script>', app, flags=re.S).group(1)); data['card'] = old['card']
    mtgv = re.search(r'window\.MTGV=.*?(?=window\.PAPP=)', app, flags=re.S).group(0)
    read = lambda f: open(os.path.join(HERE, f), encoding='utf-8').read()
    css = B.mincss(read('parity.css') + read('sections.css')) + B.mincss(A.scoped(D.CSS)) + B.mincss(read('app.css') + (read('mine.css') if B.MINE else '') + read('board.css'))
    js = read('board.js'); assert '/*SHARED*/' in js
    js = B.minjs(js.replace('/*SHARED*/', shared()))
    # the main page's globe (MTG loves it): top right, turning on Welcome, still behind a topic
    sky = re.sub(r"    if \(W >= 980\) G = .*?\n    else G = .*?\n", "    G = W >= 1024 ? { x: W - Math.max(210, (W - 308) * .17), y: 250, r: 215 } : { x: W * .9, y: 190, r: Math.min(W * .42, 210) };\n", read('sky.js'))
    sky = sky.replace("d.getElementById('top')", "d.getElementById('s-home')"); assert 'W - 308' in sky and "'s-home'" in sky, 'sky.js changed'
    sky = B.minjs(sky)
    font = a('/prenet/fonts/manrope-latin.woff2')
    og = B.SITE + a('/parity/img/og-parity-dashboard.jpg')
    sprite = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' + ''.join(
        f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>'
        for k, v in {**A.EXTRA, **ICONS}.items()) + (SOCIAL if own else '') + '</defs></svg>'
    out = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(TITLE)}</title>
<meta name="description" content="{esc(DESC)}">
<meta name="robots" content="noindex,follow">
<meta name="author" content="MTG">
<meta name="theme-color" content="#071821">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="website"><meta property="og:site_name" content="MTG TRIBE">
<meta property="og:title" content="The Parity Dashboard: Every Topic, In Order"><meta property="og:description" content="{esc(DESC)}">
<meta property="og:url" content="{B.SITE}{PATH}">
<meta property="og:image" content="{og}"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="The Parity Arbitrage dashboard: every topic on the left, one topic at a time. mtgtribe.com/parity/dashboard">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{og}">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png?v=2">
<link rel="apple-touch-icon" href="/parity/img/app-apple-180.png">
<link rel="preload" href="{font}" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://media.mtgtribe.com">
<style>{B.PLAYER_CSS}</style>
<script>(function(h){{if(location.protocol==='http:'&&location.hostname==='mtgtribe.com')location.replace('https:'+location.href.slice(5));h.classList.add('app','bd');try{{if(localStorage.getItem('parity-dash-menu')==='rail')h.classList.add('rail')}}catch(e){{}}if(!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches))h.classList.add('js')}})(document.documentElement);</script>
<style>@font-face{{font-family:Manrope;font-style:normal;font-weight:200 800;font-display:swap;src:url({font}) format('woff2')}}{css}</style>
</head>
<body>
<a class="skip" href="#main">Skip to the topic</a>
<div class="sky" aria-hidden="true"><canvas></canvas></div>
{B.SPRITE}{sprite}
{side}
<div class="work" id="work">
<div class="appbar" id="appbar"><header class="top">
 <button type="button" class="mb1" id="mb" aria-controls="side" aria-expanded="false" aria-label="Open the topics menu">{ic("dash")}</button>
 <a class="brand" href="{home}" aria-label="Parity Arbitrage, the main page">{B.mark()}<span class="bn">Parity</span></a>
 <p class="crumb"><a href="#/home">Dashboard</a><span id="cg"></span><b id="ct">Welcome</b></p>
 <div class="tr"><span class="inv">{B.face(40)}<span class="it">Invited By </span><b>MTG</b></span><a class="login" {L}>{ic("login")}<span>Log In</span>{NT}</a></div>
</header></div>
<main id="main" tabindex="-1">
<nav class="stepper" id="stepper" aria-label="Move between topics"><span class="chip" id="chip"></span><span class="arrows"><a id="prev" href="#/home" aria-label="Previous topic">{ic("back")}</a><span class="cn" id="cn"></span><a id="next" href="#/what" aria-label="Next topic">{ic("back")}</a></span></nav>
{welcome}{screens}
</main>
<footer class="foot"><p>{say1("This is my own dashboard as an independent", "MTG's own dashboard as an independent")} Parity member, not Parity's official website (parity.club). Invited by someone else? Please use their link. Trading and arbitrage involve risk, including loss of capital, and returns are not guaranteed. What you read and watch here is remembered in your own browser only. <a href="{B.PRIVACY}" target="_blank" rel="noopener">Privacy Policy</a></p><p class="mtg">MTG 👑 | Your Digital Architect</p></footer>
</div>
{dock}
<div class="tip" id="tip" aria-hidden="true"></div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<div class="sheet player" id="player" role="dialog" aria-modal="true" aria-label="Video player" hidden><div class="sheet-in"><div class="pl pl-h" id="pl-pop"><div class="pl-dev">{B.bar('', '')}<div class="pl-scr"></div></div><i class="pl-deck" aria-hidden="true"><i></i></i></div></div></div>
<script>{mtgv}window.PAPP={json.dumps(data, separators=(',', ':'))}</script>
<script>{js}</script>
<script>{sky}</script>
<script src="{a('/assets/tribe/mtg-player.js')}" defer></script>
<script src="{a('/assets/video-return.js')}" defer></script>
<script src="{a('/assets/updown.js')}" defer></script>
<script>{B.UD_JS}</script>
</body>
</html>
'''
    keys = {t[0] for _, t in TP} | {'home'}
    lost = {k for k in re.findall(r'href="#/([a-z]+)"', out) if k not in keys}
    assert not lost, 'links to screens the dashboard does not have: ' + repr(lost)
    dead = {h for h in re.findall(r'href="#([^"/]+)"', out) if f'id="{h}"' not in out}
    assert not dead, 'links to parts the dashboard does not have: ' + repr(dead)
    bare = [x[:120] for x in re.findall(r'<a\b[^>]*href="https://wa\.me/[^>]*>.*?</a>', out, flags=re.S) if 'class="wav"' not in x]
    assert not bare, 'a WhatsApp link without the photo in the dashboard: ' + repr(bare)
    for c in ('\u2014', '\u2013'): assert c not in out, 'em or en dash in the dashboard'
    assert 'in this app' not in out and 'of this app' not in out, 'the dashboard calls itself an app'
    ids = re.findall(r'\bid="([^"]+)"', out); dup = sorted({i for i in ids if ids.count(i) > 1})
    assert not dup, 'the same id twice in the dashboard: ' + repr(dup)
    return out


def write(B, W):
    out = page(B, W)
    d = os.path.join(B.REPO, 'parity', SLUG); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(out)
    print(f'parity/{SLUG}/index.html {len(out) // 1024} KB, {len(TOPICS)} topics')
