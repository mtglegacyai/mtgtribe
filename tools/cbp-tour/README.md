# The ClickBaitPays site tour, "How to use this guide" (MTG, 7 Dec 2026)

MTG: "do the site tour video and publish it too, don't wait for my approval on this one". The tour at the top of the guide's
dashboard (clickbaitpaysus.com/dashboard and mtgtribe.com/cbp/dashboard), video key `tour` in `cbp/_build/build.py`. Built like the
MTG TRIBE tour (`tools/site-tour`, live since 4 Dec 2026): 9:16, the real guide filmed frame by frame on a phone, MTG Master Voice V3
(one request), rings and taps on his words, the ClickBaitPays series ending (`tools/cbp/VIDEOS.md`: save and share, the two signature
lines, the series quote "One ad. The right person. The right time.", not financial advice, one thank you, massive action, YOU ARE THE
BEST, Crypto-Regards, the end card), "They Call Me MTG" in the last 51.36 s. MTG's income streams are never named in the voice.

## Files

| File | What it does |
|---|---|
| `script.py` | The 35 paragraphs and `TTS_TEXT` (spoken forms: "Click Bait Pays", "clickbait pays us dot com", "U S D T", amounts in words) |
| `timeline.py` | `real OUT.json VOICE.json`: HeyGen's word times, plus `HOLD` (screen time) after each paragraph |
| `shots.py` | The phone's shot list tied to his words: the home page, Up and Down, the dashboard, the menu, the Compensation Plan page, home |
| `record.js` | Records the guide frame by frame (390 x 644 at 3x) from a local copy of clickbaitpaysus.com; shows the tour's own card as it is once live |
| `make_data.py` | `stage/data.js`; `DISP` turns the spoken forms back in the captions (ClickBaitPays, clickbaitpaysus.com, USDT, R1,000, $50, digits) |
| `stage/` | The 1080 x 1920 compositor in the ClickBaitPays colours (cyan and pink on deep purple, Orbitron and Poppins), MTG gold for his signature |
| `render.js`, `place_voice.py`, `mix.py` | Unchanged from `tools/site-tour` |
| `thumb/thumb.html`, `thumb/shoot.js` | Every thumbnail and the website's 9:16 pop-up cover (`poster`: the band y 780 to 1140 clear) |
| `pack.py` | The posting pack, chapters from the timeline |

## Build

```bash
B=<scratchpad>/t19/build; T=tools/cbp-tour
python3 $T/script.py $B/tts.txt          # HeyGen create_speech: MTG Master Voice V3, no model, with timestamps, one request
#   words to $B/voice.json as {"words": [[word, start, end], ...]} ("once-off" and "no-brainer" come back as two words: join them), audio to $B/voice.wav
python3 $T/timeline.py real $B/timeline.json $B/voice.json
python3 $T/shots.py $B/timeline.json $B/screen.json
(cd /home/user/clickbaitpays && python3 -m http.server 8767 --bind 127.0.0.1 &)
node $T/record.js $B/screen.json $B/rec http://127.0.0.1:8767 FROM TO      # 4 parts in parallel; then merge overlay_*_*.json to overlay_all.json
python3 $T/make_data.py $B/timeline.json $B/screen.json $B/rec/overlay_all.json $T/stage/data.js
#   $B/stage: links to stage/* and rec -> $B/rec
node $T/render.js $B/stage $B/frames 4
python3 $T/place_voice.py $B/timeline.json $B/voice.wav $B/voice_placed.wav
python3 $T/mix.py $B/timeline.json $B/frames/sfx.json THEME.mp3 $B/mix.wav $B/voice_placed.wav
```

The voice take (7 Dec 2026, 4:07, 799 words matching the script word for word) is kept privately in mtg-studio,
`projects/clickbaitpays/videos/tour-how-to-use-this-guide/voice/`. When the guide changes a lot, re-record the screen and render again
with that take: no new credits. A new voice is only needed when the words change.

## Status: live since 7 Dec 2026

4:24, `site-tour.mp4` (720 x 1280) and `site-tour-1080p.mp4` (1080 x 1920) on Cloudflare R2 (media.clickbaitpaysus.com/videos/).
On the dashboard as a wide cover in the laptop (`assets/v/tour.webp`); it plays in the pop-up's phone (`assets/v/tour-v.webp`).
