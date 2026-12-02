# PRENET capture page (mtgtribe.com/prenet, MTG, 2 Dec 2026)

MTG: "I want to capture the leads ... name, email address, and cell phone number ... put them on the Google form so that it
can help me to automatically follow up with them ... when they opt in, then they must automatically get redirected to ...
my referral link." It is advertised on ClickBaitPays.

## What the page does

1. PRENET's two official videos in the laptop player: the 1:33 teaser in the hero, the 2:54 intro further down.
2. Every button scrolls to the form ("Claim My Free Place"). The form asks for first name, email and WhatsApp number (a
   country picker that guesses the country from the time zone, then the language, then South Africa), an optional "add me
   to the WhatsApp group" box and a required consent box (POPIA: email and WhatsApp about PRENET, unsubscribe any time).
3. On submit it sends six answers to MTG's Google Form, shows "You're In, Name!", counts down 5 seconds and opens
   https://prenet.world/ref/mtg (REF in the builder), so the visitor registers with MTG as sponsor. "Wait, Let Me Stay On
   This Page" stops the countdown. A returning visitor sees "Welcome Back" instead of the form (`?new` shows the form).
4. A hidden honeypot box stops simple robots. If Google cannot be reached it tries a beacon; if the phone is offline it
   says so and keeps the details in the form.

## Files

- `prenet/_build/build.py` (words, videos, FAQ, structured data, sitemap entry), `prenet.css`, `prenet.js`.
- `python3 prenet/_build/build.py` writes `prenet/index.html` and its `sitemap-home.xml` entry. It **stops until the Google
  Form is connected** (FORM), so no lead can be lost on the live site.
- `PN_PREVIEW=1 python3 prenet/_build/build.py <dir>` writes the private preview copy (relative links, no outer document);
  copy the light videos into `<dir>/media/` (made with ffmpeg: teaser 960 px CRF 29, intro 854 px CRF 30, both under 10 MB).
- `tools/prenet/covers.py` draws the two 16:9 covers and the social preview from `src/` (stills from the videos, the logo
  from PRENET's presentation).
- Videos: Cloudflare R2 bucket `bitcoinwealth-media` (Mtglegacyai account), folder `prenet/`, served at
  https://media.bitcoinwealthpays.com/prenet/ : `prenet-teaser.mp4` (720p), `prenet-teaser-1080p.mp4`, `prenet-intro.mp4`,
  `prenet-intro-1080p.mp4` (uploaded 2 Dec 2026, size and MD5 checked). The raw files stay in the private bucket `prenet-media`.

## Connecting MTG's Google Form (before go-live)

1. MTG makes a Google Form with six **Short answer** questions, none set to Required (the page checks everything):
   First name, Email, WhatsApp number, WhatsApp group, Source, Consent. Settings: no sign-in, do not collect email
   addresses (the page sends its own Email answer). Responses: Link to Sheets.
2. From the form's public link (`.../viewform`), read each question's `entry.<number>` (the page source lists them in
   `FB_PUBLIC_LOAD_DATA_`, or use "Get pre-filled link"). The form's address with `/formResponse` at the end is `action`.
3. Fill `FORM` in `build.py`, build, and send one test with a real email; check the row lands in the Sheet.

## Go-live checklist

`python3 prenet/_build/build.py`, then `tools/qa/hscroll.js` (0 problems), `PAGES=/prenet/ tools/qa/player-check.js`
(0 failures), `python3 tools/og/check_og.py`, one real test lead, an `llms.txt` line, merge main, PR, merge, check the live
page and the redirect. Then point the PRENET buttons on the dashboards to mtgtribe.com/prenet if MTG wants every
PRENET visitor to pass through the form.

## Checked on 2 Dec 2026 (preview build)

hscroll 0 of 36 views, player-check 378 checks 0 failures, check_og 131 pages OK, Impeccable 0 quality findings at
360 and 1280 px, the form flow (errors, email typo fix, phone formats for ZA, IN and NG, saving, confirmation, countdown,
return visit) and a live-mode test that sent the six answers to a stand-in form address and opened prenet.world/ref/mtg.
