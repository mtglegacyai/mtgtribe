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
python3 $T/script.py $B/tts.txt                      # the text for HeyGen: MTG Master Voice V3, one request, with_timestamps
#   save the reply's words as {"words": [[word, start, end], ...]} in $B/voice.json, the audio as $B/voice.wav
python3 $T/timeline.py real $B/timeline.json $B/voice.json   # captions take the script's words (with punctuation), HeyGen's times
python3 $T/shots.py $B/timeline.json $B/screen.json
python3 -m http.server 8766 &                        # in the repo root
node $T/record.js $B/screen.json $B/rec http://localhost:8766 [FROM TO]   # parts can run in parallel; then merge overlay_*_*.json
python3 $T/make_data.py $B/timeline.json $B/screen.json $B/rec/overlay_all.json $T/stage/data.js
# stage dir for rendering: links to stage/* plus rec -> $B/rec
node $T/render.js $B/stage $B/frames 4
python3 $T/place_voice.py $B/timeline.json $B/voice.wav $B/voice_placed.wav   # each paragraph at its own time (LEAD + HOLD)
python3 $T/mix.py $B/timeline.json $B/frames/sfx.json $B/theme.mp3 $B/mix.wav $B/voice_placed.wav
ffmpeg -framerate 30 -i $B/frames/f%05d.jpg -i $B/mix.wav -c:v libx264 -crf 24 -preset slow -pix_fmt yuv420p -vf scale=720:1280 \
  -c:a aac -b:a 160k -movflags +faststart -shortest dashboard/media/mtg-tribe-site-tour.mp4
python3 $T/dashcard.py live <seconds> <publish date>      # play button, duration, structured data, video sitemap
```

- **The theme song** ("They Call Me MTG", 51.36 s) is HeyGen asset `aef5170534fa4430b6789ea5cd7335c0` (get_asset gives its address).
  Never commit it: it is MTG's own song.
- **The voice take of 4 Dec 2026 is kept privately** in the R2 bucket `prenet-media` (Mtglegacyai account), folder `site-tour/`:
  `2026-12-04-voice.wav`, `-voice.json`, `-timeline.json`, `-tts.txt`. When the website changes a lot, re-record the screen and render
  again with this take: no new credits. A new voice is only needed when the words change.
- `record.js` waits at most 12 s for the network to go quiet (the home page's live prices never do), so it no longer stops there.
- `place_voice.py` was missing in the 1 Dec kit: without it the voice ran up to 11.6 s ahead of the screen by the end.

The site is about 872 MB of GitHub Pages' 1 GB with this video (4 Dec 2026), so the tour is one 720p file only (16.3 MB).

## Status: live since 4 Dec 2026

The tour plays from the top of mtgtribe.com/dashboard (4:04, MTG pre-approved it on 1 Dec: "Once I have HeyGen credits, finish and
publish the video, tell me when it is live"). One V3 request of 4,064 characters (750 words; HeyGen's 750 timed words match the
script word for word). Checked: speech to text on the final mix (every word heard), voice onset 0.01 to 0.32 s after each caption,
-14 LUFS and -1.5 dB true peak, player-check 167 checks 0 failures, the video return test (back to the exact spot, phone and laptop).
Posting pack: `POSTING-PACK.md` (chapters from the timeline).
