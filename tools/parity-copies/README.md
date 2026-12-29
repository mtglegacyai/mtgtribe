# Copies of MTG's Parity page for his clients (MTG, 20 Dec 2026)

MTG: "create a template for the copies of my clients, of my Parity clients ... the template to have everything, all the videos, and get
updated accordingly when I update my original page ... on my step-by-step tutorial videos, which are using my voice, I want you to remove my
theme music ... remove my branding, like for instance, introducing myself ... the ending still should still be good ... but just remove my
Parity CTA text there, because now they mustn't contact me when they need help. They must contact the person who shared Parity with them ...
It also mustn't have my signature at the end of the video, even though it must still have a very compelling signature and all the popping
icons, emojis ... Just remove my personal branding, my links, and all that."

## How it works

- **One template, `parity/_build/copykit.py`.** It builds MTG's page once more with every video swapped for its copy cut, then puts in the
  client: their Parity invitation link on every Join button, their WhatsApp on every help button, their name and photo (or initial). It takes
  out everything of MTG (his name, number, link, photo, privacy page, the video pages, the structured data) and stops if anything is left.
  Every copy is `noindex` and never in a sitemap, so it never competes with MTG's page in search.
- **Hosted copies update themselves.** A client lives at `mtgtribe.com/parity/<slug>/` (`parity/_build/clients/<slug>.json`). Every run of
  `python3 parity/_build/build.py` rebuilds MTG's page and then every client copy from it, so the next publish of his page carries every change
  (new words, new sections, new videos) to every client. The videos play from media.mtgtribe.com like his.
- **Every video on the page is either clean or has a copy cut** (`CLEAN` and `COPY` in `parity/_build/build.py`). Clean: nothing of MTG in it
  (Parity's explainer, Why Now, Not Crypto Trading, Your First Week). Copy cut: the version the clients play. A new video on MTG's page that is in
  neither stops the copies from building, with a message saying which video needs its copy cut: nothing can reach a client with MTG's branding.
- **The client's face is everywhere MTG's is (21 Dec 2026).** MTG's page shows his photo in the top bar (40 pixels) and beside every WhatsApp
  link (the hero, the menu, "Stuck on a step?" under the 3 steps, the FAQ, the last card), with WhatsApp's mark on its corner: `face()` and `wav()` in build.py. On a copy every one of
  them is the client's photo (`photo-96.webp` and `photo-192.webp`, made from their picture) or their initial in a gold circle. copykit counts
  them (6 today) and stops when the number changes: a new face on MTG's page means that count goes up.
- **Slow connections (21 Dec 2026).** Every video has a light cut, `<name>-lite.mp4` (480p, about 300 kbps), made by `python3 tools/parity/lite.py`
  for MTG's videos and for every copy cut alike; where a visitor's browser reports a slow connection or Save-Data the players play it. A copy cut
  has its own light cut under its own name, so a copy can never play MTG's. After a new or rebuilt video: `python3 tools/parity/lite.py`, then
  `python3 tools/media/r2media.py sync`, then build.
- **Speed.** MTG's page and the hosted copies carry their scripts squeezed (terser, `build.minjs`); the copies are first built readable
  (`page(readable=True)`), a standalone copy stays readable because its builder may edit it.
- **The own-hosting export** (`python3 parity/_build/standalone.py <slug> [folder]`, `parity/_build/copies/<slug>.json`) is the same template in
  a folder that works on any host, every picture and video inside. It is a snapshot: make it again after MTG's page changes.

## The copy cuts of MTG's two voice tutorials (20 Dec 2026)

`client_cut.py KIT BUILD` makes the client cut of a tutorial from its published timeline (`KIT/stage/data.js`), keeping every paragraph's pace
and every pause. Out: "Hi, my name is MTG, Your Digital Architect. Thank you for taking the time to watch this video." (the video opens on its
cover and goes straight to "Well done ..."), the theme song (no music: "so they just play cleanly"), "Questions? Message me on WhatsApp, from
mtgtribe.com/parity.", "I'm MTG, Your Digital Architect," and the signature, address and socials on the end card. In: "Questions? Message the
person who shared Parity with you, on WhatsApp. They'll help you, step by step." (MTG Master Voice V3, one request, 1 credit: HeyGen library
"Parity tutorials client CTA line", item ce8e8a14-1d68-480d-8258-aaf941f827b5). Kept: Well done, every step, the recap, This video is for every
team, We learn best when we teach others, It pays to pay attention and take ACTION, education not advice, "Thank you for watching to the end.
You are the best, and I'll see you in the next one.", the hearts, and a popping end card (Proof of payment, Done right / Your account,
Protected, five emojis popping, "Questions? Ask the person who shared Parity with you").

