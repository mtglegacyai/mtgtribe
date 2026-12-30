"""The main Parity page, from the picture doors to the invitation (the facelift, MTG, 23 Dec 2026: "find each and every single page ... that can do
with a facelift ... I just want the entire website now, the entire Parity website to look just amazing, breathtaking ... show me the previews before
you put anything on the internet"). The words, facts and videos come from build.py; this file is the markup, sections.css the look.

The rules it follows: one column on every screen; one gold Join button size (.cta); every video a picture in a laptop with its length (the whole row
is the button); one accent colour per section; pictures drawn in code (the tower, the ball and the tape, the two markets, the people, the envelope);
nothing hidden that a visitor needs: the question topics and the timing examples are radio buttons, so they work without the script.

The words (MTG, 30 Dec 2026): say(his words, the copies' words). On his page he speaks himself, to one person sitting next to him, and every section opens
with the question people type (the small label, inside the heading), a line that makes them want to read on, and a short, plain introduction with an everyday
picture, the same picture as the section's video. Change a fact in both versions; the buttons are the same in both, because the videos name them."""

DOORS = [('how', 'predict', 'te', 'How It Works', 'One event, two prices'), ('now', 'whynow', 'go', 'Why Now', 'The market and the founder'),
         ('start', 'week', 'go', 'Get Started', '3 simple steps'), ('plan', 'plan', 'te', 'For Builders', 'The 3-level plan')]

# Crypto trading against prediction market arbitrage, the same question for both
DUEL = [('What you do', 'Guess: up or down', 'Measure a price gap'),
        ('What decides it', 'The next headline', 'Maths, not opinion'),
        ('Who keeps watch', 'You, glued to charts', 'Technology, around the clock'),
        ('What drives it', 'Fear and greed', 'Checks: costs, liquidity, execution risk')]

TOPICS = [('About Parity', 'info', ['What is Parity Arbitrage?', 'Is Parity Arbitrage legit?', 'How does prediction market arbitrage work?', 'What is a prediction market?',
                                    'Is Parity crypto trading?', 'Is Parity gambling?', 'Who is the founder and CEO of Parity Arbitrage?', 'How big are prediction markets?', 'When does Parity launch?']),
          ('Getting Started', 'start', ['How much do I need to start?', "I've never bought crypto. Can I still join?", 'How do I join Parity?', 'How is my account protected?',
                                        'I already have an account. Where do I log in?', 'Can I talk to someone first?']),
          ('Your Money', 'money', ['How do deposits and withdrawals work?', 'What are the minimum deposit and withdrawal amounts?', 'How do I submit my proof of payment?',
                                   'When will my deposit show, and when does it start trading?', 'Are returns guaranteed?']),
          ('For Builders', 'team', ['Do I have to recruit anyone?', 'Do I earn commissions just by sharing my link?'])]
# the questions only his page answers: (topic, question), each added after the one named third
MORE = [(0, 'What are Polymarket and Kalshi?', 'What is a prediction market?'), (3, 'Do you earn something if I join?', 'Do I earn commissions just by sharing my link?')]


def topics(B):
    """the topics of the page being built: his page has two questions more than the copies"""
    t = [(n, i, list(q)) for n, i, q in TOPICS]
    for k, q, after in MORE if B.MINE else []: t[k][2].insert(t[k][2].index(after) + 1, q)
    return t


# the words people meet on the page, in plain English (his page only)
WORDS = [('help', 'Prediction market', 'A place where people buy and sell answers to a question about the future. Will the new train line open by December? YES or NO.'),
         ('scale', 'YES and NO', 'Each answer costs between $0 and $1.00. When the question is settled, the right answer pays $1.00, and the wrong one pays nothing.'),
         ('globe', 'Polymarket and Kalshi', 'Two of the biggest places where people do this. Kalshi is regulated in the United States, and Polymarket is built on a blockchain. Think of them as two shops on the same street.'),
         ('zap', 'Arbitrage', "Using two prices for the same thing, at the same moment. You're not guessing where a price goes tomorrow. You're using a difference that's already there."),
         ('coins', 'The gap', "Both answers together cost less than $1.00, and one of them will pay $1.00. The difference is the gap, and that's what Parity looks for.")]


