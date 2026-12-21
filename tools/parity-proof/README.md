# Parity proof of payment tutorial (MTG, 15 Dec 2026)

MTG: "create a short tutorial video to demonstrate how to send proof of payment ... make that section smaller because you'll just put a
similar play button like the one for the 2FA video. You'll put the same button in the FAQ as well." 9:16, 2:11, MTG Master Voice V3 (one
request, 1,925 characters, 363 words, every word heard right in speech to text). It plays in the pop-up phone on mtgtribe.com/parity
(step 3 "Watch How (2:11)" and the FAQ "How do I submit my proof of payment?"); `VIDEOS['proof']` in `parity/_build/build.py`.

The locked tutorial formula (`.claude/skills/mtg-tutorial-video/`): greeting, well done, "In this video" (3 moves), pause line, 6 steps with
the step band, the "Good to know" habits, recap, questions (WhatsApp MTG on mtgtribe.com/parity), "This video is for every team", the
signature ending (We learn best when we teach others, It pays to pay attention, education not advice, thank you, end card with
mtgtribe.com/parity and his socials). Parity's mark in the gold disc where MTG's photo would be (no photo). The theme song carries
"Let's Get This Crypto!" in the last 51.36 s; MTG never says it.

**No screen recording exists**, so the phone shows Parity's Funds page drawn in `stage/stage.html` from MTG's screenshot of 15 Dec 2026, with
its exact words: the Funds tab and the seven bottom tabs, "Network gas is paid in that chain's native coin.", the lock line, Amount sent / to
send, Transaction hash (0x...), the keep-your-receipt line, Submit payment for verification, BEFORE YOU SEND / The right token. What we have
not seen (the wallet access button's own label, the rest of the dashboard, the deposit address) is grey bars, never invented words. The
wallet screen in step 4 is a neutral example, marked EXAMPLE, with a sample hash. **If MTG records his Funds page**, replace the drawn
screens with his recording (mask the deposit address and his balances) and render again with the same voice: no new credits.

## Files
| File | What it does |
|---|---|
| `script.py` | 21 paragraphs (one per pause); `[display|spoken]` markup and `SAY` (USDT is said U S D T, ERC20 E R C twenty, 0x zero x, TxID T X I D) |
| `timeline.py` | `real OUT.json VOICE.json`: HeyGen's word times plus a pause per paragraph (`HOLD`) |
| `place_voice.py`, `mix.py` | as in tools/site-tour: each paragraph at its time; voice -16 LUFS, the four sounds, the song, -14 LUFS, true peak -1.5 |
| `make_data.py` | `stage/data.js`: the timeline and the caption chunks (what people read) |
| `stage/` | `stage.html` (look, phone, Parity's screens), `proof.js` (every element a function of time), `icons.js` + `icons-extra.js` |
| `render.js` | `node render.js stage OUT [WORKERS] [t1,t2,...]` (file:// page; fonts through the proxy) |

## Build
```bash
B=<build folder>   # voice.wav + voice.json from the V3 take (create_speech with_timestamps), theme.mp3 (HeyGen asset aef5170534fa4430b6789ea5cd7335c0)
python3 timeline.py real $B/timeline.json $B/voice.json
python3 make_data.py $B/timeline.json stage/data.js
node render.js stage $B/frames 6
python3 place_voice.py $B/timeline.json $B/voice.wav $B/voice_placed.wav
python3 mix.py $B/timeline.json $B/frames/sfx.json $B/theme.mp3 $B/mix.wav $B/voice_placed.wav
ffmpeg -framerate 30 -i $B/frames/f%05d.jpg -i $B/mix.wav -c:v libx264 -crf 20 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart -shortest parity/media/parity-proof-of-payment-1080p.mp4
ffmpeg -i parity/media/parity-proof-of-payment-1080p.mp4 -vf scale=720:1280 -c:v libx264 -crf 24 -preset slow -c:a copy -movflags +faststart parity/media/parity-proof-of-payment.mp4
```
Then the poster (`parity/img/parity-proof-poster.webp`, frame 0), `python3 tools/media/r2media.py sync`, and `python3 parity/_build/build.py`.
The voice take is kept privately in R2 (`prenet-media/parity-proof/`): `2026-12-15-voice.wav`, `-voice.json`, `-timeline.json`.

## The neutral version (MTG, 18 Dec 2026: "Make the neutral version of the proof of payment video")
For builders' copies of the page: MTG's voice, but never his name, music, signature, logo, address or socials. Made from the same V3 take,
no new credits: `neutral.py` cuts the take to `NEUTRAL_PLAN` in script.py (out: "my name is MTG, Your Digital Architect", the WhatsApp line
with his address, "We learn best ...", "It pays to ...", "You are the best. I'm MTG ..."; the greeting becomes "Hi, thank you for taking the
time to watch this video."), and the stage's neutral mode (`window.NEUTRAL`, written by make_data.py with NEUTRAL=1) shows "Parity, Step By
Step" in the header, no name in the greeting, no WhatsApp, "We learn best" or "It pays" scenes, a plain thank you, and an end card with no
address or socials. The closing music is the soft track of the white-label MoveMint videos (`tools/movemint-neutral/compose_soft.py`), 2 dB
under the theme song's level. 2:06; files `parity/media/parity-proof-of-payment-neutral*.mp4`, poster `parity/img/parity-proof-neutral-poster.webp`.
Checked: speech to text hears none of his branding, every step intact, -14 LUFS, true peak -1.5 dB.
```bash
python3 neutral.py $B                                   # voice_n.wav, voice_n.json
NEUTRAL=1 python3 timeline.py real $B/timeline_n.json $B/voice_n.json
NEUTRAL=1 python3 make_data.py $B/timeline_n.json $B/n/stage/data.js      # $B/n/stage: a copy of stage/
node render.js $B/n/stage $B/n/frames 6
NEUTRAL=1 python3 place_voice.py $B/timeline_n.json $B/voice_n.wav $B/n/voice_placed.wav
python3 ../movemint-neutral/compose_soft.py $B/n/soft_raw.wav   # then 2 dB under the theme's loudness: soft.wav
python3 mix.py $B/timeline_n.json $B/n/frames/sfx.json $B/n/soft.wav $B/n/mix.wav $B/n/voice_placed.wav
```

## The client cut (MTG, 20 Dec 2026)
The copies of his Parity page now play the client cut, made by `tools/parity-copies/client_cut.py` from this video's own timeline (README there):
no greeting with his name, no theme song, "Questions? Message the person who shared Parity with you, on WhatsApp. They'll help you, step by
step.", We learn best and It pays kept, a popping end card with no signature. 2:04, `parity/media/parity-arbitrage-proof-of-payment-client*.mp4`.
The 18 Dec neutral cut above stays in parity/media but no copy plays it any more.
