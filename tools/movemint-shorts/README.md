# MoveMint shorts (15 to 30 second explainers with a HeyGen host)

MTG, 3 Dec 2026: "help me create short videos, 15 to 30-second videos, just breaking down MoveMint using the content we have on the
website, on the videos, on the PDF. Just pick a topic ... You choose the voice and the characters ... first, just do a small sample."
Not part of the website (`tools/` is excluded).

## Sample 1 "Your Wallet Collecting Stocks?" (26 s, 3 Dec 2026, waits for MTG's verdict)

- **Host "Zola"** (MTG asked Claude to choose the character and voice, so this series does not use his V3 voice): a HeyGen photo avatar
  made from a generated portrait (`host/zola-host-portrait.jpg`, gpt-image-2.6, 9:16), avatar look `d7f542dd17e979bd4c96cc038cafeb5b`
  in MTG's HeyGen account. Athletic black and teal jacket (MoveMint's teal), a city park at golden hour: movement plus money.
- **Voice:** HeyGen public voice "Tori - Warm & Engaging" (`1d9e45674c7b487fa61ff0cbaed0d1d4`), speed 1.05, made with create_speech
  (word timestamps kept in `sample1/words.json`), then lip synced with create_video_from_avatar (audio URL, 9:16, 1080p, Avatar 6 Turbo).
- **Cost:** 15 credits in all (2 portraits, the voice, the 24 s avatar video).
- **Layer on top** (`sample1/stage.html`, `gen_tl.py` writes `timeline.js` and `mixcues.json`): frame 0 hook (the thumbnail), a title
  zone that flips per idea, the MINT coin, the wallet card where Apple, Nvidia, Coca-Cola, gold and silver fall in as she names them,
  "Nothing To Claim" and "Sell Any Time" ticks, the 1ST burst with confetti, the link pill always on screen (it moves to the centre
  and lights up letter group by letter group as she spells the address), an end card. Captions Montserrat 900, key words gold.
  The calm line under the wallet: tokenized stocks follow the price of the real shares, what you receive depends on trading.
- **Sound** (`mix.py`): her voice at -16 LUFS, a light 100 bpm bed composed in the script (Am F C G) about 15 dB under her, the four
  signature sounds; master -14 LUFS, TP -1.5. No theme song (as on the founder clips).
- Build: avatar frames to `stage/av/fNNNNN.jpg` at 30 fps, serve the folder (`python3 -m http.server 8796`), `render.js range`
  in 4 workers, x264 CRF 17 with `mix.wav`.

## Sample 1, MTG version (3 Dec 2026)

MTG: "I love it ... swap that character with my own new avatar ... and the music ... something soft, something clean, something smooth,
something refreshing." So (`sample1-mtg/`):
- **MTG himself in the same park and framing:** a new look "MTG MoveMint Park" (`047db043d94feef8311ce93ad2825dfb`) in his group
  "MTG Master Avatar V2", made from a portrait generated from his own looks (the digital twin frame and "Profile 1 - Natural MTG")
  placed in Zola's scene, black and teal track jacket (`host/mtg-park-portrait.jpg`).
- **His voice:** MTG Master Voice V3, the same script with "This is MoveMint." in place of "Meet MoveMint." (22.1 s).
- **New bed** (`mix.py`): 84 bpm in D major (Dmaj9, Bm9, Gmaj9, A6sus), a soft FM electric piano, a warm pad, a smooth sine bass,
  a sparse kalimba-like pluck line, a whisper of shaker, room reverb, no hard drums; about 14 dB under his voice, a gentle lift on the
  end card, fading to silence on the last frame. No theme song (not in this container; on the founder clips MTG wanted none).
- Cost: 4 credits (portraits) plus the voice and the 22 s avatar video.

## Sample 2, MTG walking (53 s, 3 Dec 2026, waits for MTG's verdict)

MTG: "I want to be moving slowly as I am talking ... body language, the hands ... replace the background music with my music, but it
must be soft ... 50% ... play from start to finish in full ... up to 1 minute, but not less than 51 seconds ... give it some more meat
... end it by saying ... for more information, go to [mtgtribe.com/mint] ... see you on the other side." So (`sample2-mtg/`):
- **Walking:** the same look (`047db043d94feef8311ce93ad2825dfb`) on **Avatar 6 Pro** (`engine: heygen-avatar-6`) with a motion prompt:
  a slow stroll toward the camera along the park path, the camera gliding back with him, relaxed arm swing, open-hand gestures,
  a hand to his chest on "your wallet". 25 fps, so the whole render runs at 25 fps (no 25 to 30 judder).
