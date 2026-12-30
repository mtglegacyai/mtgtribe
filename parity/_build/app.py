"""The Parity app, mtgtribe.com/parity/app/ (MTG, 24 Dec 2026: "Yes, start with the website app"): the Parity website as an app people keep on their
home screen, no app store. build.py runs this after the page, so every word, number, question and video comes from the website and the two always match.

What it is: one page of screens. The bottom bar holds Home, Watch, Join, Steps and Answers; Home opens six more (The Gap, Not Crypto Trading, Why Now,
The Terms, Timing, For Builders). The phone's Back button and a swipe back work, because every screen has its own address (#/timing).
- Home is the visitor's own path: a dial with five parts (watch, join, 2FA, funds, proof of payment), always showing the next step.
- The Gap lets them move two prices and watch the tower (the gap, before costs). An example to play with, never real prices, never earnings.
- What they watched and ticked stays on their phone (localStorage), nothing is sent anywhere.
- sw.js (served from /parity/app/, so it only ever looks after the app, never the website's own pages) keeps the app's words and pictures on the phone:
  it opens on a weak connection and offline. Videos always need internet, and the app says so.
MTG's rules hold here too: one gold Join button (.cta), a face on every WhatsApp link, the independent member line, no returns, no income talk, no dashes.
Not in the client copies (copykit.py takes the links to it out). Look: app.css. Behaviour: app.js. Service worker: app-sw.js."""
import hashlib, json, os, re, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = '/parity/app/'
WA_TEXT = "Hi MTG, I'm in your Parity app and I have a question."
NAME, SHORT_NAME = 'Parity Arbitrage with MTG', 'Parity MTG'         # on the phone it never passes for Parity's own app
DESC = "Parity Arbitrage explained, step by step, in an app for your home screen: the gap, the videos, the steps and quick answers."

EXTRA = {   # icons the website does not have (lucide, ISC licence)
 'search': '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
 'share': '<path d="M12 2v13"/><path d="m16 6-4-4-4 4"/><path d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8"/>',
 'phone': '<rect width="14" height="20" x="5" y="2" rx="3"/><path d="M12 7v7"/><path d="m9 11.5 3 3 3-3"/>',
 'back': '<path d="m15 18-6-6 6-6"/>',
 'more': '<circle cx="12" cy="5" r="1.4" fill="currentColor"/><circle cx="12" cy="12" r="1.4" fill="currentColor"/><circle cx="12" cy="19" r="1.4" fill="currentColor"/>',
 'addbox': '<rect width="18" height="18" x="3" y="3" rx="4"/><path d="M8 12h8"/><path d="M12 8v8"/>',
 'wifi': '<path d="M12 20h.01"/><path d="M8.5 16.4a5 5 0 0 1 7 0"/><path d="M5 12.9a10 10 0 0 1 5.2-2.7"/><path d="M19 12.9a10 10 0 0 0-2-1.5"/><path d="M2 8.8a15 15 0 0 1 4.2-2.6"/><path d="M22 8.8a15 15 0 0 0-11.3-3.8"/><path d="m2 2 20 20"/>',
}

# the bottom bar, then the screens Home opens: (key, icon, the name in the bar on top, the name on Home's icon)
TABS = [('home', 'home', 'Home'), ('watch', 'play', 'Watch'), ('steps', 'steps', 'Steps'), ('answers', 'help', 'Answers')]
DEEP = [('gap', 'scale', 'The Gap', 'The Gap', 'te'), ('diff', 'zap', 'Not Crypto Trading', 'Not Crypto Trading', 'go'), ('now', 'rocket', 'Why Now', 'Why Now', 'go'),
        ('terms', 'file', 'The Terms', 'The Terms', 'te'), ('timing', 'calendar', 'Timing', 'Timing', 'te'), ('plan', 'net', 'For Builders', 'For Builders', 'go')]


