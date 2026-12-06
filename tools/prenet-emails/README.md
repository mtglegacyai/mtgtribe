# PRENET lead emails (MTG, 4 Dec 2026)

MTG: "a series of emails that they're going to get automatically over the next coming days and weeks and months ... teach me ... to send
a broadcast ... a Zoom call announcement or training." Short emails, the strongest call to action, his signature and mtgtribe.com.

- Runs inside his Google Sheet "PRENET Leads (Responses)" as Google Apps Script (`Code.gs`), sending from his own Gmail.
- Every email has the same shell: the gold "Not registered yet?" box at the top (his referral link, MTG asked for it at the top), then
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
