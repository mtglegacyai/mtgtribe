# The ClickBaitPays calculator tutorial, "How to use the calculator" (MTG, 8 Dec 2026)

MTG: "I want people to know exactly how to use that calculator. And I don't want to skip anything ... show it from level 1 all the
way to level 7 ... the benefits, the potential ... especially when it's supplemented with staggering campaigns." 9:16, 7:44, the real
calculator (clickbaitpaysus.com/calculator) filmed tap by tap on a phone, MTG Master Voice V3, the ClickBaitPays series ending
(`tools/cbp/VIDEOS.md`), "They Call Me MTG" in the last 51.36 s. Built from the site tour kit (`tools/cbp-tour`).

## Files

| File | What it does |
|---|---|
| `script.py` | 55 paragraphs. Markup `[display\|spoken]` gives the words the voice says ($1,320 is "one thousand three hundred and twenty dollars"); `SAY` adds Click Bait Pays, clickbait pays us dot com, U S D T. `spoken()` is the HeyGen text, `tokens()` drives the captions. It refuses a $ or an amount of 1,000+ in digits in the voice text |
| `timeline.py` | `real OUT.json VOICE.json`: HeyGen's word times (spoken words), plus `HOLD` after each paragraph |
| `shots.py` | The phone's shot list on his words, plus `sets` (the calculator's answers from each moment) and `hide` (full-screen scenes over the phone). The calculator's "today" is fixed at Monday 4 January 2027 |
| `record.js` | Records the calculator frame by frame (390 x 644 at 3x) from a local copy of clickbaitpaysus.com; applies `sets` on the real page, so every figure is the calculator's own; the date box in South African order (11/01/2027) |
| `make_data.py` | `stage/data.js`; captions show what people read ($1,320, USDT, R1,000) from `script.tokens` |
| `stage/` | The compositor: the opening, the map app picture, the phone with steps, the Did you know chart, the staggering week grid, the series ending; end card clickbaitpaysus.com/calculator |
| `render.js`, `place_voice.py`, `mix.py` | Unchanged from `tools/cbp-tour` |

## Build

```bash
B=<scratchpad>/calc; T=tools/cbp-calculator
python3 $T/script.py $B/tts.txt          # HeyGen: MTG Master Voice V3, no model, with timestamps. Over about 3,000 characters the call can
#   time out after HeyGen has made it (8 Dec 2026): send it in parts of about 2,500 characters, at paragraph ends, and join them
#   (words to $B/voice.json as {"words": [[word, start, end], ...]}, "once-off" comes back as two words: join them; audio $B/voice.wav)
python3 $T/timeline.py real $B/timeline.json $B/voice.json
python3 $T/shots.py $B/timeline.json $B/screen.json
(cd /home/user/clickbaitpays && python3 -m http.server 8767 --bind 127.0.0.1 &)
node $T/record.js $B/screen.json $B/rec http://127.0.0.1:8767 FROM TO      # 6 parts in parallel; merge overlay_*_*.json to overlay_all.json
python3 $T/make_data.py $B/timeline.json $B/screen.json $B/rec/overlay_all.json $B/st/data.js    # $B/st: links to stage/*, rec -> $B/rec
node $T/render.js $B/st $B/frames 6
python3 $T/place_voice.py $B/timeline.json $B/voice.wav $B/voice_placed.wav
python3 $T/mix.py $B/timeline.json $B/frames/sfx.json THEME.mp3 $B/mix.wav $B/voice_placed.wav
```

The voice take is kept privately in mtg-studio, `projects/clickbaitpays/videos/t-calculator/voice/` (V3, 8 Dec 2026). When the calculator
page changes, re-record the screen with that take: no new credits.

## Status

Made 8 Dec 2026. Approved by MTG the same day ("Approved, put it live on the website") and live since 8 Dec 2026: `calculator-tutorial.mp4` (720 x 1280) and `calculator-tutorial-1080p.mp4` on Cloudflare R2 (media.clickbaitpaysus.com/videos/), video key `calc` in `cbp/_build/build.py`. It sits at the top of the calculator page (clickbaitpaysus.com/calculator, mtgtribe.com/cbp/calculator) as a wide cover in the laptop (`assets/v/calc.webp`, from `covers.py calc`) and plays in the pop-up's phone (`assets/v/calc-v.webp`, the poster from `thumb/`), in the video library, and under Plan before you spend on the tutorials page. Thumbnails: `cd thumb && node shoot.js OUT 1080x1920 1920x1080 1280x720 1200x628 1080x1080 1080x1350 poster`.