def journey(B):
    """the five steps of the path: key, icon, title, one line on Home, the words on Steps, the video"""
    esc, say = B.esc, B.say
    return [
     ('learn', 'play', 'See How Parity Works', 'One event, two prices, one gap. It takes 2 minutes.',
      'Two platforms can price the same event differently. Watch how Parity looks for that gap.', 'explainer'),
     ('join', 'userplus', 'Create Your Free Account', say("You join by personal invitation, and my link is yours.", "Parity joins by personal invitation. MTG's link is yours."),
      say("You can only join Parity by personal invitation, and my link is yours. Creating your account is free and takes a few minutes. You don't have to fund it today: do that when you're ready.",
          "Parity joins by personal invitation. MTG's link is your invitation: create your free account in a few minutes, and fund it when you're ready."), None),
     ('twofa', 'shield', 'Turn On 2FA', 'A second lock for your account and your withdrawals.',
      say('A second lock on your door: even if someone learns your password, they still need the code from your phone. The video shows every tap, with Google Authenticator.',
          'Two-factor authentication protects your withdrawals. The video shows every tap, with Google Authenticator.'), 'twofa'),
     ('fund', 'wallet', 'Add Funds', f'{B.MIN} to start, in USDT or USDC. Follow ' + say('my', 'a') + ' real deposit, tap by tap.',
      say("In your dashboard, tap <b>Funds</b>. You send USDT or USDC, two digital dollars. ERC20 and BEP20 are the two roads they can travel on: choose the same one on both sides, every time. There's no deposit fee. ",
          "In your dashboard, tap <b>Funds</b>: USDT or USDC on ERC20 or BEP20, no deposit fee. ") + f"{B.MIN} is today's minimum, expected to rise to <b>{B.RISE}</b>. "
      f'Already funded? Add more from <b>{B.ADD_MIN}</b>.', 'deposit'),
     ('proof', 'receipt', 'Submit Your Proof Of Payment', 'So Parity can check your payment and credit your deposit.',
      f'{esc(B.PROOF_LEAD)} Under <b>Funds</b>, fill in <b>Amount sent / to send</b> and your <b>Transaction hash</b>, then tap <b>Submit payment for verification</b>.', 'proof'),
    ]


def one(s, rx, what):
    m = re.search(rx, s, flags=re.S)
    assert m, 'the app looks for ' + what + ' on the page and did not find it (sections.py changed?)'
    return m.group(0)


def swap(s, a, b, n=1):
    assert s.count(a) >= 1, 'the app looks for this on the page and did not find it: ' + a[:90]
    return s.replace(a, b, n)


def scoped(css, box='.wv', free=('.vreset', '.sr', '.wv', 'html', ':root', '.js', '.scrl')):
    """the video dashboard's styles, kept to the Watch screen: some of its names (.no, .th, .n) mean something else in the website's sections"""
    out, frames = [], 0
    for part in re.split(r'(?<=[{}])', re.sub(r'/\*.*?\*/', '', css, flags=re.S)):
        sel = part[:-1].strip()
        if part.endswith('{') and sel.startswith('@keyframes'): frames = 1
        elif part.endswith('}') and frames and not sel: frames = 0
        elif part.endswith('{') and sel and not sel.startswith('@') and not frames:
            part = ','.join(x if x.strip().startswith(free) else box + ' ' + x.strip() for x in sel.split(',')) + '{'
        out.append(part)
    return ''.join(out)


