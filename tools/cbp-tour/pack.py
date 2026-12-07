"""Writes the ClickBaitPays site tour's posting pack (MTG's rule: every video comes with its posting kit), chapters from the timeline.

  python3 tools/cbp-tour/pack.py TIMELINE.json OUT/POSTING-PACK.md

Plain text in code blocks, his layout: label, blank line, 👉 link, blank line; no trailing slash; ✔️ bullets; his signature;
hashtags last. Laid out like the series' other packs (mtg-studio projects/clickbaitpays/videos/e7-is-it-legit/POSTING-PACK.md)."""
import json, sys

tl = json.load(open(sys.argv[1])); P = {p['id']: p for p in tl['paras']}
def mmss(t): t = int(t); return f'{t // 60}:{t % 60:02d}'
CH = [(0, 'How to use the ClickBaitPays guide'), (P['welcome']['t0'] - .3, 'Welcome'), (P['what']['t0'] - .3, 'What is ClickBaitPays?'),
      (P['outline']['t0'] - .3, 'In this video'), (P['start']['t0'] - .6, 'The home page'), (P['bar']['t0'] - .3, 'The 5 buttons at the bottom'),
      (P['scroll']['t0'] - .3, 'Scroll down the home page'), (P['updown']['t0'] - .3, 'The Up and Down buttons'), (P['dash']['t0'] - .3, 'Open the dashboard'),
      (P['board']['t0'] - .3, 'One topic per page, the arrows'), (P['first']['t0'] - .3, 'Your first 4 pages'), (P['menu']['t0'] - .3, 'The menu'),
      (P['groups']['t0'] - .3, 'Every group in the menu'), (P['more']['t0'] - .3, 'More From MTG: something to promote'),
      (P['copy']['t0'] - .3, 'Get This Website'), (P['tap']['t0'] - .3, 'Tap any page'), (P['good']['t0'] - .3, 'Good to know: any level, 3 campaigns'),
      (P['join']['t0'] - .3, 'Join free, and the way home'), (P['recap']['t0'] - .3, 'Recap'), (P['next']['t0'] - .3, 'Your next step')]
chap = '\n'.join(f'{mmss(max(0, t))} {n}' for t, n in CH)
SIG = "Let's Get This Crypto! 💪\n\nCrypto-Regards,\nMTG 👑 | Your Digital Architect"
RISK = '⚠️ ClickBaitPays is an advertising platform, not an investment. You are paid only for the ads you view. Nothing here is financial advice and nothing is guaranteed.'
dur = mmss(round(tl['total']))
N = 'cbp-tour-how-to-use-this-guide'

md = f"""# Posting pack: ClickBaitPays site tour, How to use this guide (9:16)

One edition ({dur}, `{N}.mp4`, vertical 9:16) for the website and for social. It shows no earnings figures: the only amounts are the
website copy offer (R1,000 or $50 in USDT). MTG's income streams are never named in the voice (the screen shows the menu as it was on
7 Dec 2026), so it stays true when they change.

Where it lives on the guide: the top of the dashboard (https://clickbaitpaysus.com/dashboard and mtgtribe.com/cbp/dashboard), first on the
Videos page. Post the full video everywhere (no short cut-downs on TikTok). It is vertical, so TikTok, Reels and WhatsApp status show it
full screen; on YouTube it is longer than 3 minutes, so it is a regular video, not a Short.

| File | Use it for |
|---|---|
| `{N}-thumbnail-1080x1920.jpg` | TikTok cover, Facebook Reel cover, WhatsApp status |
| `{N}-thumbnail-1280x720.jpg` | YouTube custom thumbnail |
| `{N}-thumbnail-1920x1080.jpg` | Big 16:9 copy |
| `{N}-thumbnail-1200x628.jpg` | Link previews |
| `{N}-thumbnail-1080x1080.jpg` | Square posts |
| `{N}-thumbnail-1080x1350.jpg` | Portrait posts |

---

## YouTube

**Title** (pick one; the first is written the way people search):

```text
How to Use the ClickBaitPays Guide: Find Anything in Seconds (Site Tour)
```

```text
ClickBaitPays Website Tour, Tap by Tap: Home Page, Dashboard and Menu
```

**Description:**

```text
New to ClickBaitPays? In this short tour I show you around my ClickBaitPays guide, tap by tap on a phone, so you can find any answer, video or tutorial in seconds.

📌 In this video:
✔️ What ClickBaitPays is: got a link? Get it seen.
✔️ The home page and the 5 buttons at the bottom
✔️ The Up and Down buttons
✔️ The dashboard: one topic per page, the arrows and your first 4 pages
✔️ The menu, like the contents page of a book
✔️ More From MTG and Get This Website
✔️ Good to know: start on any level, up to 3 campaigns at once

The guide's dashboard, with this video:

👉 https://clickbaitpaysus.com/dashboard

Join ClickBaitPays free (this is my referral link, so I become your sponsor; invited by someone else? use their link):

👉 https://clickbaitpays.me/join.php?ref=mtgtraffic

Join the MTG TRIBE on WhatsApp:

👉 https://mtgtribe.com/group

Telegram:

👉 https://t.me/mtgtribe

Facebook:

👉 https://facebook.com/mtgtribe

TikTok: @joinmtgtribe

Chapters:
{chap}

{RISK}

{SIG}

#ClickBaitPays #ClickBaitPaysTutorial #WebsiteTour #Traffic #AffiliateMarketing #OnlineBusiness #MTGTRIBE
```

**Pinned comment:**

```text
Start here 👇 Then tap Next, one page at a time.

👉 https://clickbaitpaysus.com/dashboard
```

**Settings:** Category Education. Not made for kids. Language English. Add to the "ClickBaitPays Explained" playlist, first in the list.
Custom thumbnail: the 1280x720 file. End screen: the Welcome video.

---

## TikTok

```text
POV: you just found ClickBaitPays and want to find everything in seconds 👆

✔️ The home page and its 5 buttons
✔️ The dashboard, one topic per page
✔️ The menu, your contents page
✔️ Your first 4 pages, in order

Full guide: clickbaitpaysus.com (link in bio)

ClickBaitPays is advertising, not an investment. Not financial advice.

#clickbaitpays #pov #websitetour #affiliatemarketing #onlinebusiness #tutorial
```

---

## Facebook

```text
New to ClickBaitPays? Watch this first 👇

I show you around my ClickBaitPays guide tap by tap, so you can find any answer, video or tutorial in seconds.

✔️ The home page and its 5 buttons
✔️ The dashboard and your first 4 pages
✔️ The menu, like the contents page of a book

Start here:

👉 https://clickbaitpaysus.com/dashboard

ClickBaitPays is an advertising platform, not an investment. Nothing here is financial advice.

{SIG}

#ClickBaitPays #WebsiteTour #AffiliateMarketing #MTGTRIBE
```

---

## WhatsApp

```text
New to ClickBaitPays? Start here 🎬

This {dur} video shows you around my guide, tap by tap: 👇

👉 https://clickbaitpaysus.com/dashboard

Then tap Next, one page at a time.

{SIG}
```
"""
assert '—' not in md and '–' not in md
open(sys.argv[2], 'w').write(md)
print('pack written,', len(CH), 'chapters, duration', dur)
