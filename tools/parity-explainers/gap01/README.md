# Inside The Gap 1: "What Is Arbitrage?" (2:07, code only, 0 credits)

MTG, 24 Dec 2026: "Cook episode 1 with the exact same voice we use to do the sample. Parity gave me their blessings because I am their
affiliate." Then: "Do not use heygen for the voice ... Do not touch Heygen credits at all, just like you did the sample video."

- **The voice is Parity's narrator himself**, whole sentences cut from the hero video (`parity-arbitrage-explained-1080p.mp4`, a dry track),
  the way the sample was made (`../code01/`). Never HeyGen for this series. (A HeyGen reading was made first, 1 credit, and thrown away.)
  He can only say what he says in the hero video, so the 1866 story is told by pictures, headlines, sound and music, and his sentences
  carry everything from "In just two years, prediction markets ..." on. Episodes are planned around his sentences.
- **The numbers are his:** YES 41¢ on Platform A, NO 55¢ on Platform B (so YES is 45¢ there), together 96¢, 4¢ before trading costs. The cotton
  prices (30¢, 36¢) are examples and the screen says EXAMPLE PRICES. "About a third smaller, on average" is C. Steinwender, "Real Effects of
  Information Frictions", American Economic Review, 2018 (named on screen). Cable: finished 28 July 1866, laid from east to west.
- **Files:** `stage/kit.js` (`SEG` = the voice cuts, `CUE` = when each picture happens, the drawing kit), `stage/stage.js` (scenes, headlines,
  captions on the tall shapes, closing card), `stage/words.js` (his words and their times), `render.js`, `mix.py` (voice, join, srt), `sync.py`.
- **Cuts:** `?s=16x9&v=site` (his page: "Keep scrolling", JOIN PARITY NOW, no address), `?s=16x9&v=mtg` (YouTube), `9x16` and `4x5` with `v=mtg`
  (mtgtribe.com/parity on the button). Only the closing card differs between the two 16:9 cuts (frames from 3530 on).
- **Pictures used here, never again:** the house losing its light, the cotton bales, the two harbours, the steamship and its ten days, the old
  newspaper, the ship laying the cable, the two quays with the plank, the two screens and the crowd, the person with two tickets, the $1.00
  stack, the lighthouse, the sunset ship and the line of light.
- Checks passed: every sentence transcribed word for word, 21 sync points exact, -14.8 LUFS, peak -1.5 dB, every frame counted.
- Posting pack, covers and YouTube subtitles: `posting/`. Finished cuts privately on R2: `prenet-media/parity-explainers/gap01/`.