def tower():
    """The gap as a solid tower, to scale: 41 cents and 55 cents stacked, the 4 cents missing to $1.00 is the gold lid. Isometric, drawn as SVG."""
    cx, cy, a, b, k = 112, 322, 92, 46, 2.5
    def block(z0, z1, left, right, top, cls, txt=''):
        y0, y1 = z0 * k, z1 * k
        P = lambda *p: ' '.join(f'{x:g},{y:g}' for x, y in p)
        return (f'<g class="bk {cls}">'
                f'<polygon points="{P((cx - a, cy - y0), (cx, cy + b - y0), (cx, cy + b - y1), (cx - a, cy - y1))}" fill="{left}"/>'
                f'<polygon points="{P((cx, cy + b - y0), (cx + a, cy - y0), (cx + a, cy - y1), (cx, cy + b - y1))}" fill="{right}"/>'
                f'<polygon points="{P((cx, cy - b - y1), (cx + a, cy - y1), (cx, cy + b - y1), (cx - a, cy - y1))}" fill="{top}"/>{txt}</g>')
    def face(z, big, small):
        y = cy - z * k
        return (f'<text transform="matrix(1 .5 0 1 {cx - a / 2:g} {y + b / 2 + 12:g})" class="ft">{big}</text>'
                f'<text transform="matrix(1 -.5 0 1 {cx + a / 2:g} {y + b / 2 + 11:g})" class="fs">{small}</text>')
    def call(z, kick, val, cls):
        y = cy - z * k
        return (f'<g class="cl {cls}"><path d="M{cx + a + 5} {y:g}H{cx + a + 26}"/><circle cx="{cx + a + 5}" cy="{y:g}" r="3.4"/>'
                f'<text x="{cx + a + 35}" y="{y - 6:g}" class="ck">{kick}</text><text x="{cx + a + 35}" y="{y + 19:g}" class="cv">{val}</text></g>')
    return ('<svg class="tw3" viewBox="0 6 342 384" role="img" aria-label="A tower to scale: YES at 41 cents on Platform A, NO at 55 cents on Platform B, together 96 cents. '
            'One side pays $1.00, so the last 4 cents, the gold lid, is the gap before costs."><defs>'
            '<linearGradient id="t1" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#4f93a6"/><stop offset="1" stop-color="#2c6275"/></linearGradient>'
            '<linearGradient id="t2" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#2f6a7e"/><stop offset="1" stop-color="#173f50"/></linearGradient>'
            '<linearGradient id="t3" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#8bb094"/><stop offset="1" stop-color="#567a62"/></linearGradient>'
            '<linearGradient id="t4" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#5f8a6d"/><stop offset="1" stop-color="#335443"/></linearGradient>'
            '<linearGradient id="t5" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff0b8"/><stop offset=".5" stop-color="#f6c65f"/><stop offset="1" stop-color="#dd9b33"/></linearGradient>'
            '<radialGradient id="t6"><stop stop-color="#f3c969" stop-opacity=".55"/><stop offset="1" stop-color="#f3c969" stop-opacity="0"/></radialGradient>'
            '<radialGradient id="t7"><stop stop-color="#000" stop-opacity=".6"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient></defs>'
            f'<ellipse cx="{cx}" cy="{cy + 24}" rx="118" ry="46" fill="url(#t7)"/>'
            + block(0, 41, 'url(#t1)', 'url(#t2)', '#8fd0de', 'b1', face(20.5, '41&cent;', 'YES'))
            + block(41, 96, 'url(#t3)', 'url(#t4)', '#c4dcc9', 'b2', face(68.5, '55&cent;', 'NO'))
            + f'<g class="lid"><ellipse class="gw" cx="{cx}" cy="{cy - 98 * k:g}" rx="112" ry="72" fill="url(#t6)"/>'
            + block(97.6, 101.6, '#d8932c', '#a8691a', 'url(#t5)', 'b3') + '</g>'
            + call(100, 'The gap', '4&cent;', 'c3') + call(68.5, 'Platform B', 'NO 55&cent;', 'c2') + call(20.5, 'Platform A', 'YES 41&cent;', 'c1') + '</svg>')


BALL = ('<svg viewBox="0 0 120 120" aria-hidden="true" focusable="false"><defs><radialGradient id="cb" cx=".36" cy=".28" r=".8"><stop stop-color="#f3fbff"/><stop offset=".25" stop-color="#b9dcf0"/>'
        '<stop offset=".7" stop-color="#4f8fb8"/><stop offset="1" stop-color="#1d4a6b"/></radialGradient></defs><ellipse cx="60" cy="110" rx="36" ry="6" fill="#000" opacity=".4"/>'
        '<path d="M35 92h50l7 15a4 4 0 0 1-4 5H32a4 4 0 0 1-4-5z" fill="#a9b9c2"/><path d="M35 92h50l3 6H32z" fill="#dbe5ea"/><circle cx="60" cy="54" r="45" fill="url(#cb)"/>'
        '<path d="M40 66c8-16 18 10 26-6s12-8 16-16" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="3.5" stroke-linecap="round"/><ellipse cx="44" cy="30" rx="13" ry="7.5" fill="#fff" opacity=".8" transform="rotate(-32 44 30)"/></svg>')
TAPE = ('<svg viewBox="0 0 120 120" aria-hidden="true" focusable="false"><defs><linearGradient id="mt" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#ffe48f"/><stop offset=".55" stop-color="#f2b53c"/>'
        '<stop offset="1" stop-color="#c17d1a"/></linearGradient></defs><ellipse cx="54" cy="108" rx="50" ry="6" fill="#000" opacity=".4"/>'
        '<path d="M58 84h60v19H58z" fill="#ffe9a6"/><path d="M118 80v27" stroke="#b98a3e" stroke-width="4" stroke-linecap="round"/><path d="M88 84v8M96 84v11M104 84v8M112 84v11" stroke="#5b3d07" stroke-width="2.6"/>'
        '<path d="M30 16h28a26 26 0 0 1 26 26v57a4 4 0 0 1-4 4H12a8 8 0 0 1-8-8V42a26 26 0 0 1 26-26z" fill="url(#mt)"/><path d="M30 19h28a23 23 0 0 1 21 13" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="3" stroke-linecap="round"/>'
        '<circle cx="44" cy="61" r="24" fill="#1b2d36"/><circle cx="44" cy="61" r="24" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="2"/><circle cx="44" cy="61" r="8" fill="#f2b53c"/></svg>')