def page(B, W):
    import dash as D, sections as SEC
    X = B.page.X                                              # the parts build.page() made: the answers, the game card, the chart
    esc, ic, a = B.esc, B.ic, B.a
    V = B.VIDEOS
    R, L, NT, WALINK = X['R'], X['L'], X['NT'], X['W']
    pic = lambda k: a('/parity/img/' + W.THUMBS[k])
    def cover(k):
        pat = V[k]['cover'] if 'cover' in V[k] else B.COVER if k == 'explainer' else '/parity/img/' + W.ART[k]['cover'] + '-{}.webp'
        return a(pat.format(640))
    join = f'<a class="cta" {R}>Join Parity Now{NT} {ic("arrow", "go")}</a>'
    J = journey(B)

    # -------------------------------------------------------------- the website's own parts, screen by screen
    full = SEC.build(B, X)
    part = {k: one(full, rf'<section class="sec[^"]*" id="{k}".*?</section>', f'section #{k}') for k in ('how', 'diff', 'now', 'timing', 'plan')}
    terms = one(full, r'<div class="terms rv" id="terms">.*?</p></div>', 'the terms')

    # The Gap: the tower the visitor can move
    gap = part['how']
    gap = swap(gap, '<span>You Pay<b>96&cent;</b></span>', '<span>You Pay<b id="gx-p">96&cent;</b></span>')
    gap = swap(gap, '<span class="gp">The Gap<b>4&cent;</b></span>', '<span class="gp">The Gap<b id="gx-g">4&cent;</b></span>')
    def slide(i, side, plat, lo, hi, v):
        return (f'<div class="gs {i}"><label for="gx-{i}"><b>{side}</b> {plat}<output id="gx-{i}o" for="gx-{i}">{v}&cent;</output></label>'
                f'<div class="gr"><button type="button" data-step="{i},-1" aria-label="{side} one cent down">&minus;</button><input type="range" id="gx-{i}" min="{lo}" max="{hi}" value="{v}" step="1">'
                f'<button type="button" data-step="{i},1" aria-label="{side} one cent up">+</button></div></div>')
    gap = re.sub(r'<p class="note">.*?</p>',
                 lambda m: ('<div class="gx"><p class="gxt">Try It: Move The Two Prices</p>' + slide('y', 'YES', 'on Platform A', 35, 47, 41) + slide('n', 'NO', 'on Platform B', 49, 61, 55)
                            + '<p class="gxs" id="gx-s" aria-live="polite"></p><button type="button" class="vreset" id="gx-r">Back to Parity\'s example</button></div>'
                            '<p class="note">An example to play with, not real prices, and before costs. In Parity\'s own examples the gap is 3 or 4 cents. Gaps like this can close in milliseconds, '
                            'so every one is checked before Parity acts.</p>'), gap, 1, flags=re.S)
    assert 'id="gx-y"' in gap, 'the two prices did not reach The Gap'

    inapp = lambda s: (s.replace('his photo is on this page', 'his photo is in this app').replace('shows it on this page', 'shows it in this app')
                       .replace('Tap Log In at the top of this page', 'Tap Log In at the top of this app'))
    if B.MINE: inapp = lambda s: s.replace('on this page', 'in this app').replace('this page', 'this app')
    qs = {q: inapp(x) for q, x in X['faq'].items()}
    for q, x in qs.items(): assert 'this page' not in x, 'an answer talks about "this page" inside the app: ' + q

    # -------------------------------------------------------------- Home
    segs = ''.join(f'<circle class="sg" data-j="{k}" cx="110" cy="110" r="98" pathLength="100" style="--i:{i}"/>' for i, (k, *_) in enumerate(J))
    def panel(i, j):
        k, icon, t, line, _, vid = j
        if vid:
            mid = f'<button type="button" class="dc" data-play="{vid}" aria-label="{esc("Play: " + V[vid]["t"] + " (" + V[vid]["d"] + ")")}"><i>{ic("pf")}</i></button>'
            act = f'<button type="button" class="cta" data-play="{vid}">{"Watch It Now" if k == "learn" else "Watch How"}<span class="cd">{V[vid]["d"]}</span></button>'
        else:
            mid = f'<a class="dc dj" {R} aria-label="Join Parity: opens Parity\'s sign-up page in a new tab"><i>{ic(icon)}</i></a>'
            act = join
        return (f'<div class="jn{" on" if i == 0 else ""}" data-j="{k}">{mid}<p class="js1">Step {i + 1} of {len(J)}</p><h2 class="jt">{esc(t)}</h2><p class="jl">{esc(line)}</p>{act}'
                f'<button type="button" class="dn2" data-done="{k}">{ic("check")}I\'ve Done This</button></div>')
    allset = (f'<div class="jn" data-j="all"><span class="dc dj ok"><i>{ic("check")}</i></span><p class="js1">All {len(J)} steps done</p><h2 class="jt">You\'re All Set</h2>'
              f'<p class="jl">Next, see when your deposit is posted and when it starts trading.</p><a class="cta" href="#/timing">See The Timing {ic("arrow", "go")}</a>'
              f'<a class="dn2" href="#/steps">{ic("steps")}See My Steps</a></div>')
    grid = ''.join(f'<li><a href="#/{k}" class="{c}"><span class="ai">{ic(i)}</span><b>{esc(lb)}</b></a></li>' for k, i, _, lb, c in DEEP)
    clock = ('<svg class="pc" viewBox="0 0 120 120" aria-hidden="true" focusable="false"><circle cx="60" cy="60" r="56"/>'
             + ''.join(f'<path class="tk1" d="M60 11v{7 if i % 3 else 11}" transform="rotate({i * 30} 60 60)"/>' for i in range(12))
             + '<path class="cu" d="M60 6v15" transform="rotate(210 60 60)"/><path id="pc-h" class="hh" d="M60 62V34"/><path id="pc-m" class="hm" d="M60 63V20"/><circle class="hc" cx="60" cy="60" r="5"/></svg>')
    home = f'''<section class="scr on" id="s-home" data-title="Parity App" aria-labelledby="h-home">
<div class="stage" id="top">
 <h1 id="h-home"><span id="greet">Welcome</span><span class="sr">. The Parity Arbitrage app, with MTG</span></h1>
 <div class="dial"><svg viewBox="0 0 220 220" aria-hidden="true" focusable="false"><g transform="rotate(-90 110 110)"><g class="bg0">{segs.replace('class="sg"', 'class="s0"')}</g>{segs}</g></svg></div>
 {''.join(panel(i, j) for i, j in enumerate(J))}{allset}
</div>
<div class="tiles">
 <p class="tile tl-min"><span class="tk2">Minimum To Start</span><b>{B.MIN}</b></p>
 <p class="tile tl-rise"><span class="tk2">Expected To Rise</span><b>{B.RISE_PILL}</b></p>
 <p class="tile tl-free"><span class="tk2">Free Account</span><b>{B.say("I'll Help You", 'MTG Helps You')}</b></p>
</div>
<nav aria-label="Explore Parity"><h2 class="gh2">Explore</h2><ul class="grid">{grid}</ul></nav>
<a class="cutc" href="#/timing">{clock}<span class="cc"><span class="ck1">Next Deposit Cutoff</span><b id="cut-in">7 PM Panama Time</b><span id="cut-at">New deposits sent before 7 PM Panama time are generally posted the same day.</span></span>{ic("chev", "rt")}</a>
<ul class="rows">
 <li><a {WALINK}>{B.wav(46)}<span><b>{B.say("Chat With Me", "Chat With MTG")}</b>A real person, on WhatsApp</span>{ic("chev", "rt")}</a></li>
 <li data-install hidden><a href="#/install"><span class="ri">{ic("phone")}</span><span><b>Keep It On Your Home Screen</b>Free, and no app store needed</span>{ic("chev", "rt")}</a></li>
 <li><button type="button" id="share"><span class="ri">{ic("share")}</span><span><b>Share Parity With A Friend</b>Sends mtgtribe.com/parity</span>{ic("chev", "rt")}</button></li>
 <li><a {L}><span class="ri">{ic("login")}</span><span><b>Log In To Parity</b>Opens your account on parity.club{NT}</span>{ic("chev", "rt")}</a></li>
</ul>
<footer class="foot"><p>{B.say('This is my own app as an independent', "MTG's own app as an independent")} Parity member, not Parity's official app (parity.club). Invited by someone else? Please use their link. Trading and arbitrage involve risk, including loss of capital, and returns are not guaranteed. What you watch and tick here stays on your phone. <a href="/parity/">Full website</a> · <a href="{B.PRIVACY}" target="_blank" rel="noopener">Privacy Policy</a></p><p class="mtg">MTG 👑 | Your Digital Architect</p></footer>
</section>'''

    # -------------------------------------------------------------- Watch: the video dashboard's sections, one at a time
    order = [k for s in D.SECTIONS for k in s['keys']]
    status = f'<span class="wst n">Up Next</span><span class="wst w">{ic("check")}<b>Watched</b></span>'
    lists = ''
    for si, s in enumerate(D.SECTIONS):
        tut = s['c'] == 'tu'; lis = ''
        for n, k in enumerate(s['keys'], 1):
            title = W.CARD[k][0]
            step = f'<span class="stp">Step {n}<span class="sr">: </span></span>' if tut else ''
            lis += (f'<li class="vr" data-k="{k}"><span class="no" aria-hidden="true">{n}</span><span class="th" aria-hidden="true"><img src="{pic(k)}" width="400" height="225" loading="lazy" decoding="async" alt="">'
                    f'<i>{ic("pf")}</i></span><div class="vr-t"><h3>{step}<button type="button" data-play="{k}" aria-label="{esc("Play: " + title + " (" + V[k]["d"] + ")")}">{esc(title)}</button></h3>'
                    f'<span class="vr-l">{esc(D.short(B, k))}</span><div class="vm"><span class="du">{ic("pf")}{V[k]["d"]}</span>{status}</div></div></li>')
        lists += f'<div class="vs {s["c"]} wt1 wt1-{si}"><h2 class="sr">{esc(s["name"])}</h2><p class="wln">{esc(D.line(B, s))}</p><ol class="vl">{lis}</ol></div>'
    seg = ''.join(f'<input type="radio" name="wt" id="wt{i}" class="sr"{" checked" if i == 0 else ""}><label for="wt{i}">{s["tab"]}<small data-sn="{",".join(s["keys"])}">{len(s["keys"])}</small></label>' for i, s in enumerate(D.SECTIONS))
    first = order[0]
    watch = f'''<section class="scr wv" id="s-watch" data-title="Watch" aria-labelledby="h-watch">
<h2 class="big" id="h-watch">Watch</h2>
<div class="un" id="un"><div class="pl pl-h"><div class="pl-dev"><div class="pl-bar"><span class="pl-l"><span class="pl-tx" id="un-k">Start Here</span></span><i class="pl-cam" aria-hidden="true"></i><span class="pl-r"><span class="pl-tx" id="un-d">{V[first]["d"]}</span></span></div>
 <div class="pl-scr"><img id="un-i" src="{cover(first)}" width="1280" height="720" loading="lazy" decoding="async" alt=""><button type="button" class="vplay pulse" id="un-b" data-play="{first}" aria-label="{esc("Play: " + W.CARD[first][0])}"><span class="pbtn">{ic("pf")}</span></button></div></div><i class="pl-deck" aria-hidden="true"><i></i></i></div>
 <p class="un-t" id="un-t">{esc(W.CARD[first][0])}</p><p class="un-l" id="un-l">{esc(D.short(B, first))}</p></div>
<div class="seg" role="group" aria-label="Choose a list">{seg}{lists}</div>
<p class="wfoot"><span id="wcount"></span><button type="button" class="vreset" id="vreset" hidden>Start over</button></p>
</section>'''

    # -------------------------------------------------------------- Steps: the same path, every word, a tick each
    def srow(i, j):
        k, icon, t, _, words, vid = j
        act = (f'<button type="button" class="vcd sm" data-play="{vid}"><span class="th" aria-hidden="true"><img src="{pic(vid)}" width="400" height="225" loading="lazy" decoding="async" alt=""><i>{ic("pf")}</i></span>'
               f'<span class="vct"><span class="vck">{"Every Tap Shown" if vid != "explainer" else "Parity&#x27;s Own Video"}<em>{V[vid]["d"]}</em></span><b>{"Watch It Now" if k == "learn" else "Watch My Real Deposit" if k == "fund" else "Watch How"}</b></span></button>' if vid else '')
        return (f'<li data-j="{k}"><button type="button" class="n" data-done="{k}" aria-pressed="false" aria-label="{esc("Step " + str(i + 1) + " done: " + t)}"><span>{i + 1}</span>{ic("check")}</button>'
                f'<div><h3>{esc(t)}</h3><p>{words}</p>{act}</div>{join if k == "join" else ""}'
                f'<button type="button" class="dn2" data-done="{k}">{ic("check")}<span class="a">I\'ve Done This</span><span class="b">Done</span></button></li>')
    steps = f'''<section class="scr" id="s-steps" data-title="Your Steps" aria-labelledby="h-steps">
<h2 class="big" id="h-steps">Your Steps</h2>
<div class="prog"><p><b id="sn">0</b> of {len(J)} done</p><span class="pb" aria-hidden="true"><i id="sbar"></i></span></div>
<div class="sec s-go fl"><ol class="road">{"".join(srow(i, j) for i, j in enumerate(J))}</ol></div>
<ul class="rows">
 <li><a href="#/terms"><span class="ri">{ic("file")}</span><span><b>The Terms, Up Front</b>Fees, minimums, withdrawals, the hold</span>{ic("chev", "rt")}</a></li>
 <li><a href="#/timing"><span class="ri">{ic("calendar")}</span><span><b>When Does It Start Trading?</b>Posted, trades, results</span>{ic("chev", "rt")}</a></li>
 <li><a {WALINK}>{B.wav(46)}<span><b>Stuck On A Step?</b>{B.say("I'm one message away", 'MTG is one message away')}</span>{ic("chev", "rt")}</a></li>
</ul>
<p class="wfoot"><span>Ticks stay on this phone only.</span><button type="button" class="vreset" id="sreset" hidden>Start over</button></p>
</section>'''

    # -------------------------------------------------------------- Answers: search, or a topic
    chips = ''.join(f'<input type="radio" name="tq" id="tq{i}" class="sr"{" checked" if i == 0 else ""}><label for="tq{i}">{t}</label>' for i, (t, _, _) in enumerate(SEC.topics(B)))
    pans = ''.join(f'<div class="qp qp{i}">' + ''.join(qs[q] for q in l) + '</div>' for i, (_, _, l) in enumerate(SEC.topics(B)))
    answers = f'''<section class="scr" id="s-answers" data-title="Answers" aria-labelledby="h-answers">
<h2 class="big" id="h-answers">Answers</h2>
<form class="find" role="search" action="#/answers"><label class="sr" for="q">Search the answers</label>{ic("search")}<input type="search" id="q" placeholder="Try: withdraw, minimum, 2FA" autocomplete="off" enterkeyhint="search"><button type="button" id="qx" aria-label="Clear the search" hidden>{ic("x")}</button></form>
<p class="qn" id="qn" aria-live="polite"></p>
<div class="sec s-te fl"><fieldset class="faq" id="faq"><legend class="sr">Choose a topic</legend>{chips}{pans}</fieldset></div>
<div class="ask"><p>Can't find it?</p><a class="inl wa" id="askwa" {WALINK}>{B.wav(34)}<span>{B.say("Ask Me On WhatsApp", "Ask MTG On WhatsApp")}</span></a></div>
</section>'''

    # -------------------------------------------------------------- the screens Home opens
    def deep(k, title, body): return f'<section class="scr deep" id="s-{k}" data-title="{esc(title)}" aria-label="{esc(title)}">{body}</section>'
    names = {k: t for k, _, t, _, _ in DEEP}
    tb = (f'<div class="sec s-te"><header class="hd"><h2>The Terms, Up Front</h2><p class="sub">' + B.say("These are the rules I'd want to read before I put in a cent: what it costs, the minimums, and how withdrawals work.", 'What it costs, what the minimums are and how withdrawals work, before you start.') + '</p></header>'
          + re.sub(r'(<div class="terms rv" id="terms">)<p class="bhp">.*?</p>', r'\1', swap(terms, '<h3 class="tth">The Terms, Up Front</h3>', ''), flags=re.S) + f'<div class="mid">{join}</div></div>')
    more = lambda k, i, t, s: f'<ul class="rows nx"><li><a href="#/{k}"><span class="ri">{ic(i)}</span><span><b>{t}</b>{s}</span>{ic("chev", "rt")}</a></li></ul>'
    inst = f'''<div class="sec s-go inst"><header class="hd"><span class="ico">{B.mark("mk")}</span><h2>Keep It On Your Home Screen</h2><p class="sub">Free, no app store, and it updates by itself. It opens like any other app.</p></header>
 <p class="ok1" data-os="done" hidden>{ic("check")}<span><b>Already installed</b>You're using the app now.</span></p>
 <div class="mid" data-os="btn" hidden><button type="button" class="cta" id="inst">Install The App {ic("download", "go")}</button></div>
 <div class="os" data-os="ios"><h3>On An iPhone Or iPad</h3><ol class="is">
  <li><span class="ii">{ic("share")}</span><p><b>Tap Share</b>In Safari, the square with an arrow. On a newer iPhone it may sit behind the three dots.</p></li>
  <li><span class="ii">{ic("addbox")}</span><p><b>Tap Add To Home Screen</b>Scroll down the list a little to find it.</p></li>
  <li><span class="ii">{ic("check")}</span><p><b>Tap Add</b>Parity MTG is now on your home screen.</p></li></ol></div>
 <div class="os" data-os="and"><h3>On An Android Phone</h3><ol class="is">
  <li><span class="ii">{ic("more")}</span><p><b>Tap The Three Dots</b>In Chrome, at the top right.</p></li>
  <li><span class="ii">{ic("addbox")}</span><p><b>Tap Install App</b>On some phones it says Add To Home Screen.</p></li>
  <li><span class="ii">{ic("check")}</span><p><b>Tap Install</b>Parity MTG is now with your other apps.</p></li></ol></div>
 <p class="note">Opened this inside WhatsApp, Telegram, Facebook or Instagram? Open mtgtribe.com/parity/app in Safari or Chrome first.</p></div>'''
    screens = [home, watch, steps, answers,
               deep('gap', names['gap'], gap + more('diff', 'zap', 'Next: Not Crypto Trading', 'Guessing a price, or measuring a gap')),
               deep('diff', names['diff'], part['diff'] + more('now', 'rocket', 'Next: Why Now', 'The market and the founder')),
               deep('now', names['now'], part['now'] + more('terms', 'file', 'Next: The Terms', 'What it costs, up front')),
               deep('terms', names['terms'], tb + more('timing', 'calendar', 'Next: Timing', 'When a deposit starts trading')),
               deep('timing', names['timing'], part['timing'] + more('steps', 'steps', 'Back To Your Steps', 'Pick up where you left off')),
               deep('plan', names['plan'], part['plan']), deep('install', 'Install The App', inst)]
    body_s = '\n'.join(screens)
    if B.MINE: body_s = inapp(body_s)

    tab = lambda k, i, t: f'<a href="#/{k}" data-t="{k}"{" class=\"on\" aria-current=\"page\"" if k == "home" else ""}>{ic(i)}<span>{t}</span></a>'
    dock = (f'<nav class="dock" aria-label="App">{tab(*TABS[0])}{tab(*TABS[1])}<a class="go" {R} aria-label="Join Parity: opens Parity\'s sign-up page in a new tab"><span class="disc">{ic("userplus")}</span><span>Join</span></a>'
            f'{tab(*TABS[2])}{tab(*TABS[3])}</nav>')

    mtgv = {k: {'t': V[k]['t'], 'bar': V[k]['bar'], 'd': V[k]['d'], 'o': V[k]['o'], 's': B.med(V[k]['file']), 'h': B.med(V[k]['hd']),
                'p': a(B.poster(V[k])) if V[k]['o'] == 'v' else cover(k), **({'l': B.lite(V[k]['file'])} if B.lite(V[k]['file']) else {})} for k in order}
    data = {'order': order, 'card': {k: [W.CARD[k][0], V[k]['d'], D.short(B, k), cover(k)] for k in order}, 'steps': [j[0] for j in J], 'site': B.URL}

    read = lambda f: open(os.path.join(HERE, f), encoding='utf-8').read()
    css = B.mincss(read('parity.css') + read('sections.css')) + B.mincss(scoped(D.CSS)) + B.mincss(read('app.css') + (read('mine.css') if B.MINE else ''))
    # the website's own globe and orbits, here turning inside Home's dial
    sky = re.sub(r"    if \(W >= 980\) G = .*?\n    else G = .*?\n", "    var dl = d.querySelector('.dial'), b = dl && dl.offsetWidth ? dl.getBoundingClientRect() : 0;\n"
                 "    G = b ? { x: b.left + b.width / 2, y: b.top + (w.pageYOffset || 0) + b.height / 2, r: b.width * .56 } : { x: W / 2, y: H * .26, r: 130 };\n", read('sky.js'))
    assert "querySelector('.dial')" in sky, 'the globe did not move into the dial (sky.js changed?)'
    js, sky = B.minjs(read('app.js')), B.minjs(sky)
    ud = B.UD_JS.replace("d.querySelectorAll('.cta')", "d.querySelectorAll('.cta,.tile')"); assert ud != B.UD_JS      # Up and Down step aside for Home's three facts too
    font = a('/prenet/fonts/manrope-latin.woff2')
    og = B.SITE + a('/parity/img/og-parity-app.jpg')
    sprite = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' + ''.join(
        f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in EXTRA.items()) + '</defs></svg>'
    out = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>The Parity Arbitrage App, With MTG</title>
