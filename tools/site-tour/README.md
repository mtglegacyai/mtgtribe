# The MTG TRIBE site tour video (MTG, 1 Dec 2026)

MTG: "a short step-by-step tutorial video that shows everybody who lands on my mtgtribe.com/dashboard ... how to browse my MTG
Tribe website ... tap by tap, click by click, from the home page, to the pull down menu on the left, and then ... everything from
top to bottom ... 5 minutes or less ... let them know that some of the income streams ... might change over time ... my signature
at the end ... shorter ... strong, powerful, and ... about them ... follow me on all the socials ... proper icons."

It replaces his photo at the top of mtgtribe.com/dashboard (a 16:9 cover in the laptop frame, it plays in the pop-up phone).
The streams are never named in the voice: the screen shows whatever the site lists that day, so the video stays true.

## Files

| File | What it does |
|---|---|
| `script.py` | The 29 paragraphs (one per pause, V3 takes no break tags) and `TTS_TEXT`, the exact text for HeyGen |
| `timeline.py` | `est OUT.json` (estimated word times) or `real OUT.json VOICE.json` (HeyGen word times) |
| `shots.py` | The phone screen's shot list tied to his words: pages, scrolls, the menu sliding in, rings, taps, zoom |
| `record.js` | Records the real website frame by frame (390 x 644 at 3x), deterministic; writes frames and `overlay_*.json` |
| `make_data.py` | Writes `stage/data.js` (timeline, shots, measured rings and taps, caption chunks) |
| `stage/stage.html`, `stage/tour.js` | The 1080 x 1920 compositor: every element is a function of time (greeting, outline, phone with address bar, step band, rings, taps, captions, emoji, recap, next step, the short signature ending, socials with their real icons, end card) |
| `make_icons.py` | `stage/icons.js`: brand icons from simple-icons 16.37.0 (TikTok, YouTube, Facebook, Telegram, WhatsApp) and Lucide line icons |
| `render.js` | Renders the stage at 30 fps with parallel pages; also single times for checks; writes `sfx.json` |
| `mix.py` | Voice at -16 LUFS, the training's four sounds (+3.6 dB), "They Call Me MTG" in the last 51.36 s (0.09 under speech, rising after his last word), loudnorm -14 LUFS, true peak -1.5 |
| `cover/cover.html`, `cover/make.js` | Covers: wide (website, middle clear), poster (pop-up, band y 780 to 1140 clear), and the posting thumbnails |
| `seo.py` | Duration on the page, the VideoObject, the video sitemap entry |
| `dashcard.py` | `soon`: the dashboard card with a small "Video coming soon" label and no video data; `live SECONDS DATE`: the play button, the duration, then `seo.py` |
| `cover/chatgpt/` | MTG's chosen cover (made by ChatGPT, 1 Dec 2026), used on the dashboard; `cover/thumb.html` is our own version |
| `pack.py` | The posting pack with chapters from the timeline |

## Build (with the real voice)

```bash
B=<scratchpad>/tour/build; T=tools/site-tour
python3 $T/script.py $B/tts.txt                      # the text for HeyGen: MTG Master Voice V3, one request, with timestamps
python3 $T/timeline.py real $B/timeline.json $B/voice.json
python3 $T/shots.py $B/timeline.json $B/screen.json
python3 -m http.server 8766 &                        # in the repo root
node $T/record.js $B/screen.json $B/rec http://localhost:8766
python3 $T/make_data.py $B/timeline.json $B/screen.json $B/rec/overlay_*.json $T/stage/data.js
# stage dir for rendering: links to stage/* plus rec -> $B/rec
node $T/render.js $B/stage $B/frames 6
python3 $T/mix.py $B/timeline.json $B/frames/sfx.json $B/theme.mp3 $B/mix.wav $B/voice.wav
ffmpeg -framerate 30 -i $B/frames/f%05d.jpg -i $B/mix.wav -c:v libx264 -crf 24 -preset slow -pix_fmt yuv420p -vf scale=720:1280 \
  -c:a aac -b:a 160k -movflags +faststart -shortest dashboard/media/mtg-tribe-site-tour.mp4
python3 $T/dashcard.py live <seconds> <publish date>      # play button, duration, structured data, video sitemap
```

The site is about 860 MB of GitHub Pages' 1 GB (1 Dec 2026), so the tour is one 720p file only.

## Status (1 Dec 2026)

HeyGen had 0 credits until 3 Dec 2026, 16:09 UTC, so MTG first gets a silent preview with captions (the words, the look, the
timing on estimated word times). After his OK on the words, one voice request (about 4,100 characters) finishes it.
