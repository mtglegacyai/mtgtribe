# Parity 2FA tutorial in MTG's voice (MTG, 20 Dec 2026)

MTG: "Find the Turn On 2FA video from my Parity page, replace the voice in it with mine, and edit it as if I am the one who did it in
the first place like the one titled 'Submit Your Proof Of Payment' tutorial video." 9:16, 2:35, MTG Master Voice V3. It replaces
Parity's own 53 second 2FA video (`parity/media/parity-arbitrage-2fa-setup-google-authenticator*.mp4`, which stays for builders' copies).

The look and the formula are the proof of payment tutorial's (`tools/parity-proof/`, its stage copied): the Parity disc cover
("Turn on 2FA"), greeting, Well done, the second lock on the door, "In this video" (3 moves), the pause line, 6 steps with the step
band, Login 2FA (optional), Two smart habits, recap, Questions (WhatsApp MTG on mtgtribe.com/parity), every team, We learn best, It
pays to pay attention, education not advice, thank you, the end card. The theme song carries "Let's Get This Crypto!" in the last
51.36 s; MTG never says it.

**The phone shows Parity's own screens**, from Parity's video, frame by frame (`screens.py`), played shot by shot (`SHOTS` in
`stage/twofa.js`) so every tap in Parity's video lands on the word that names it, with MTG's lime rings, tap dots and chips on top.
Masked in every frame (MTG's rule: hide all personal and sensitive data): the demo name ("Alex") and email address, the QR code, the
setup key, the eight backup codes, and the dashboard behind the pop-ups. The dashboard with its demo balance is never shown: the
frames between Log in and the 2FA pop-up are a crossfade (`TRANS`), so no balance can look like MTG's. The six-digit code stays:
it is the step being taught, and it expires in thirty seconds.

**Voice: one request of new lines plus banked lines.** The greeting, the pause line and the whole ending (Questions to "see you in
the next one") come from the proof of payment take (HeyGen library "Speech 2026-12-15 16-52.wav", item
a947a4e9-89b6-4368-bdb7-2c2a38b31425; word times from `tools/parity-proof/stage/data.js`). The new lines (1,737 characters, 325
words) are one V3 request: HeyGen library "Parity 2FA tutorial MTG new lines" (item 3fb4a433-ebb6-4851-a368-14327a8c6856): the
balance went from 499 to 498 credits. Every word checked in speech to text (Parakeet TDT 0.6b v3 in HeyGen's sandbox, one window per
paragraph; a word it drops in a long window is checked again in a short one). The final AAC sound is limited to true peak -1.8 dB or
lower (the mix's -1.5 rose to -1.3 in AAC), still -14.0 LUFS.

## Files
| File | What it does |
|---|---|
| `script.py` | 23 paragraphs; `BANKED` are the proof take's; `[display|spoken]` markup and `SAY` (2FA is said two F A, QR Q R) |
| `timeline.py` | `real OUT.json NEW_VOICE.json`: both takes on one timeline, each paragraph with its take's own pace, `HOLD` for the screen |
| `place_voice.py` | cuts each take only between its own paragraphs, at the quietest 20 ms, and places them |
| `mix.py` | the proof video's mix: voice -16 LUFS, the four sounds, the theme song in the last 51.36 s, -14 LUFS, true peak -1.5 |
| `make_data.py` | `stage/data.js`: the timeline and the caption chunks |
| `screens.py` | `SOURCE.mp4 stage/scr`: Parity's screens, cropped, masked, 624 x 1340, one JPEG per source frame |
| `stage/` | `stage.html` (the proof video's look, the phone shaped to Parity's screens), `twofa.js` (every element a function of time) |
| `render.js` | `node render.js stage OUT [WORKERS]`; `FRAMES=a:b` renders a part; `PUPPETEER=` and `CHROME=` use puppeteer-core and a Chrome elsewhere |

## Build
```bash
B=<build folder>   # new.wav and new_voice.json (create_speech with_timestamps; hyphenated words joined), proof.wav, theme.mp3 (HeyGen asset aef5170534fa4430b6789ea5cd7335c0)
python3 timeline.py real $B/timeline.json $B/new_voice.json
python3 make_data.py $B/timeline.json stage/data.js
python3 screens.py parity/media/parity-arbitrage-2fa-setup-google-authenticator-1080p.mp4 stage/scr
node render.js stage $B/frames 2          # 4,638 frames; in HeyGen's sandbox: FRAMES=0:1600, 1600:3200, 3200:4638
python3 place_voice.py $B/timeline.json $B/new.wav $B/proof.wav $B/voice_placed.wav
python3 mix.py $B/timeline.json $B/frames/sfx.json $B/theme.mp3 $B/mix.wav $B/voice_placed.wav
ffmpeg -i $B/mix.wav -af "aresample=192000,alimiter=limit=0.776:attack=1:release=40:level=disabled,aresample=48000" $B/mix_lim.wav   # AAC keeps true peak under -1.5
ffmpeg -framerate 30 -i $B/frames/f%05d.jpg -i $B/mix_lim.wav -c:v libx264 -crf 20 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart -shortest parity/media/parity-arbitrage-2fa-setup-tutorial-1080p.mp4
ffmpeg -i parity/media/parity-arbitrage-2fa-setup-tutorial-1080p.mp4 -vf scale=720:1280:flags=lanczos -c:v libx264 -crf 24 -preset slow -c:a aac -b:a 128k -movflags +faststart parity/media/parity-arbitrage-2fa-setup-tutorial.mp4
```
`stage/scr/` is not kept in the repository (109 MB): `screens.py` makes it again in about a minute.

## The client cut (MTG, 20 Dec 2026)
The copies of his Parity page play the client cut of this video (2:28, `parity/media/parity-arbitrage-2fa-setup-client*.mp4`): no greeting with
his name, no theme song, the questions go to the person who shared Parity, a popping end card with no signature. How: `tools/parity-copies/README.md`.
