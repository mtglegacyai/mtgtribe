# The voice and the soft sounds of mtgtribe.com/neuralbet (27 Dec 2026)

MTG: "create a nice smooth voice, probably a lady's voice ... narrate what is happening here and just get rid of this text that appears here altogether ... I don't want any text to be left out ... not from my HeyGen."
So a page's picture is told by a voice: the words that stood beside it are spoken and shown as subtitles inside it. Page 1 (What Is Neural Bet?) is the first; the other pages follow only when MTG says so.

- **The voice:** Kokoro 82M (open model, Apache 2.0), voice `af_heart`, speed 0.94, made on our own machine. No HeyGen, no credits, nothing to pay. It is the guide's narrator, not MTG: his own voice stays on his tutorials.
- **Every word is kept:** build.py compares the narration with the page's words in `neuralbet/_build/topics.py` and stops when one is missing. Change a fact there, then in `script.py`, then record again.
- **The soft sounds** (`sound.py`) are made in code: the home page's loop (small coins on the changing prices, the robot's chirps, the dial's tick, a warm chord, about -27 LUFS) and the quiet effects under the voice.

## Record a page again (W = a work folder)

```bash
python3 -m venv $W/v && $W/v/bin/pip install kokoro-onnx soundfile scipy faster-whisper
```

The two model files (`kokoro-v1.0.onnx` as `kokoro.onnx`, `voices-v1.0.bin` as `voices.bin`) come from the releases of github.com/thewh1teagle/kokoro-onnx.

```bash
$W/v/bin/python record.py what $W/models $W && $W/v/bin/python align.py $W/what && $W/v/bin/python sound.py page $W/what.wav $W/what.json $W/mix.wav
```

```bash
ffmpeg -y -i $W/mix.wav -af "acompressor=threshold=0.05:ratio=2.4:attack=6:release=150:makeup=3,alimiter=limit=0.80:attack=3:release=70:level=disabled" -ar 44100 -ac 1 -b:a 64k ../../neuralbet/audio/what-is-neural-bet.mp3
```

Copy `$W/what.json` to `neuralbet/_build/voice/what.json` and run `python3 neuralbet/_build/build.py`. The home page's loop: `sound.py hero $W/hero.wav`, then `-ac 2 -b:a 80k` to `neuralbet/audio/neural-bet-guide-ambience.mp3`.

## How the picture follows her

`S.what` in `neuralbet/_build/src/stage.js` places every move on a spoken word: `a(7, '48')` is the second at which "48" is said in line 7. So a new recording moves the whole picture with it. `tell()` in the same file is
the player (the recording is the clock, subtitles in their own band, sound, pause and full screen in the corners, no slider), `sing()` is the home page's sound. A new page told by a voice: its lines in `script.py`, its sounds
in `CUES` (sound.py), its scene with `n: 1` and `a(line, word)`, and its name in `TOLD` (build.py).

A browser plays sound only after the visitor's first tap: from another page of the guide the voice begins by itself where that is allowed, everybody else sees the play button; the home page's sound begins with the first tap.
