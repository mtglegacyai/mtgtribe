# How to deposit on Parity: MTG's real $1,000 deposit (MTG, 20 Dec 2026)

MTG sent his 15:50 screen recording of funding his Parity account with $1,000 USDT from Binance, narrated, with the brief inside it:
"you are going to edit it accordingly and make it so that it's not this long and it doesn't include all the fluff ... It just goes
through to the point and shows them exactly how to do what I'm doing and explain all the important parts and details that they need to
know ... be very very careful because the transactions are not reversible ... and be very patient", "Obviously you're going to hide
what doesn't need to be visible". The same day he sent two screenshots of the deposit credited ($1,000.00 trading total, the deposit in
Recent activity): "add that bit onto this video and just remind them what happens after making a deposit ... based on the video we did
about what happens next".

9:16, 4:10 (4:01 until 21 Dec 2026, when Parity's new minimums added "Adding more later? ... from $250": take `more`), MTG Master Voice V3, the tutorial look and formula of `tools/parity-proof/` and `tools/parity-2fa/`: the Parity disc cover
("How to Deposit on Parity", "My real $1,000 deposit, step by step"), greeting, Well done, the letter with no return address (crypto
can't be called back, so we check everything twice), "In this video" (3 moves), the pause line, 10 steps (1 to 4 on Parity, 5 to 9 in
Binance, 10 back on Parity), the two habits, his credited $1,000, what happens next (Day 1 posted, Day 2 trades, Day 3 results, the 7 PM
Panama cutoff, "Awaiting first report" is normal), recap, Questions (WhatsApp MTG on mtgtribe.com/parity), every team, We learn best, It
pays, education not advice, thank you, the end card. The theme song carries "Let's Get This Crypto!" in the last 51.36 s.

**The phone shows his real screens**, as masked stills (`screens.py`): 28 moments of the recording and his two screenshots. Hidden in every
frame: his name and Member ID (calm "Your name", "Your ID" labels), his Binance balances ("Hidden"), his recent Binance addresses, his
deposit QR code ("Your own QR code": nobody may scan his QR and pay into his account), his deposit address and the transaction hash
(only the first and last characters, which is what the video teaches people to check), the screen recorder's timer, the status bar of
the screenshots. His deposit amounts show ($1,000 sent, $1,001 with Binance's fee, $1,000.00 credited): they are the lesson and the proof.
Binance's History screen is not in the recording (Binance blacks it out), so step 9 is a card drawn in code. The address type he chose
in Binance's questions is shown but never named: the voice says "answer Binance's questions honestly".

**Voice:** one V3 request of 27 new paragraphs (2,713 characters, 479 words, 162.2 s): HeyGen library "Parity deposit tutorial MTG new
lines" (item b22f143c-c6b4-491f-8089-ac5815aa320a). Banked from the proof of payment take (HeyGen "Speech 2026-12-15 16-52.wav", item
a947a4e9-89b6-4368-bdb7-2c2a38b31425): the greeting, the pause line, the gas line, "It starts with 0x ... TxID", "not a password", the two
habits and the whole ending. Every word of the take and of the final mix checked in speech to text (faster-whisper medium.en).

## Files
| File | What it does |
|---|---|
| `script.py` | 39 paragraphs; `BANKED` are the proof take's; `[display|spoken]` markup and `SAY` (the proof take's spoken forms, plus BSC, QR, Web3, 7 PM) |
| `screens.py` | `RECORDING.mp4 OUT_DIR [SHOTS_DIR]`: the masked stills (`STILLS`, `MASKS`; `EXTRA` for the two screenshots) and a contact sheet |
| `timeline.py` | `real OUT.json NEW_VOICE.json`: both takes on one timeline, `HOLD` for the screen |
| `place_voice.py`, `mix.py`, `make_data.py`, `render.js` | as in `tools/parity-2fa/` |
| `stage/` | `stage.html` (the phone shaped to his 590 x 1280 screen, two camera layers), `deposit.js` (`SHOTS` with zoom, `RINGS`, `TAPS`, `DRAGS`, notes, steps) |

## Build
```bash
B=<build folder>   # new.wav and new_voice.json (create_speech with_timestamps; hyphenated words joined), proof.wav, theme.mp3 (HeyGen asset aef5170534fa4430b6789ea5cd7335c0)
python3 screens.py <his recording>.mp4 $B/scr <folder with top.jpg and details.jpg> && ln -sfn $B/scr stage/scr
python3 timeline.py real $B/timeline.json $B/new_voice.json
python3 make_data.py $B/timeline.json stage/data.js
node render.js stage $B/frames 4          # 7,248 frames
python3 place_voice.py $B/timeline.json $B/new.wav $B/proof.wav $B/voice_placed.wav
python3 mix.py $B/timeline.json $B/frames/sfx.json $B/theme.mp3 $B/mix.wav $B/voice_placed.wav
ffmpeg -i $B/mix.wav -af "aresample=192000,alimiter=limit=0.776:attack=1:release=40:level=disabled,aresample=48000" $B/mix_lim.wav
ffmpeg -framerate 30 -i $B/frames/f%05d.jpg -i $B/mix_lim.wav -c:v libx264 -crf 20 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart -shortest OUT-1080p.mp4
ffmpeg -i OUT-1080p.mp4 -vf scale=720:1280:flags=lanczos -c:v libx264 -crf 24 -preset slow -c:a aac -b:a 128k -movflags +faststart OUT.mp4
```
His recording and screenshots are not in the repository (the recording is on his Google Drive). The masked stills and the finished
files are kept privately on R2 (`prenet-media/parity-deposit/`).

## On his page (MTG, 20 Dec 2026: "Put it live on my Parity page")
`VIDEOS['deposit']` in `parity/_build/build.py`: `parity/media/how-to-deposit-on-parity-arbitrage-from-binance{,-1080p}.mp4`, poster
`parity/img/how-to-deposit-on-parity-arbitrage-from-binance-poster.webp` (the cover frame). It plays in the pop-up phone from step 3 ("Watch My Real
Deposit"), the eligibility card ("Watch How To Deposit") and the FAQ "How do deposits and withdrawals work?". Its own page:
/parity/videos/how-to-deposit-on-parity-arbitrage/ (`SLUG`, `ORDER`, `PAGES`, `ART` in `watch.py`; covers by `tools/parity/covers.py watch deposit hub`).

**The client cut** (the copies of his page, `COPY['deposit']`): 3:55, `parity/media/parity-arbitrage-deposit-tutorial-client{,-1080p}.mp4`, poster
`parity-arbitrage-deposit-tutorial-client-poster.webp`: no greeting with his name, no theme song, "Questions? Message the person who shared Parity with
you, on WhatsApp", no signature, the popping end card ("Your deposit / Done right"). Made with `tools/parity-copies/client_cut.py tools/parity-deposit
BUILD` (BUILD holds proof.wav, proof.json, cta.wav, cta.json and this kit's new.wav), then the stage with `NEUTRAL=1 make_data.py`, `render.js`,
`mix.py ... none`, the limiter and the encodes above. Speech to text hears every word and no MTG.