CLOCK = ('<svg class="clock" viewBox="0 0 120 120" aria-hidden="true" focusable="false"><circle cx="60" cy="60" r="56" fill="#0a2430" stroke="#e9bd66" stroke-width="4"/><path d="M60 60L60 6A54 54 0 1 1 33 106.8z" fill="#7cc5d4" opacity=".2"/>'
         + ''.join(f'<path d="M60 12v{8 if i % 3 else 12}" stroke="#d5e3ec" stroke-width="{2 if i % 3 else 3.4}" stroke-linecap="round" transform="rotate({i * 30} 60 60)"/>' for i in range(12))
         + '<path d="M60 60V22" stroke="#fff" stroke-width="4" stroke-linecap="round"/><path d="M60 60L46 84" stroke="#e9bd66" stroke-width="6" stroke-linecap="round"/><circle cx="60" cy="60" r="5.5" fill="#fff"/></svg>')
# one small person (shoulders and head); every person of the plan is this shape in the colour of the level
MAN = '<svg class="man" viewBox="0 0 24 26" aria-hidden="true" focusable="false"><circle cx="12" cy="7.2" r="5.6"/><path d="M1.6 25a10.4 10.4 0 0 1 20.8 0z"/></svg>'


# MTG's coaching video, its seven steps (the film's own words, short)
LEAD = [('Know Your Why', 'The reason that keeps you going'), ('Stay Up To Date', 'Follow the news, join the live calls'), ('Lead By Example', "They do what they see you do"),
        ('Find Your 10', 'Show many, never chase, never beg'), ('Duplicate Yourself', 'Teach them to teach others'), ('Build With Partners', 'No bosses. You build together'),
        ('Lift Them Up', 'Celebrate their first small win')]


