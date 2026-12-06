"""Writes the site tour's posting pack (MTG's rule: every video comes with its posting kit) with chapters from the timeline.

  python3 tools/site-tour/pack.py TIMELINE.json OUT/POSTING-PACK.md

Plain text in code blocks, his layout: label, blank line, 👉 link, blank line; no trailing slash; his signature; hashtags last."""
import json, sys

tl = json.load(open(sys.argv[1])); P = {p['id']: p for p in tl['paras']}
def mmss(t): t = int(t); return f'{t // 60}:{t % 60:02d}'
CH = [(0, 'Welcome to the MTG TRIBE'), (P['start']['t0'] - .6, 'The home page'), (P['bar']['t0'] - .3, 'The 5 buttons at the bottom'),
      (P['updown']['t0'] - .3, 'The Up and Down buttons'), (P['dash']['t0'] - .3, 'Open the dashboard'), (P['menu']['t0'] - .3, 'The menu, your map'),
      (P['streams']['t0'] - .3, 'The income streams, ranked'), (P['change']['t0'] - .3, 'Why the streams can change'),
      (P['down1']['t0'] - .3, 'The dashboard, top to bottom'), (P['home']['t0'] - .3, 'Go Home from anywhere'), (P['recap']['t0'] - .3, 'Recap and your next step'),
      (P['socials']['t0'] - .3, 'Follow MTG on every platform')]
chap = '\n'.join(f'{mmss(max(0, t))} {n}' for t, n in CH)
L = lambda label, url: f'{label}\n\n👉 {url}\n'
SIG = "Let's Get This Crypto! 💪\n\nCrypto-Regards,\nMTG 👑 | Your Digital Architect"
FOLLOW = '\n'.join([L('Join the MTG TRIBE WhatsApp group:', 'https://mtgtribe.com/group'), L('Telegram:', 'https://t.me/mtgtribe'),
                    L('Facebook:', 'https://facebook.com/mtgtribe'), L('YouTube:', 'https://youtube.com/@mtgtribe'), 'TikTok: @joinmtgtribe\n'])
RISK = '⚠️ Education only, not financial advice. Always do your own research.'
dur = mmss(tl['total'])

md = f"""# Posting pack: the MTG TRIBE site tour ({dur}, vertical 9:16)

Made {__import__('datetime').date.today().isoformat()} from the timeline. Post the full video (no short cut-downs: MTG, 23 Nov 2026).
Its home is the top of mtgtribe.com/dashboard. The income streams are never named in the voice, so it stays true when they change.

Thumbnails, made when MTG wants to post it: `node tools/site-tour/cover/make.js OUT_DIR` (upright 9:16 first, 16:9, 1.91:1 link preview, 1:1, 4:5); the dashboard cover is MTG's chosen one in `cover/chatgpt/`.

## YouTube (a regular video: it is longer than 3 minutes, so it is not a Short)

Title (pick one):

```text
How To Use The MTG TRIBE Website: Find Anything In Seconds
```

```text
MTG TRIBE Website Tour: Tap By Tap, Top To Bottom
```

Description:

```text
New to the MTG TRIBE? In this short tour, I show you around mtgtribe.com tap by tap: the home page, the five buttons at the bottom, the Up and Down buttons, the menu that slides in from the left, and the dashboard from top to bottom.

Our income streams are ranked from #1, and they can change over time: if one stops performing, it makes way for the next best one. So when you come back, you might see something new.

Open the dashboard:

👉 https://mtgtribe.com/dashboard

Chapters:
{chap}

{FOLLOW}
{RISK}

{SIG}

#mtgtribe #websitetour #cryptoeducation #learncrypto #incomestreams
```

Pinned comment:

```text
Start here 👉 https://mtgtribe.com/dashboard

Open the menu, tap income stream #1 and read its guide. One stream at a time. Questions? Tap Message MTG at the bottom of the dashboard 💬
```

Settings: not made for kids; category Education; add the chapters (they are in the description); end screen: subscribe and one video.

## TikTok

```text
POV: you just found the MTG TRIBE and want to find everything in seconds 👆

The home page, the menu, the dashboard, tap by tap. Our income streams are ranked from #1 and can change over time, so come back and check.

Start here: mtgtribe.com/dashboard (link in bio)

{RISK}

#mtgtribe #websitetour #cryptoeducation #learncrypto #pov
```

## Facebook

```text
New here? Watch this first 👇

I show you around the MTG TRIBE website tap by tap, so you can find any income stream, video or tool in seconds.

Open the dashboard:

👉 https://mtgtribe.com/dashboard

Join the MTG TRIBE WhatsApp group:

👉 https://mtgtribe.com/group

{RISK}

{SIG}

#mtgtribe #websitetour #cryptoeducation
```

## WhatsApp (status or a message to a new member)

```text
Welcome to the MTG TRIBE 👑

✔️ This {dur} video shows you around the website, tap by tap: 👇

 👉 https://mtgtribe.com/dashboard

✔️ Then open the menu, tap income stream #1 and read its guide.

Let's Get This Crypto!

Crypto-Regards,
MTG 👑 | Your Digital Architect
mtgtribe.com
```
"""
open(sys.argv[2], 'w').write(md)
assert '\u2014' not in md and '\u2013' not in md
print('pack written,', len(CH), 'chapters, duration', dur)
