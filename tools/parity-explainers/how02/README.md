# How Does Arbitrage Work? (remake 2 of the seven section videos)

The page cut for section 01 of mtgtribe.com/parity, 16:9, 2:03. It replaces "How Parity Finds The Gap" (off the website) as the video that explains the idea
itself. Script: `../REMAKE-SCRIPTS.md`, video 2 (`script.txt` is the exact text that was read).

- **Voice:** HeyGen "Parity narrator (explainers, with Parity's OK)" `c1ab8e4debe94fd09c98ba9dea0b3b0f`. MTG, 24 Dec 2026: "Yes, use the voice copy", for the
  seven remakes only (about 1 credit a video, one request each). Voice only: every picture is code, no HeyGen pictures. Inside The Gap (gap01) stays
  without HeyGen. `voice.py` cuts the take inside its silences and writes the words of both endings to `stage/words.js`.
- **Pictures:** our own 3D renderer (`stage/gl.js`, WebGL2, nothing installed), the street and its people (`world.js`), eleven places on one street that the camera
  travels along (`scenes.js`), headlines, captions and the closing card (`film.js`). Every moment is tied to a spoken word: `w('gap',59.6)` is the "gap" said nearest
  59.6 s, and the build stops when a word is not there. A new voice take moves every picture with it.
- **Pictures used (never repeat them):** two money changers on one street, the dollar bill, the big screen final going to extra time, two mini pitches with a
  referee, 97 and 100 one-cent coins, two walls closing on the gap with a stopwatch, FEE creatures eating a gold bar, a pair of trainers tagged YES and NO, two rule
  boards, a scanner, jigsaw halves, four green checks, a street of a thousand stalls.
- **Two endings:** `?v=site` (his page: "Keep scrolling ... tap any gold Join button", no address) and `?v=mtg` (socials: mtgtribe.com/parity). Three shapes: 16x9, 9x16, 4x5
  (word captions on the tall ones).

## Build

WORK is a folder outside the repo with take.wav and take.json; SND the folder with `m_2143f.wav` and `s_*.mp3`.

```bash
python3 voice.py take.wav take.json .            # run in WORK
node lint.js 16x9 site                           # headlines and closing card: edges, rows, overlaps
node render.js 16x9 site test 3,48,97 WORK/look  # look at any moment
./run.sh 16x9 site WORK/fr 3697                  # every frame (about 1.6 s each; safe to start again)
python3 mix.py voice WORK site SND && python3 mix.py join WORK site WORK/fr OUT.mp4
python3 sync.py OUT.mp4 site WORK                # voice in place to the millisecond, loudness
```

What made it fast enough: fewer triangles on small things, and each thing lit only by the lamps that reach it. While the camera flies between places a frame
is the average of four moments of the shutter. `mix.py` smears them sideways by the step between two moments (no ghosts) and keeps the headline sharp; to render a fast frame again, delete its `_0` to `_3` files and its joined file.

## Lessons from the finished film (24 Dec 2026)

- Something that falls throws no shadow until it is near the ground (`ns`): the block "1" blacked out the person behind it for a third of a second.
- Look at the joined film at 6 pictures a second through every fast travel and every drop; a sheet of single moments misses both.
- The cover: `node cover.js OUT.jpg`.