- **Script (V3, 51.1 s):** the hook, MINT on Solana, 20+ companies (Apple, Nvidia, Google, Coca-Cola, McDonald's, gold, silver),
  nothing to claim, they just arrive, keep or sell any time, follows the price of the real shares and what you receive depends on
  trading, first time holding stocks, only you hold the keys (not even the founder), buy inside the app with an invite for the +20%
  MINT bonus once approved, then "For more information, and every step-by-step video, go to MTG tribe dot com slash mint. See you
  on the other side."
- **Scenes added:** an On Solana tag, seven wallet rows, three ticks, a price chart (real shares and tokenized stock on one line, with
  the calm "depends on trading, never guaranteed" line), a padlock that shuts with the key on "only you", the three buy steps, the
  +20% MINT Bonus badge (once approved, with an invite), the end card "See You On The Other Side".
- **Sound (`mix.py`):** his voice at -16 LUFS, **"They Call Me MTG" in full (51.4 s) at -23 LUFS, half his usual level (about -17)**,
  a small dip at 2.5 kHz for his voice, ending on the last frame (it starts 1.9 s in, after the hook question), +3 dB on the end card,
  the four signature sounds; master -14 LUFS, TP -1.5. The song file stays outside the repository (`THEME` or `theme.mp3`).

### Sample 2b: MTG's fixes (3 Dec 2026)

MTG: "the music is too loud. Decrease it by another 50% ... I do not smile often ... a relaxed face, no smile ... I'm not walking in
that video ... 1, 2, 3 steps at a time ... pausing a little bit and then continue ... both hands, body language must be in sync with
my lips ... do not change what is already working ... don't waste my credit." So, with the script, graphics and timings unchanged:
- **Song at -29 LUFS** (half of -23 again; `TRACK_LUFS` in `mix.py`), about 13 dB under his voice.
- **New look "MTG MoveMint Park Walk (relaxed)"** (`7313166add82807861ca2f8bd5fbbf22`, `host/mtg-park-walk-relaxed.jpg`): the same park and
  jacket, caught mid-stride, a calm closed-mouth face taken from his own digital twin footage.
- **Avatar 6 Pro with his digital twin "Motion Look" (`a1d6d22228f947aabe42db2775288fd9`) as `reference_look_id`**: his own way of
  moving his hands (both hands, the steeple) and his calm face, driven by the audio, so the gestures land on the words. The motion
  prompt makes him really walk (camera walking backward with him). A 10.8 s test came first (about 7 credits), then the full render.
- **Smiles fixed by part, not by a full re-render:** the full render smiled at 3 to 12 s, 38 to 42 s and on the goodbye, so only
  0 to 18.0 s, 36.8 to 43.72 s and 49.72 s to the end were rendered again with a firmer "never smiles" prompt and joined on scene
  changes (`splice.sh`). Each part gets its own **virtual camera** (`reframe.py`: YuNet face detection, smoothed over about 1.6 s,
  zoom at most 1.55) so his face stays the same size and place under the graphics while his steps still show.
- The YuNet model (`face_detection_yunet_2023mar.onnx`, from Hugging Face opencv/face_detection_yunet) is kept outside the repo.

### Sample 2c: a composed face, no grins (4 Dec 2026)

MTG: "too much teeth and an exaggerated, fake-looking smile towards the end ... No excessive teeth showing. No fake or exaggerated
smiles. No wide, forced grins ... natural, subtle and authentic ... realistic, composed and natural-looking avatar throughout the entire
video, especially towards the end." Script, graphics, song level (-29 LUFS) and walking unchanged. What worked, for every avatar video of him:
- **Say nothing about the face in the motion prompt.** Every face word primes the model, negated or not ("no smile", "never smiles",
  even "composed and serious, lips soft and close together" still gave grins at the start and end). The prompt that works is body only:
  "He walks slowly along the park path toward the camera, the camera moving backward in front of him at the same distance: two or three
  slow steps, a brief pause, then on again. Both hands move with the words he stresses, palms open or fingertips together, then relax at
  his sides." Plus `motion_expressiveness: "less"` (engine and top level), Avatar 6 Pro, his twin as `reference_look_id`.
- **One full render first, then patch only what still smiles.** The model smiles on the same moments in every take (the bonus line, the
  pause after "your keys", "slash mint" before the goodbye), so re-rolling those exact words rarely helps (three re-rolls, all smiled).
  `splice2c.py`: the full render, the calm 6.4 s test for the bonus line (36.8 to 43.2 s, colour matched at partial strength so his skin
  does not go orange), the calm frames before the pause after "your keys" slowed 2.5x to fill it, and the calm frame at 48.84 s held with
  a slow push-in until the end card covers him (the goodbye is under the card).
- Check with face grids every 0.2 to 1 s (YuNet crops); a smile meter by numbers did not separate real smiles, the eye does.
- Credits for 2c: about 60 (14 s ending test, 6.4 s test, 51 s full render, three short re-rolls that were not used).
