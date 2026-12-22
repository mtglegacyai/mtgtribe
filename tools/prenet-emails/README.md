# PRENET lead emails (MTG, 4 Dec 2026)

MTG: "a series of emails that they're going to get automatically over the next coming days and weeks and months ... teach me ... to send
a broadcast ... a Zoom call announcement or training." Short emails, the strongest call to action, his signature and mtgtribe.com.

- Runs inside his Google Sheet "PRENET Leads (Responses)" as Google Apps Script (`Code.gs`), sending from his own Gmail.
- Every email has the same shell: the greeting first, then ONE gold "Not registered yet?" card with the gold Create My Free PRENET Account
  button (MTG, 12 Dec 2026: never above the greeting, "a bit more intrusive"; `reg()` in sequence.py draws it where the message places it, and
  `buildEmail_` adds it after the message only when the message has none). Every button keeps its colour in every app (the colour sits on a
  table cell with `bgcolor`, and on the link). Tests: the Sheet menu "Send me emails 1 to 3 (test)". Note: tests sent through the Gmail
  connector lose all background colours (it strips them), so they are not a true picture. Then
  the four links in his order: the guide, his WhatsApp (+27 72 171 4626, a ready "I just joined PRENET" message), the official PRENET
  Telegram https://t.me/Prenetofficial_Global (announcements, the first project, marketing materials), the PRENET login (bookmark).
  Then his signature with mtgtribe.com, the free / not a promise of income line and "Reply STOP" (type STOP in the Unsubscribed column).
- Email 1, the welcome: `01-welcome.html` is the design reference; `Code.gs` builds the same email (checked side by side).
- Broadcasts (6 Dec 2026): MTG writes a new row in the Broadcasts tab (subject in C, message in D with paragraphs, Status E empty), then
  PRENET Emails > Test my broadcast draft (to him) > Send my broadcast draft (everyone; E says Sending, then Done). The pop-up "Quick broadcast"
  takes one paragraph only (Google's prompt box has one line). The greeting "Hi Name," is added, so a message never starts with Hi.
- A script lock (`locked_`) keeps the opt-in trigger, the hourly check and the menu from sending at the same moment.
- Free Gmail allows about 100 script emails a day: the rest wait, and the hourly check carries on by itself.
- The follow-up series (MTG approved Day 1 and Day 3 on 5 Dec 2026 and asked for the rest in one paste): Day 1 account check, Day 3 PRENET
  in 60 seconds (Explainer 1), Day 5 the 4 teams in plain words, Day 7 never start from zero (Explainer 2), Day 10 your link is your seat
  number, Day 14 what PRENET is and is NOT, Day 21 don't miss the first project. Counted from each lead's welcome, by the hourly check,
  never two within 20 hours. The explainer buttons play the vertical videos from R2 (`EXPLAINER_1`, `EXPLAINER_2`); swap in YouTube
  links when MTG posts them. A new email: add it to `SERIES` (it goes to everyone who has not had it yet, in order).

Setup (once, on a computer): open the Sheet > Extensions > Apps Script > replace Code.gs with this file > Save > choose `setup` > Run >
allow access (Advanced > Go to ... if Google warns, it is his own script) > reload the Sheet: the PRENET Emails menu appears.
Test with "Send me a test first", then "Send welcome to everyone waiting".

## The 21-email sequence (MTG, 12 Dec 2026)

"The first three ones must go out 3 days in a row ... make sure that they actually register and create their pre-net account ... Then ...
every other day ... each and every single one compelling ... include a video ... In total, I want to have 21 emails."
- Written by `sequence.py` (the words, the videos, the buttons): edit it there and run `python3 tools/prenet-emails/sequence.py`. It rewrites
  the SEQUENCE block in `Code.gs` and `sequence-preview.html` (all 21 as a lead sees them). Never edit the block in Code.gs by hand.
- Days after opt-in: 0 (welcome), 1, 2, then 4, 6 ... 38. The hourly check sends each when its day has come, never closer than 20 hours
  (emails 2 and 3) or 44 hours (from email 4). Leads already in the Sheet carry on from their "Series step" with the new emails.
- Emails 1 to 3 are about one thing, the PRENET account (opting in is not registering), with a green "I've Registered: Send MTG My Username"
  button (WhatsApp with the text ready). Every email after that: one lesson, one video (thumbnails `downloads/prenet-email/` in R2
  bitcoinwealth-media, made from each video's own thumbnail with a gold "WATCH · m:ss" pill), one clear action.
- Free Gmail sends about 100 script emails a day. Every lead gets about one email every other day, plus broadcasts: beyond roughly 150 active
  leads the daily allowance runs out and emails wait for the next day. A Google Workspace address sends about 1,500 a day.


## Super Saturday reminder (MTG, 19 Dec 2026)

"There is a presentation, a global presentation that takes place every Saturday at 3 p.m. South African time ... send the reminder to my email
list every Saturday at 8 a.m. South African time ... attend, be on time, and be ready to learn, to take notes, and encourage them to bring their
teams." In Code.gs: `SUPER_SATURDAY` (Zoom link https://us06web.zoom.us/j/7752643935, meeting ID 775 264 3935, 3:00 PM SA, 2:00 PM West Africa,
6:30 PM India, six weekly subjects in turn, the stop time 2:45 PM), `superSaturday()` (the weekly trigger, Saturday 8 AM Africa/Johannesburg;
Google runs it between about 8:00 and 8:15) queues a Broadcasts row `SSyyyyMMdd` and sends it in the usual design (event card with the Zoom
button, "how to get the most out of it": on time 10 minutes early, pen and notes, bring your team; then the gold card, the 4 links, the signature).
On Saturdays before 3 PM the follow-up series waits, so the reminder gets the day's Gmail allowance first; leads not reached by 2:45 PM are
skipped. Menu: Super Saturday: send me a test / turn on the weekly reminder (Sat 8 AM) / turn it off. MTG pastes the new Code.gs over the
old one, saves, reloads the Sheet, sends himself the test, then turns it on (once). 29 leads on 19 Dec 2026, well under the daily allowance.