<meta name="description" content="{esc(DESC)}">
<meta name="robots" content="noindex,follow">
<meta name="author" content="MTG">
<meta name="theme-color" content="#071821">
<meta name="color-scheme" content="dark">
<link rel="manifest" href="/parity/manifest.webmanifest">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="{SHORT_NAME}">
<meta property="og:type" content="website"><meta property="og:site_name" content="MTG TRIBE">
<meta property="og:title" content="Parity Arbitrage Explained, In One App"><meta property="og:description" content="{esc(DESC)}">
<meta property="og:url" content="{B.SITE}{PATH}"><meta property="og:image" content="{og}"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="The Parity Arbitrage app with MTG on a phone. Free, no app store. mtgtribe.com/parity/app">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{og}">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png?v=2">
<link rel="apple-touch-icon" href="/parity/img/app-apple-180.png">
<link rel="preload" href="{font}" as="font" type="font/woff2" crossorigin>
<style>{B.PLAYER_CSS}</style>
<script>(function(h){{if(location.protocol==='http:'&&location.hostname==='mtgtribe.com')location.replace('https:'+location.href.slice(5));h.classList.add('app','at-home');if(!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches))h.classList.add('js')}})(document.documentElement);</script>
<style>@font-face{{font-family:Manrope;font-style:normal;font-weight:200 800;font-display:swap;src:url({font}) format('woff2')}}{css}</style>
</head>
<body>
<a class="skip" href="#main">Skip to the app</a>
<div class="sky" aria-hidden="true"><canvas></canvas></div>
{B.SPRITE}{sprite}
<div class="appbar" id="appbar"><header class="top">
 <a class="brand" href="#/home" aria-label="Parity Arbitrage, home">{B.mark()}<span class="bn">Parity</span><span class="bt">Arbitrage</span></a>
 <button type="button" class="bk1" id="back" aria-label="Back">{ic("back")}</button><p class="ttl" id="ttl"></p>
 <div class="tr"><span class="inv">{B.face(40)}<span class="it">Invited By </span><b>MTG</b></span><a class="login" {L}>{ic("login")}<span>Log In</span>{NT}</a></div>
