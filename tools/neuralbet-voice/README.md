# The voice of mtgtribe.com/neuralbet (27 Dec 2026)

MTG: "create a nice smooth voice, probably a lady's voice ... narrate what is happening here and just get rid of this text that appears here altogether ... I don't want any text to be left out ... not from my HeyGen."
So a page's picture is told by a voice: the words that stood beside it are spoken and shown as subtitles. Page 1 (What Is Neural Bet?) is the first; the other pages follow only when MTG says so.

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

Copy the cues of `$W/what.json` into `neuralbet/_build/voice/what.json` (keep its `end`, `title`, `desc`, `up`) and run `python3 neuralbet/_build/build.py`. A new word: look it up in `misaki/data/us_gold.json` (inside the `misaki` package, a data file) and add it to `SAY`, with ɾ written as T.

## How the picture follows her

Her words are the clock of the page's film (`tools/neuralbet-film/README.md`): every move sits on the second its word is spoken, and build.py writes the same times into the page for the subtitles. A new recording moves those seconds, so the
film is adjusted and rendered again after it.

A browser plays sound only after the visitor's first tap: from another page of the guide the voice begins by itself where that is allowed, everybody else sees the play button.