| Video | MTG's page | Client copies |
|---|---|---|
| Proof of payment | `parity-arbitrage-proof-of-payment-deposit-tutorial*.mp4`, 2:11 | `parity-arbitrage-proof-of-payment-client*.mp4`, 2:04 |
| 2FA setup | `parity-arbitrage-2fa-setup-tutorial*.mp4`, 2:35 | `parity-arbitrage-2fa-setup-client*.mp4`, 2:28 |
| Deposit from Binance | `how-to-deposit-on-parity-arbitrage-from-binance*.mp4`, 4:01 | `parity-arbitrage-deposit-tutorial-client*.mp4`, 3:55 |
| Build Your Team Of Ten (16:9) | `how-to-build-a-parity-arbitrage-team*.mp4`, 4:56 | `how-to-build-a-parity-arbitrage-team-client*.mp4`, 4:52 (`tools/parity-explainers/lead09/client.py`) |
| What is a prediction market? | the page cut, 3:02 | the neutral cut, 2:56 |
| Everybody Sees The Game | the page cut, 2:08 | the neutral cut, 1:57 |
| The compensation plan | the page cut, 4:46 | the neutral cut, 4:43 |

The stage of each tutorial plays the client cut with `window.NEUTRAL` (make_data.py with `NEUTRAL=1`). Checked: speech to text hears every
word and none of MTG's name or address; -14 LUFS, true peak -1.5 dB.

```bash
B=<work folder>   # proof.wav, proof.json (R2 prenet-media parity-proof/2026-12-15-voice.*), new.wav (HeyGen item 3fb4a433-ebb6-4851-a368-14327a8c6856), cta.wav, cta.json
python3 tools/parity-copies/client_cut.py tools/parity-proof $B          # $B/parity-proof/timeline_c.json, voice_c.wav
cp -r tools/parity-proof/stage $B/parity-proof/stage && (cd tools/parity-proof && NEUTRAL=1 python3 make_data.py $B/parity-proof/timeline_c.json $B/parity-proof/stage/data.js)
(cd tools/parity-proof && node render.js $B/parity-proof/stage $B/parity-proof/frames 3)
(cd tools/parity-proof && python3 mix.py $B/parity-proof/timeline_c.json $B/parity-proof/frames/sfx.json none $B/parity-proof/mix.wav $B/parity-proof/voice_c.wav)
# then the limiter and the two encodes of tools/parity-2fa/README.md; the 2FA kit the same, with screens.py for stage/scr first
```

When MTG makes a new tutorial in his voice, its copy cut is made the same way before the page goes live (or the copies stop building), and it
goes into `COPY` with its file, length and poster.

## A new client (from the order form, mtgtribe.com/paritycopy)

The form opens WhatsApp to MTG with the client's name, Parity invitation link, WhatsApp number, photo choice and who sent them. MTG forwards it
(and the photo, if any). Then:

1. `parity/_build/clients/<slug>.json`: the slug is their first name in small letters (anne; a second Anne: anne2), letters and numbers, 3 to 24.
   ```json
   {"name": "Anne", "ref": "https://parity.club/join?ref=THEIRCODE", "whatsapp": "27821234567", "photo": "photos/anne.jpg", "team": "Anne"}
   ```
   `photo` is optional (a square picture works best, 192 pixels or more, the face filling most of it: it shows at 40 to 44 pixels), kept in `parity/_build/clients/photos/` (never on the website itself); without it, their
   initial shows in a gold circle. `name` is 12 letters or less (it sits in the top bar; the builder hides it on screens too narrow for it).
2. `python3 parity/_build/build.py`: MTG's page, then every client copy. It prints each copy and stops if anything of MTG is left.
3. Check the copy (phone width, Join and WhatsApp buttons; `PAGE=/parity/<slug>/ node tools/parity/qa/buttons-fit.js` and `faq.js` with a
   local server on port 8765), merge main, PR, merge, check `https://mtgtribe.com/parity/<slug>/` live.
4. Give MTG the link and a short message for the client.

A demo client starts with `_` (`clients/_thandi.json`): built only with `PARITY_COPY_DEMO=1`, for the private preview, never published.

## The Team Room (29 Dec 2026)

Every client copy also gets its own Team Room at mtgtribe.com/parity/<slug>/team-room/ (`copykit.team_room()`, drawn by `parity/_build/team.py`): their name, face,
WhatsApp number, invitation link and link preview, the client cuts of the videos, nothing of MTG. A video in `build.OWN` leaves the room's tasks and list by itself.
