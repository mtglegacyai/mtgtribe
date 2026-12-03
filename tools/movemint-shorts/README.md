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
