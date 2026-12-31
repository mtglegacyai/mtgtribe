"""The full meetings (MTG, 31 Dec 2026): Meeting 24 in its own section on the invite page, and Meetings 10, 11, 12, 14 and 22 on a page of their own,
/private-alpha/meetings/, opened by the button under Meeting 24: "if someone is really interested and really serious about learning about this, they can
just click on that CTA button". They are public on YouTube, on his word. build.py runs this file and writes both pages.
k = the key moments, in seconds of OUR cut (parts were taken out, so the times differ from YouTube's). The five play in one laptop: tap a meeting in
the list and it takes the stage. meet.js remembers where a visitor stopped, in their own browser only."""
import html
esc = lambda s: html.escape(s, quote=True)

M24 = dict(code='m24', n=24, f='private-alpha-meeting-24', t='What Happens After You Join?', w='December 2026', who='Terrel and Owen', d='25:48', k=[
    (280, 'What they fixed after the first testers spoke up'),
    (298, 'Write your backup words on paper'),
    (359, 'The first seven days, explained'),
    (731, 'Why they want people who think long term'),
    (1214, 'Who gets the next invitations'),
    (1364, "What to do if yours doesn't come")])
MEET = [
    dict(code='m10', n=10, f='private-alpha-meeting-10', t='What Is The Product?', w='30 October 2026', who='Terrel, Owen, Ian and Nick', d='46:28',
         x='Start here. They explain the whole idea from the beginning, and Ian shares how he looks at a project before he trusts it.', k=[
        (440, 'Market making, with an airport money exchange'), (809, 'How to spot a bad project'), (1818, 'Seeing your own positions and reports'),
        (1928, 'Around the kitchen table, with nine grandchildren'), (2631, 'Why it has to be simple')]),
    dict(code='m11', n=11, f='private-alpha-meeting-11', t='Protecting Your Capital', w='3 November 2026', who='Terrel, Owen, Ian and Tyler', d='39:18',
         x="How they look after people's money, in their own words. Ian also says it plainly: digital assets are risky.", k=[
        (427, "What it is, and what it's not"), (665, 'Why the wealthy keep winning'), (851, 'What is a quant trader?'),
        (1511, 'The risks, and how they spread them'), (1751, 'Tyler: protection first')]),
    dict(code='m12', n=12, f='private-alpha-meeting-12', t='The Rules, And Two New Faces', w='6 November 2026', who='Terrel, Owen, Minri, Alexia, Tyler and Nick', d='36:00',
         x='What compliance means in plain words, and you meet Alexia and Minri, two of the women on the team.', k=[
        (187, 'Compliance, in two buckets'), (862, 'Meet Alexia'), (951, 'Meet Minri'), (1017, 'The beta programme'), (1269, 'What happens when a system fails'),
        (1787, 'So simple a grandmother can use it')]),
    dict(code='m14', n=14, f='private-alpha-meeting-14', t='Inside The Kuala Lumpur Office', w='November 2026', who='Terrel, Nick, Owen and Tyler', d='32:19',
         x='Nick walks you through the office with his phone. Then Terrel asks the questions a beginner would ask.', k=[
        (92, 'The office walk'), (550, 'What is a trading terminal?'), (807, 'Trader, quant trader: the difference'), (1375, 'Algorithms or AI?'),
        (1587, 'What happens when the desk closes?')]),
    dict(code='m22', n=22, f='private-alpha-meeting-22', t='The Name, And A Look Inside', w='11 December 2026', who='Terrel and Owen', d='27:01',
         x='The night the first testers got in. You see the app for the first time, with example amounts on the screen.', note="They mention sending $10 or $20 as a test. That was for that first week. To take part now, the minimum is $100.", k=[
        (330, 'The walkthrough video'), (608, 'How the first invitations were sent'), (766, 'A tour of the first screen'), (887, 'The languages it opens in'),
        (1208, 'How testers send feedback'), (1400, 'Two visitors tell what they saw')]),
]


def mmss(s):
    return f'{s // 60}:{s % 60:02d}'


def moments(m):
    return '<ul class="mo">' + ''.join(f'<li><button type="button" data-at="{s}" data-in="{m["code"]}" aria-label="{esc("Play Meeting " + str(m["n"]) + " from " + mmss(s) + ": " + t)}"><b>{mmss(s)}</b><span>{esc(t)}</span></button></li>' for s, t in m['k']) + '</ul>'


