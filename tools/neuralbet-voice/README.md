# The voice of mtgtribe.com/neuralbet (27 Dec 2026)

MTG: "create a nice smooth voice, probably a lady's voice ... narrate what is happening here and just get rid of this text that appears here altogether ... I don't want any text to be left out ... not from my HeyGen."
So a page's picture is told by a voice: the words that stood beside it are spoken and shown as subtitles inside it. Page 1 (What Is Neural Bet?) is the first; the other pages follow only when MTG says so.

- **Her voice alone.** Never a sound effect, music or a chime, on any page of this guide, and the landing page is silent. MTG, 27 Dec 2026, on the first version: "too loud and too sharp ... disturbing in the ear ... just remove all the sound
  effects and just leave the voice narrator only."
- **Every word said properly.** The first version spelled "Y, E, S" for YES, because the spoken text was in capitals. Now a spoken word is never in capitals and every word has its sounds in `SAY` (script.py), from the voice's own dictionary;
  `record.py` stops at a word that is not there. After a recording run `check.py`: it listens to each line by itself and prints what it hears.
- **The voice:** Kokoro 82M (open model, Apache 2.0), voice `af_heart`, speed 0.94, made on our own machine. No HeyGen, no credits, nothing to pay. It is the guide's narrator, not MTG: his own voice stays on his tutorials.
- **Every word is kept:** build.py compares the narration with the page's words in `neuralbet/_build/topics.py` and stops when one is missing. Change a fact there, then in `script.py`, then record again.
- **She flows:** lines up to a longer pause are spoken in one go and parted at the breaths, not recorded one by one.

## Record a page again (W = a work folder)

```bash
python3 -m venv $W/v && $W/v/bin/pip install kokoro-onnx soundfile faster-whisper
```

The two model files (`kokoro-v1.0.onnx` as `kokoro.onnx`, `voices-v1.0.bin` as `voices.bin`) come from the releases of github.com/thewh1teagle/kokoro-onnx.

```bash
$W/v/bin/python record.py what $W/models $W && $W/v/bin/python check.py $W/what && $W/v/bin/python align.py $W/what && sh master.sh $W/what.wav ../../neuralbet/audio/what-is-neural-bet.mp3
```

Copy `$W/what.json` to `neuralbet/_build/voice/what.json` and run `python3 neuralbet/_build/build.py`. A new word: look it up in `misaki/data/us_gold.json` (inside the `misaki` package, a data file) and add it to `SAY`, with ɾ written as T.

## How the picture follows her

`S.what` in `neuralbet/_build/src/stage.js` places every move on a spoken word: `a(7, '48')` is the second at which "48" is said in line 7. So a new recording moves the whole picture with it. `tell()` in the same file is
the player (the recording is the clock, subtitles in their own band, sound, pause and full screen in the corners, no slider). A new page told by a voice: its lines in `script.py`, its scene with `n: 1` and `a(line, word)`,
and its name in `TOLD` (build.py).

A browser plays sound only after the visitor's first tap: from another page of the guide the voice begins by itself where that is allowed, everybody else sees the play button.
