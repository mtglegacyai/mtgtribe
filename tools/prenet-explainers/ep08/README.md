# PRENET promo 2: "What's Your Excuse?" (17 Dec 2026)

Built on promo 1 (`../ep07`): same stage, header, gold circle, captions, addresses, mix. Build folder outside the repo (`$B`).

1. `script.py`: 16 paragraphs, 373 words. One V3 request (`TTS_TEXT`, with timestamps) -> `voice_orig.wav`, `voice_orig.json`.
2. The take had a stray "A" in the pause after "lives" (32.88 to 33.15 s): `voice.wav` = `voice_orig.wav` without 32.72 to 33.32 s;
   `voice.json` = the word times with 0.6 s taken off every word after 32.5 s.
3. Avatar: look 31b9f6af40d5d3878589f987658bcf64, the ORIGINAL voice URL, 1:1, 1080p, **`engine: avatar_iii`** (a straight face throughout).
   Avatar 6 Turbo ("less" + a serious prompt) and Avatar 6 Pro (a stern prompt) both grinned in the second half; do not use them when
   MTG asks for a serious face.
4. `bash frames.sh avatar.mp4 $B/stage/av 0.08` (Avatar III moves the lips about 80 ms late: see below), then `python3 cut_frames.py $B/stage/av` (drops the same 0.6 s, blends the join).
5. `python3 gen_tl.py $B/voice.json $B/stage <frames>`, `python3 mix.py $B` (theme.mp3 in $B), `BUILD=$B node render.js v range ...`.
6. Smile check: `face_landmarker.task` (MediaPipe) blendshapes mouthSmileLeft/Right per frame, then look at each peak frame: mouth shapes
   while talking are fine, a grin (cheeks up, eyes narrowed) is not.

## Lip sync fix (MTG, 17 Dec 2026: "my lip sync ... lagging a little bit ... make it precise, just like the other promo videos")

Avatar III animates the lips about 80 ms (2 to 3 frames) later than Avatar 6 does. Measured two ways with MediaPipe's face landmarker
(`face_landmarker.task`) on the inner lip gap: the b, p and m closures against the quiet gap in the voice (whisper word times), and the
whole-voice envelope correlation. Promo 1 (Avatar 6, the reference MTG called perfect) and promo 2 before and after the fix:

| finished video | lips close on b/p/m vs the sound | envelope lag |
|---|---|---|
| Promo 1 (reference) | 42 ms early | 100 ms early |
| Promo 2 first preview | 29 ms late (stage frames) | 20 ms early |
| Promo 2 fixed (frames start 0.08 s into the render) | 26 ms early | 120 ms early |

So the fix is `frames.sh ... 0.08`: no new render, no credits, the voice untouched. A new Avatar III render needs the same shift; measure it
again (scripts in the build folder: `lips.py`, `bilab.py`, `lag2.py`) before showing MTG.
The lone "Go" caption (0.15 s) now joins its address: "Go to mtgtribe.com/prenet" (`lines()` in gen_tl.py).