def build(B, X):
    """B: build.py; X: the page's parts made there (links, the answers, the game card, the chart). Returns the page from the doors to the invitation."""
    import watch as W
    esc, ic, a = B.esc, B.ic, B.a
    R, L, NT, WA = X['R'], X['L'], X['NT'], X['W']
    V = B.VIDEOS
    pic = lambda k: a('/parity/img/' + W.THUMBS[k])
    join = f'<a class="cta" {R}>Join Parity Now{NT} {ic("arrow", "go")}</a>'
    say, TP = B.say, topics(B)

    def vcard(k, kick, title, line, cls=''):
        """a video: its picture in a small laptop, and its words; the whole row is the button"""
        return (f'<button type="button" class="vcd{" " + cls if cls else ""}" data-play="{k}"><span class="th" aria-hidden="true"><img src="{pic(k)}" width="400" height="225" loading="lazy" decoding="async" alt="">'
                f'<i>{ic("pf")}</i></span><span class="vct"><span class="vck">{kick}<em>{V[k]["d"]}</em></span><b>{title}</b>' + (f'<span class="vcl">{line}</span>' if line else '') + '</span></button>')

    def head(id_, icon, label, title, sub=''):
        if B.MINE:                                           # the label is the question people type, so on his page it is part of the heading
            return (f'<header class="hd rv"><h2 id="h-{id_}" class="hq"><span class="lb1">{ic(icon)}{label}</span>{"" if label.endswith("?") else "<span class=" + chr(34) + "sr" + chr(34) + ">: </span>"} '
                    f'<span class="ht">{title}</span></h2>' + (f'<p class="sub">{sub}</p>' if sub else '') + '</header>')
        return (f'<header class="hd rv"><p class="lb1">{ic(icon)}{label}</p><h2 id="h-{id_}">{title}</h2>' + (f'<p class="sub">{sub}</p>' if sub else '') + '</header>')

    # his welcome, before anything else (MTG, 30 Dec 2026: "like I'm sitting next to the person ... they must feel like I'm already welcoming them to my top 10")
    hello = f'''<section class="hi rv" id="hello" aria-labelledby="h-hello">
 <span class="hif">{B.face(112, True)}</span>
 <h2 id="h-hello">Pull Up A Chair.</h2>
 <p>I'm MTG, and I'm a Parity member. I created my account, put in my own $1,000, and filmed it so that you can see every tap.</p>
 <p>I'll explain Parity to you the way I'd explain it at my own table, to a 10 year old or to a 90 year old: plain words, everyday examples, one thing at a time.</p>
 <p>Your reason for being here may be a house, school fees, or a crypto and stock portfolio you want to grow. Mine may be different. But every dream needs cash flow, and this is one of the ways I'm working on mine.</p>
 <p class="hib">I'm looking for 10 business partners to build with, shoulder to shoulder. I wrote this page as if you're already one of them.</p>
</section>''' if B.MINE else ''

    doors = (f'<nav class="gates rv" aria-label="{say("Where shall we start?", "Where do you want to start?")}"><p class="gh">{say("Where Shall We Start?", "Where Do You Want To Start?")}</p>'
             + ''.join(f'<a class="gate {c}" href="#{i}"><span class="gp1"><img src="{pic(k)}" width="400" height="225" loading="lazy" decoding="async" alt=""></span><b>{t}</b><span>{s}</span></a>' for i, k, c, t, s in DOORS)
             + f'<a class="vall" href="/parity/videos/">{ic("play")}<span>Or watch all {len(V)} videos in one place</span>{ic("arrow", "go")}</a></nav>')

    words = (' <div class="wds rv"><h3 class="bh">Five Words, In Plain English</h3><dl class="wd">' + ''.join(f'<div><dt>{ic(i)}{esc(w)}</dt><dd>{esc(d)}</dd></div>' for i, w, d in WORDS) + '</dl></div>\n'
             ' <div class="tog rv"><h3 class="bh">Let&#x27;s Do One Together</h3><p class="bhp">One question, two platforms. You buy YES on one for 41 cents, and NO on the other for 55 cents. You&#x27;ve paid 96 cents, and you hold both answers. '
             'One of them has to be right, and the right one pays $1.00.</p></div>\n') if B.MINE else ''
    how = f'''<section class="sec s-te" id="how" aria-labelledby="h-how">
 {head('how', 'scale', *say(('How Does Parity Arbitrage Work?', "Same Thing, Two Prices. That's The Gap.", "Think of two shops on the same street, with the same bag of sugar at two different prices. You'd notice, wouldn't you? Parity's technology looks for exactly that. Only here, the bag of sugar is the answer to a question about the future."), ('The Gap', 'How Parity Finds The Gap', 'Think of two shops selling the same item at different prices. Parity looks for that difference across prediction markets like Polymarket and Kalshi, where each platform sets its own prices.')))}
 <div class="rv">{vcard('predict', 'Watch First', 'New To Prediction Markets?', 'What they are, and why one question can carry two prices.')}{vcard('arb', 'Watch Next', 'How Does Arbitrage Work?', 'One street, two prices, and the gap between them.')}</div>
{words} <figure class="gapf rv" id="gapviz">{tower()}
  <figcaption>
   <p class="sum3"><span>You Pay<b>96&cent;</b></span><i aria-hidden="true">{ic('arrow')}</i><span>It Pays<b class="tq">$1.00</b></span><i aria-hidden="true">{ic('arrow')}</i><span class="gp">The Gap<b>4&cent;</b></span></p>
   <p class="note">{say("Before costs, and when both sides are filled and settled by the same rules. It's the example from Parity's own video. A gap like this can close in milliseconds, so every one is checked before Parity acts.", "Before costs. The example from Parity's video. Gaps like this can close in milliseconds, so every one is checked before Parity acts.")}</p>
  </figcaption></figure>
{X['game_card']}</section>'''

    rows = ''.join(f'<tr><th scope="row" colspan="2"><span>{q}</span></th></tr><tr><td class="dn1">{n}</td><td class="dy1">{y}</td></tr>' for q, n, y in DUEL)
    diff = f'''<section class="sec s-go" id="diff" aria-labelledby="h-diff">
 {head('diff', 'zap', say('Is Parity Crypto Trading?', 'The Difference'), "Let's Be Clear: This Is Not Crypto Trading", say("People ask me if Parity is a new coin, or another way to trade crypto. It's neither. There are no charts to stare at, no coin to pray over, no buying the dip and hoping. Ask both of them the same four questions, and you'll see the difference.", 'No charts to stare at, no coin to pray over, no buying the dip and hoping. Prediction market arbitrage works in a different way.'))}
 <table class="duel rv"><caption class="sr">Crypto trading compared with prediction market arbitrage</caption>
  <thead><tr><th scope="col" class="dn1">{BALL}<span>Crypto Trading</span></th><th scope="col" class="dy1">{TAPE}<span>Prediction Market Arbitrage</span></th></tr></thead>
  <tbody>{rows}</tbody></table>
 <div class="rv">{vcard('diff', 'In Pictures', 'The Rider Or The Engineer?', 'One guesses the next move. One measures the gap.')}{vcard('luck', 'Watch Next', 'Is This Gambling?', 'One crosses their fingers. One checks the numbers.')}</div>
 <blockquote class="qt rv"><p>&ldquo;We're not trying to predict the future. We're identifying inefficiencies in how markets price it.&rdquo;</p><cite>Parity Arbitrage</cite></blockquote>
</section>'''

    facts = [('24.2&times;', 'More daily trading', '99.4 million to 2.41 billion contracts a day'), ('10.3&times;', 'More traders', '660,000 to 6.8 million'),
             ('+65.6%', 'More volume in one quarter', 'Q3 2026 against Q2 2026'), ('$410B+', 'On CFTC&#8209;registered markets alone', say('Traded from January to October 2026. The CFTC is the regulator in the United States', 'Traded from January to October 2026')),
             ('$10T', 'A year by 2035', 'A forecast by Bernstein, not guaranteed')]
    facts_h = ''.join(f'<li><b>{x}</b><span><strong>{t}</strong>{d}</span></li>' for x, t, d in facts)
    now = f'''<section class="sec s-go" id="now" aria-labelledby="h-now">
 {head('now', 'rocket', *say(('Why Now?', "The Market Is Booming. And We're Early.", "Picture a quiet road with two lanes. Come back nine months later, and it's a wide, busy highway. That's what happened to prediction markets in 2026, and Parity is still in pre-launch."), ('Why Now', 'A Booming Market. An Early Start.', 'Prediction markets are one of the fastest growing markets in the world, and Parity is still in pre-launch.')))}
 <div class="orbs rv" role="img" aria-label="Traded on prediction markets: over $50 billion in 2025, over $640 billion in 2026 so far. The circles are drawn to scale.">
  <p class="orb o1"><i></i><b>$50B+</b><span>Traded in 2025</span></p>
  <p class="orb o2"><i></i><b data-to="640" data-pre="$" data-suf="B+">$640B+</b><span>Traded in 2026 so far</span></p>
 </div>
 <p class="src rv">Industry figures from Parity's video. The circles are drawn to scale.</p>
 <div class="rv">{vcard('whynow', 'The Explainer', 'Why Now?', 'The road that grew, the man behind Parity, and what comes next.')}</div>
 <div class="boom rv" id="boom">
  <h3 class="bh">{say('How Busy Is That Road?', 'Trading Volume Is Scaling Fast')}</h3>{say('<p class="bhp">Trading volume is like counting every car that crosses a bridge. It tells you how busy the bridge is, not how much money is in the cars.</p>', '')}
  <div class="vol" role="img" aria-label="{X['vol_aria']}">
   <p class="vcap">Monthly trading volume, 2026, in billions of dollars</p>
   <div class="vplot"><i class="vg" style="--y:25%"></i><i class="vg" style="--y:50%"></i><i class="vg" style="--y:75%"></i><ol class="vbars">{X['vol_bars']}</ol></div>
  </div>
  <ul class="facts">{facts_h}</ul>
  <p class="bline">{say('Why does that matter to us? More people on more platforms means more prices. And more prices can mean <b>more gaps for Parity to find.</b>', 'More activity can create more price differences between platforms. <b>More gaps for Parity to find.</b>')}</p>
  <p class="tsrc">From Parity's presentation, December 2026. Volume is notional: the contracts' face value, not deposits, revenue or profits. Coverage differs by source.</p>
 </div>
 <div class="who rv" id="who">
  <figure class="jd">{B.JD_IMG.replace('sizes="112px" width="112" height="112"', 'sizes="168px" width="168" height="168"')}
   <figcaption><p class="wk">Who Is Behind Parity?</p><h3 class="jdn">JD Osorio</h3><p class="jdr">Founder &amp; CEO, Parity Arbitrage</p></figcaption></figure>
  <p class="wt">{say("You should know who's building something before you join it. ", '')}{esc(B.FOUNDER).replace('JD Osorio', '<b>JD Osorio</b>', 1).replace('Eduardo Castillo', '<b>Eduardo Castillo</b>', 1).replace('co-founder', 'co&#8209;founder')}</p>
  <p class="ws">{ic('pin')}<span>{say('Parity plans to register the company in Panama. It was built in Latin America, for a global market.', 'Panama is the planned jurisdiction of incorporation. Built in Latin America, for a global market.')}</span></p>
 </div>
 <h3 class="tlh rv">The Story So Far, And What&#x27;s Next</h3>{say('<p class="bhp rv">A good engineer walks across his own bridge before he lets anyone else use it. Parity did the same: the team traded its own money first, and then opened the doors.</p>', '')}
 <ol class="past3 rv">{X['story']}</ol>
 <ol class="tl rv">
  <li class="on"><span class="dot" aria-hidden="true"></span><p class="when">Now</p><p class="what">Pre-Launch, {B.MIN} To Start</p><p class="how">The platform is live while Parity refines the back office, onboarding and reporting. The minimum is expected to rise to {B.RISE}, so early members start at {B.MIN}.</p></li>
  <li><span class="dot" aria-hidden="true"></span><p class="when">22 To 24 Jan 2027</p><p class="what">Parity Panama Leaders Summit</p><p class="how">Parity's first leadership gathering, in Panama City, for qualifying members.</p></li>
  <li><span class="dot" aria-hidden="true"></span><p class="when">About 15 Feb 2027</p><p class="what">Official Launch (Expected)</p><p class="how">The end of pre-launch, as Parity has announced it.</p></li>
 </ol>
</section>'''

    terms = ''.join(f'<li><span class="lt1">{ic(i)}<b>{esc(t)}</b>{"<em>New</em>" if nw else ""}</span><b class="lv1">{esc(val)}</b><span class="ld1">{esc(x)}</span></li>' for i, t, val, x, *nw in B.TERMS)
    start = f'''<section class="sec s-go" id="start" aria-labelledby="h-start">
 {head('start', 'userplus', *say(('How Do I Join Parity?', "Let's Get You Started: 3 Simple Steps", "If you've ever caught a flight, you can do this: open your account, lock it, and add your funds when you're ready. Every step is on video, and I'm on WhatsApp if you get stuck."), ('Get Started', 'Start In 3 Simple Steps')))}
 <div class="rv">{vcard('week', 'The Whole Picture', 'How Do I Start?', 'If you can catch a flight, you can do this.')}</div>
 <ol class="road">
  <li class="rv"><span class="n" aria-hidden="true">1</span><div><h3>Tap Join Parity Now</h3><p>{say("You can only join Parity by personal invitation, and my link is yours. Creating your account is free and takes a few minutes. You don't have to fund it today: do that when you're ready.", "Parity joins by personal invitation. MTG's link is your invitation: create your free account in a few minutes, and fund it when you're ready.")}</p></div>
   {join}</li>
  <li class="rv"><span class="n" aria-hidden="true">2</span><div><h3>Turn On 2FA</h3><p>{say("Two-factor authentication is a second lock on your door. Even if someone learns your password, they still need the code from your phone. It takes about a minute with the Google Authenticator app, and it protects your withdrawals.", "Two-factor authentication protects your withdrawals. It takes a minute with Google Authenticator.")}</p>
   {vcard('twofa', 'Follow Along', 'Watch How', '', 'sm')}</div></li>
  <li class="rv"><span class="n" aria-hidden="true">3</span><div><h3>Add Funds: <span class="g">{B.MIN} To Start</span></h3><p>{say(f"In your dashboard, tap <b>Funds</b>. You send USDT or USDC, two digital dollars (1 USDT is worth about $1). ERC20 and BEP20 are the two roads they can travel on: choose the same one on both sides, every time. There's no deposit fee. {B.MIN} is today's minimum, expected to rise to <b>{B.RISE}</b>. Already funded? Add more from <b>{B.ADD_MIN}</b>.", f"In your dashboard, tap <b>Funds</b>: USDT or USDC on ERC20 or BEP20, no deposit fee. {B.MIN} is today's minimum, expected to rise to <b>{B.RISE}</b>. Already funded? Add more from <b>{B.ADD_MIN}</b>.")}</p>
   {vcard('deposit', 'Every Tap Shown', 'Watch My Real Deposit', '', 'sm')}</div></li>
  <li class="rv fin" id="proof"><span class="n" aria-hidden="true">{ic('receipt')}</span><div><h3>Then Submit Your Proof Of Payment</h3>
   <p>{say(f"When you hand in a suitcase at the airport, you get a slip with a number. Here, that number is your <b>Transaction hash</b>. Under <b>Funds</b>, fill in <b>Amount sent / to send</b>, paste your hash, and tap <b>Submit payment for verification</b>. {esc(B.PROOF_LEAD)}", f"{esc(B.PROOF_LEAD)} Under <b>Funds</b>, fill in <b>Amount sent / to send</b> and your <b>Transaction hash</b>, then tap <b>Submit payment for verification</b>.")}</p>
   {vcard('proof', "Don't Skip This", 'Watch How', '', 'sm')}</div></li>
 </ol>
 <p class="help rv"><a {WA}>{B.wav(56)}<span><small>Stuck on a step?</small><u>{say("I'm one message away", 'MTG is one message away')}</u></span></a></p>
 <div class="terms rv" id="terms"><h3 class="tth">The Terms, Up Front</h3>{say('<p class="bhp">These are the rules I&#x27;d want to read before I put in a cent. So here they are, before you do.</p>', '')}<ul class="led">{terms}</ul>
  <p class="tsrc">From Parity's program materials, December 2026. Parity may change its terms.</p></div>
</section>'''

    names = ['Before 7 PM', 'After 7 PM', 'Compounding']
    order = [1, 2, 0]                                        # build.TIMING: compounding first there; here a new deposit is what a visitor asks about
    sw = ''.join(f'<input type="radio" name="tm" id="tm{i}" class="sr"{" checked" if i == 0 else ""}><label for="tm{i}">{n}</label>' for i, n in enumerate(names))
    pan = ''
    for i, j in enumerate(order):
        lab, sb, days = B.TIMING[j]
        cells = ''.join(f'<li class="{kk or "off"}"{"" if kk else " aria-hidden=\"true\""}><span class="dn">{d}</span>' + (f'<span class="di">{ic({"post": "wallet", "trade": "trend", "res": "chart", "sent": "plane"}[kk])}</span><span class="dx">{esc(x)}</span>' if kk else '') + '</li>' for d, kk, x in days)
        pan += f'<div class="tp tp{i}"><p class="tpt"><b>{esc(lab)}</b><span>{esc(sb)}</span></p><ol class="days">{cells}</ol></div>'
    timing = f'''<section class="sec s-te" id="timing" aria-labelledby="h-timing">
 {head('timing', 'calendar', *say(('When Does It Start Trading?', 'Give It Three Days, Like Good Bread.', 'A baker prepares the dough today, bakes it tomorrow, and puts the bread on the shelf the day after. Your deposit works the same way, one day after the other: posted, trades, results.'), ('Parity Essentials', 'Timing Is Everything', 'Every trading cycle has three stages, one day after the other.')))}
 <div class="rv">{vcard('timing', 'In Pictures', 'When Does My Money Start Working?', say('The dough, the closing time, and the sourdough.', 'Three days, just like a good bakery.'))}</div>
 <ol class="cyc3 rv" aria-label="The three stages of every trading cycle">
  <li class="post"><span class="ci">{ic('wallet')}</span><b>Posted</b><small>Your deposit or profits land in your dashboard</small></li>
  <li class="trade"><span class="ci">{ic('trend')}</span><b>Trades</b><small>The day after your funds are posted</small></li>
  <li class="res"><span class="ci">{ic('chart')}</span><b>Results</b><small>Reported the day after that</small></li>
 </ol>
 <fieldset class="sw rv"><legend>See it on the calendar</legend>{sw}{pan}</fieldset>
 <div class="cut rv">{CLOCK}
  <div><h3>The Daily Cutoff: 7 PM Panama Time</h3>
  <p>{say("Every bakery has a closing time. Send your deposit <b>before 7 PM</b> and it's generally posted the same day; <b>after 7 PM</b>, typically the next day. Nothing is lost, everything just moves one day. Posting can take up to 24 hours, though it's usually much sooner.", "New deposits sent <b>before 7 PM</b> are generally posted the same day; <b>after 7 PM</b>, typically the next day. Posting can take up to 24 hours, though it is usually much sooner.")}</p>
  <p class="yt" id="yourtime" hidden>{ic('globe')}<span>On your clock, the 7 PM cutoff is <b data-cut></b>.</span></p></div>
 </div>
 <p class="tsrc rv">From Parity's "Timing Is Everything" guide, December 2026. Examples. Any resulting profits can be withdrawn once results are reported. Trading cycles run from 12:01 AM to 11:59 PM each calendar day, Panama time (UTC-5), the same clock as Panama City, Bogotá, Lima, Quito and New York in standard time. Withdrawals are subject to platform terms and processing times.</p>
</section>'''

    people = {1: 3, 2: 6, 3: 10}
    lv = ''.join(f'<li class="l{n}"><span class="ppl" aria-hidden="true">{MAN * people[n]}</span><span class="lvl"><b class="lpc" data-to="{v}" data-suf="%">{pc}</b><span><strong>Level {n}</strong>{esc(who)}</span></span></li>' for n, pc, v, who in B.LEVELS)
    why = (f' <div class="me rv">{B.face(64, True)}<div><h3>So Why Do I Share It?</h3><p>Because more people should understand this, and because we learn best when we teach others. I hope we end up as a big team of business partners '
           'who learn from each other, teach what they know, and earn in the process. If that&#x27;s not for you, that&#x27;s fine too. You can still take part.</p></div></div>\n') if B.MINE else ''
    plan = f'''<section class="sec s-te" id="plan" aria-labelledby="h-plan">
 {head('plan', 'net', *say(('The Compensation Plan', "You Don't Have To Invite Anyone. But You Can.", f"Your own account doesn't need a team. {B.TEAM_SO_FAR} If you do enjoy bringing people along, Parity's 3&#8209;level plan pays you a referral bonus, <b>daily</b>, worked out on what your team's accounts earn that day."), ('For Builders', 'The Compensation Plan, Plain And Simple', 'Building a team is optional: you can take part without inviting anyone. If you do share Parity, a simple 3&#8209;level plan pays referral bonuses <b>daily</b>, calculated on your team' + "'s daily income.")))}
{why} <div class="rv">{vcard('plan', 'In Pictures', 'How Does The Compensation Plan Work?', 'One voice teaches 10. How big is the choir?')}</div>
 <div class="comp rv" id="compviz">
  <p class="you"><span class="yp">{MAN}</span><b>You</b></p>
  <ol class="pyr">{lv}</ol>
  <div class="ex">
   <h3>How To Read It</h3>
   <p class="ext">{say("The percentages are worked out on what the accounts earn that day. <b>No commissions are paid from member deposits.</b> So if someone you invited has a $100 day:", "Percentages are calculated on daily earnings. <b>No commissions are paid from member deposits.</b>")}</p>
   <div class="eq" role="img" aria-label="Example only: if a direct referral had $100 of daily income on a given day, a 9% Level 1 bonus would be $9 for that day."><span><b>$100</b><small>A direct referral's daily income</small></span><i aria-hidden="true">&times;</i><span><b>9%</b><small>Level 1</small></span><i aria-hidden="true">=</i><span class="res"><b>$9</b><small>Your bonus that day</small></span></div>
   <p class="exn">Example only. Daily income varies, can be lower and is not guaranteed, so bonuses vary too.</p>
  </div>
 </div>
 <div class="elig rv" id="eligible">
  <h3 class="elh">Who Earns Commissions?</h3>
  <p class="ell">{say(f"You can't lead a choir without singing. To earn from your personal referral link, keep a <b>trading balance</b> of at least {B.ELIG} in your own Parity account.", f"Good things are worth sharing. To earn from your personal referral link, keep a minimum <b>trading balance</b> of {B.ELIG} in your own Parity account.")}</p>
  <ul class="elx">
   <li class="ok">{ic('check')}<span><b>Funded With {B.ELIG} Or More</b>Eligible for commissions</span></li>
   <li class="no">{ic('lock')}<span><b>Registered And Sharing Only</b>Not eligible yet</span></li>
  </ul>
  <p class="eln">Already registered? Go to <b>Funds</b>, the Deposit section of your dashboard, when you're ready. <button type="button" class="inl" data-play="deposit">{ic('pf')}Watch How To Deposit ({V['deposit']['d']})</button></p>
  <p class="elj">Not a member yet? Join first, then fund your account to qualify.</p>
  {join}
  <p class="tsrc">From Parity's commission eligibility notice, December 2026. Commission eligibility is subject to the club's terms and conditions.</p>
 </div>
</section>'''

    # MTG's coaching for team builders (29 Dec 2026): "its own prominent section with a short, compelling, punchy, scroll-stopping, and powerful main heading,
    # short description, bullet list, and the CTA button linked to my referral link". A client copy has it too, with its own cut of the video and "this video" for his name (copykit).
    lead = ''
    if 'lead' in V:
        steps = ''.join(f'<li>{ic("check")}<span><b>{t}</b>{s}</span></li>' for t, s in LEAD)
        lead = f'''<section class="sec s-go" id="lead" aria-labelledby="h-lead">
 {head('lead', 'users', 'For Team Builders', 'Stop Chasing People. <span class="g ten">Find Your 10.</span>', say("Has even one person joined through your link? Then you're already a leader. In under 5 minutes, I'll show you how to build a strong team, step by step. I'm looking for my own 10 too, and I'd love you to be one of them.", "Has even one person joined through your link? Then you're already a leader. In under 5 minutes, MTG shows you how to build a strong team, step by step."))}
 <div class="ldv rv">{B.lead_video()}</div>
 <ul class="lds rv">{steps}</ul>
 <div class="rv">{vcard('invite', 'Watch Next', 'How To Invite Without Chasing', 'The exact words to send, in six simple steps.') if 'invite' in V else ''}</div>
 <p class="ldt"><a href="/parity/team-room/">{ic('users')}<span><b>Already A Member?</b>Open the Team Room: your first 7 days, and every message to copy</span>{ic('arrow', 'go')}</a></p>
 <div class="ldj"><p>Not a member yet?<br><b>Your first step is one tap away.</b></p>
  {join}</div>
</section>'''

    qs = X['faq']                                            # {question: its <details>}
    assert sorted(q for _, _, l in TP for q in l) == sorted(qs), 'every question in one topic'
    chips = ''.join(f'<input type="radio" name="tq" id="tq{i}" class="sr"{" checked" if i == 0 else ""}><label for="tq{i}">{t}</label>' for i, (t, _, _) in enumerate(TP))
    pans = ''.join(f'<div class="qp qp{i}">' + ''.join(qs[q] for q in l) + '</div>' for i, (_, _, l) in enumerate(TP))
    faq = f'''<section class="sec s-te" id="faq" aria-labelledby="h-faq">
 {head('faq', 'help', *say(('Quick Answers', 'Ask Me Anything.', 'Choose a topic, then tap a question. I kept the answers short, and in plain words.'), ('Questions', 'Quick Answers')))}
 <fieldset class="faq rv"><legend class="sr">Choose a topic</legend>{chips}{pans}</fieldset>
{say(f' <p class="help rv"><a {WA}>{B.wav(56)}<span><small>Can&#x27;t find your question?</small><u>Ask me on WhatsApp</u></span></a></p>' + chr(10), '')}</section>'''

    inv = f'''<section class="sec last" id="join" aria-labelledby="h-join">
 <div class="env rv"><span class="flap" aria-hidden="true"></span>
  <div class="card">
   <p class="cb">{B.mark('mk')}<span>Parity Arbitrage</span></p>
   <h2 id="h-join">Your Invitation Is Ready.</h2>
   <p class="by1">{B.face(64, True)}<span>{say('From MTG, To You', 'With MTG As Your Inviter')}</span></p>{say('<p class="ivp">If it makes sense to you now, I&#x27;d love to build with you. If you need more time, take it. I&#x27;d rather you understand it first.</p>', '')}
   <ul class="perks">
    <li>{ic('check')}<span><b>Every Step On Video</b>{say('2FA, your deposit and the proof of payment. I talk you through every one.', '2FA, your deposit and the proof of payment, in plain words.')}</span></li>
    <li>{ic('check')}<span><b>{say('My', "MTG's")} Own $1,000 Deposit</b>Filmed start to finish, from Binance to {say('my', 'the')} credited balance. <button type="button" class="inl" data-play="deposit">{ic('pf')}Watch ({V['deposit']['d']})</button></span></li>
    <li>{ic('check')}<span><b>{say('Me, On WhatsApp', 'A Real Person On WhatsApp')}</b>{say("A real person, one message away, until you're set up.", "Help until you're set up, one message away.")}</span></li>
   </ul>
  </div>
  <div class="pocket">
   <p class="pmin">Minimum To Start<b>{B.MIN}</b></p>
   <p>{say(f"It's expected to rise to {B.RISE}. Tap the button, and I'm with you every step of the way.", f"Expected to rise to {B.RISE}. Tap the button, and MTG is with you every step of the way.")}</p>
   <a class="cta" {R}>Join While It's {B.MIN}{NT} {ic('arrow', 'go')}</a>
   <a class="alt" {WA}>{B.wav(44)}<span>{say("Questions? Let's Chat", "Questions? Chat With MTG")}</span></a>
   <p class="mem">Already a member? <a {L}>{ic('login')}Log In To Parity{NT}</a></p>
  </div>
 </div>
</section>'''
    return '\n\n'.join(x for x in (hello, doors, how, diff, now, start, timing, plan, lead, faq, inv) if x)