</header></div>
<p class="offl" id="off" role="status" hidden>{ic("wifi")}<span>You're offline. Everything here still works, except the videos.</span></p>
<main id="main" tabindex="-1">
{body_s}
</main>
{dock}
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<div class="sheet player" id="player" role="dialog" aria-modal="true" aria-label="Video player" hidden><div class="sheet-in"><div class="pl pl-h" id="pl-pop"><div class="pl-dev">{B.bar('', '')}<div class="pl-scr"></div></div><i class="pl-deck" aria-hidden="true"><i></i></i></div></div></div>
<script>window.MTGV={json.dumps(mtgv, separators=(',', ':'))};{B.SLOW_JS}window.PAPP={json.dumps(data, separators=(',', ':'))}</script>
<script>{js}</script>
<script src="{a('/assets/tribe/mtg-player.js')}" defer></script>
<script>{sky}</script>
<script src="{a('/assets/video-return.js')}" defer></script>
<script src="{a('/assets/updown.js')}" defer></script>
<script>{ud}</script>
</body>
</html>
'''
    out = out.replace(esc(B.WA), 'https://wa.me/' + B.WA_NUM + '?text=' + esc(urllib.parse.quote(WA_TEXT)))
    bare = [x[:120] for x in re.findall(r'<a\b[^>]*href="https://wa\.me/[^>]*>.*?</a>', out, flags=re.S) if 'class="wav"' not in x]
    assert not bare, 'a WhatsApp link without the photo in the app: ' + repr(bare)
    for c in ('\u2014', '\u2013'): assert c not in out, 'em or en dash in the app'
    ids = re.findall(r'\bid="([^"]+)"', out); dup = sorted({i for i in ids if ids.count(i) > 1})
    assert not dup, 'the same id twice in the app: ' + repr(dup)
    return out


def manifest():
    icon = lambda f, s, p: {'src': '/parity/img/' + f, 'sizes': f'{s}x{s}', 'type': 'image/png', 'purpose': p}
    short = lambda n, u, i: {'name': n, 'url': PATH + '#/' + u, 'icons': [icon('app-192.png', 192, 'any')]}
    return {'name': NAME, 'short_name': SHORT_NAME, 'description': DESC, 'id': '/parity/', 'start_url': PATH, 'scope': '/parity/', 'display': 'standalone', 'orientation': 'portrait',
            'background_color': '#071821', 'theme_color': '#071821', 'lang': 'en', 'categories': ['education', 'finance'],
            'icons': [icon('app-192.png', 192, 'any'), icon('app-512.png', 512, 'any'), icon('app-maskable-512.png', 512, 'maskable')],
            'shortcuts': [short('Watch', 'watch', 0), short('Your Steps', 'steps', 0), short('Answers', 'answers', 0)]}


def write(B, W):
    out = page(B, W)
    d = os.path.join(B.REPO, 'parity', 'app'); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(out)
    json.dump(manifest(), open(os.path.join(B.REPO, 'parity', 'manifest.webmanifest'), 'w', encoding='utf-8'), indent=1)
    # what the phone keeps: the scripts, the font, the faces, the small pictures and the 640 covers (the big covers and the posters come as they are used)
    urls = [u for u in re.findall(r'(?:src|href)="(/[^"\s]+)"', out) + re.findall(r'"(/parity/img/[^"\s]+-640\.webp[^"\s]*)"', out)
            if re.match(r'/(assets|prenet/fonts|parity/img)/', u) and 'poster' not in u]
    keep = list(dict.fromkeys(urls))
    size = sum(os.path.getsize(os.path.join(B.REPO, u.split('?')[0].lstrip('/'))) for u in keep)
    sw = open(os.path.join(HERE, 'app-sw.js'), encoding='utf-8').read()
    v = hashlib.md5((out + sw + '|'.join(keep)).encode('utf-8')).hexdigest()[:10]
    sw = sw.replace('__V__', v).replace('__KEEP__', json.dumps(keep, separators=(',', ':')))
    open(os.path.join(d, 'sw.js'), 'w', encoding='utf-8').write(sw)
    print(f'parity/app/index.html {len(out) // 1024} KB; the phone keeps {len(keep)} files, {size // 1024} KB; version {v}')
