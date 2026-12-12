# PRENET dashboard walkthrough video (MTG, 12 Dec 2026)

MTG: "create a short step-by-step, click-by-click [PRENET] dashboard walkthrough video that you will later include in one of the
emails in the email sequence", from his own screen recording of his back office (12 Dec 2026, 7:48, 1272 x 648, his narration as notes
only: "take a look at what is actually on the screen ... I don't want to ... reveal the names of people"). He approved one V3 request.

Horizontal 16:9, 3:18: greeting, outline, 21 click-by-click steps (each with a step number and title, the camera zooming to the button,
a gold box on the cue word), recap, the call to action over mtgtribe.com/prenet, the WhatsApp group, his short signature ending
(We learn best when we teach others, It pays to pay attention, education not advice, thank you, end card with his signature,
both addresses and his socials). The theme song carries "Let's Get This Crypto!"; MTG never says it.

## Privacy (every frame)
`BLUR` in `shots.py`: the live ticker names, the hover link bar, the sponsor's name and photo on Profile, the Binary tree usernames.
Never used: the Telegram pop-up (121.9 to 124.3 s of the recording), the MoveMint pop-up (about 278 to 283 s), the Unilevel tree
(about 314 to 326 s), the worldwide leaderboard names (342 to 352 s), the recorder widget (before 1 s). screen.py records the source time
of every frame in rects.json, so a check can prove none of those seconds is used.

## Files
| File | What it does |
|---|---|
| `script.py` | 31 paragraphs (one per pause), `TTS_TEXT` for V3 ("Prenet" so V3 says it as one word) |
| `shots.py` | Per paragraph: step title, source seconds, camera start and end, gold boxes on cue words; `BLUR` |
| `gen.py` | `timeline.json` from the V3 word times (checks every word), captions (PRENET, NEX, addresses as one token), `stage/mixcues.json`; with `data`, `stage/data.js` |
| `screen.py` | The screen frames: the right moment of the recording, blurred, cropped to the camera, 1744 x 796, crossfades |
| `stage/stage.html` | The 1920 x 1080 compositor (header, screen card, gold boxes, captions, scenes, end card), `window.R(t)` |
| `render.js` | `node render.js test t1,t2 OUT` or `range FROM TO OUT` (BUILD env) |

## Build
```bash
B=<build folder>   # src.mp4 (the recording), voice.json + voice.wav (V3), capture.png (mtgtribe.com/prenet at 1272 x 580, 68 px on top), theme.mp3
python3 tools/prenet-walkthrough/gen.py $B
python3 tools/prenet-walkthrough/screen.py $B
python3 tools/prenet-walkthrough/gen.py $B data      # stage/: stage.html, data.js, icons.js (tools/site-tour/stage), fonts/, the two logos
BUILD=$B node tools/prenet-walkthrough/render.js range 0 1484 $B/frames   # four parts in parallel
(cd tools/prenet-explainers/ep04 && python3 mix.py $B)                     # voice -16 LUFS, the four sounds, the song's last 51 s, -14 LUFS
ffmpeg -framerate 30 -i $B/frames/f%05d.jpg -i $B/mix.wav -c:v libx264 -crf 20 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart -shortest OUT.mp4
```
The voice take is kept privately in R2 `prenet-media/walkthrough/` (voice.wav, voice.json): when PRENET's dashboard changes, MTG records
the screen again and the video is rebuilt from the same voice, as long as the steps stay the same.
