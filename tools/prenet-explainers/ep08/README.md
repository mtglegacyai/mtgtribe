# PRENET promo 2: "What's Your Excuse?" (17 Dec 2026)

Built on promo 1 (`../ep07`): same stage, header, gold circle, captions, addresses, mix. Build folder outside the repo (`$B`).

1. `script.py`: 16 paragraphs, 373 words. One V3 request (`TTS_TEXT`, with timestamps) -> `voice_orig.wav`, `voice_orig.json`.
2. The take had a stray "A" in the pause after "lives" (32.88 to 33.15 s): `voice.wav` = `voice_orig.wav` without 32.72 to 33.32 s;
   `voice.json` = the word times with 0.6 s taken off every word after 32.5 s.
3. Avatar: look 31b9f6af40d5d3878589f987658bcf64, the ORIGINAL voice URL, 1:1, 1080p, **`engine: avatar_iii`** (a straight face throughout).
   Avatar 6 Turbo ("less" + a serious prompt) and Avatar 6 Pro (a stern prompt) both grinned in the second half; do not use them when
   MTG asks for a serious face.
4. `bash frames.sh avatar.mp4 $B/stage/av`, then `python3 cut_frames.py $B/stage/av` (drops the same 0.6 s, blends the join).
5. `python3 gen_tl.py $B/voice.json $B/stage <frames>`, `python3 mix.py $B` (theme.mp3 in $B), `BUILD=$B node render.js v range ...`.
6. Smile check: `face_landmarker.task` (MediaPipe) blendshapes mouthSmileLeft/Right per frame, then look at each peak frame: mouth shapes
   while talking are fine, a grin (cheeks up, eyes narrowed) is not.