def stage(B, m, h='h2'):
    """one meeting in the laptop: it plays in place"""
    c = m['code']; name = f'Meeting {m["n"]}: {m["t"]}'
    img = f'<img src="img/{c}-cover-640.webp" srcset="img/{c}-cover-640.webp 640w, img/{c}-cover-1280.webp 1280w" sizes="(max-width:760px) 88vw, 640px" width="1280" height="720" loading="lazy" decoding="async" alt="{esc(name)}">'
    b = f'<button type="button" class="vplay pulse" style="--px:77%;--py:68%" data-code="{c}" data-src="media/{m["f"]}.mp4" aria-label="{esc("Play " + name + " (" + m["d"] + ")")}"><span class="pbtn">{B.PF}</span></button>'
    return f'<figure class="vid mtgp hw mt" data-m="{c}"><div class="pl pl-h"><div class="pl-dev">{B.bar("Meeting " + str(m["n"]), m["d"])}<div class="pl-scr">{img}{b}</div></div><i class="pl-deck" aria-hidden="true"><i></i></i></div></figure>'


def more(B):
    """the button to the other five: three pictures from them (cut from the covers) fanned out behind a slim, flat gold button with a play sign, so nobody misses that videos wait behind it
    (MTG, 31 Dec 2026: "too flat ... so that they see that okay, when they tap on that, they will see more videos")"""
    total = sum(int(m['d'].split(':')[0]) * 60 + int(m['d'].split(':')[1]) for m in MEET)
    fan = ''.join(f'<img src="img/fan-{c}.webp" width="480" height="270" loading="lazy" decoding="async" alt="">' for c in (14, 22, 12))
    return (f'<a class="go2" href="meetings/"><span class="fan" aria-hidden="true">{fan}</span><span class="gb"><i class="pd" aria-hidden="true">{B.PF}</i>'
            f'<span><b>Watch Five More Meetings</b><small>{len(MEET)} videos, {total // 3600} hours</small></span>{B.ic("arrow")}</span></a>')


def section(B):
    """Meeting 24 on the invite page"""
    m = M24
    return (f'<section class="sec" id="meeting"><h2>Sit In On Their Latest Meeting</h2><p class="lead">This is Meeting 24, from {m["w"]}. It\'s the newest one I have, and the shortest. They explain what happens after you join, and how the next invitations go out.</p>'
            f'{stage(B, m)}<p class="mk">{m["d"]} · {m["who"]}</p>'
            f'<div class="fq rd"><details><summary>Short On Time? Jump To The Good Parts<i></i></summary><div>{moments(m)}</div></details></div>'
            f'{more(B)}'
            '<p class="fine ce">They recorded this in December. Dates and offers in it may have changed.</p></section>')


def page(B):
    """the page with the five meetings"""
    rows = ''.join(f'<li><button type="button" class="mr" data-go="{m["code"]}" aria-pressed="{"true" if i == 0 else "false"}"><i class="no"><b>{m["n"]}</b>{B.ic("tick")}</i><span><b>{esc(m["t"])}</b><small>{m["w"]} · {m["d"]}</small><u><i></i></u></span><i class="pp">{B.PF}</i></button></li>' for i, m in enumerate(MEET))
    shows = ''.join(f'<div class="show" id="{m["code"]}"{"" if i == 0 else " hidden"}>{stage(B, m)}<p class="mk">Meeting {m["n"]} · {m["d"]} · {esc(m["who"])}</p><p class="mx">{esc(m["x"])}</p>{"<p class=mn>" + esc(m["note"]) + "</p>" if m.get("note") else ""}<h3 class="mh">Jump To The Good Parts</h3>{moments(m)}</div>' for i, m in enumerate(MEET))
    total = sum(int(m['d'].split(':')[0]) * 60 + int(m['d'].split(':')[1]) for m in MEET); hours = f'{total // 3600} hours'
    return f'''<section class="sec" id="list"><p class="pill"><i></i>For the serious ones</p>
<h1 class="hm">Five Meetings, One&nbsp;Tap&nbsp;Each</h1>
<p class="lead">You came for more, so here it is. {hours} of real talk, straight from the people building it. Take one a day, or pick the one you need. I'll keep your place.</p>
<p class="pg" data-pg><span><i></i></span><b>0 of 5 watched</b></p>
<ul class="ml">{rows}</ul></section>
<section class="sec" id="stage">{shows}
<p class="fine">I took out the waiting time, private details, and the return figures they mention, because nobody can promise you those.</p></section>
<section class="sec end" id="register">{B.S.S3}<h2>Ready To Get On The List?</h2><p class="lead">No account, no invitation. It really is that simple. Register free, then watch your inbox.</p>
{B.btn()}<a class="mini" href="{B.WA}" target="_blank" rel="noopener">{B.ic("wa")}Chat With Me On WhatsApp</a><a class="bk" href="../">Back To The Main Page</a></section>'''
