# PRENET lead emails (MTG, 4 Dec 2026)

MTG: "a series of emails that they're going to get automatically over the next coming days and weeks and months ... teach me ... to send
a broadcast ... a Zoom call announcement or training." Short emails, the strongest call to action, his signature and mtgtribe.com.

- Runs inside his Google Sheet "PRENET Leads (Responses)" as Google Apps Script (`Code.gs`), sending from his own Gmail.
- Every email has the same shell: the gold "Not registered yet?" box at the top (his referral link, MTG asked for it at the top), then
  the four links in his order: the guide, his WhatsApp (+27 72 171 4626, a ready "I just joined PRENET" message), the official PRENET
  Telegram https://t.me/Prenetofficial_Global (announcements, the first project, marketing materials), the PRENET login (bookmark).
  Then his signature with mtgtribe.com, the free / not a promise of income line and "Reply STOP" (type STOP in the Unsubscribed column).
- Email 1, the welcome: `01-welcome.html` is the design reference; `Code.gs` builds the same email (checked side by side).
- Broadcasts: menu PRENET Emails > New broadcast (subject, message; the shell is added). "Send me a test first" sends to MTG only.
- Free Gmail allows about 100 script emails a day: the rest wait, and the hourly check carries on by itself.
- Next: the follow-up series (days 2, 4, 7 and onwards), each one short, one idea, one call to action.

Setup (once, on a computer): open the Sheet > Extensions > Apps Script > replace Code.gs with this file > Save > choose `setup` > Run >
allow access (Advanced > Go to ... if Google warns, it is his own script) > reload the Sheet: the PRENET Emails menu appears.
Test with "Send me a test first", then "Send welcome to everyone waiting".
