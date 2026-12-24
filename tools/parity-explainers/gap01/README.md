# Inside The Gap 1: "What Is Prediction Market Arbitrage?" (version 2, 1:46, code only, 0 credits)

MTG, 24 Dec 2026: "Cook episode 1 with the exact same voice we use to do the sample." Then: "Do not use heygen for the voice ... Do not touch
Heygen credits at all."

**Version 2, the same day. MTG on version 1:** "the narrator doesn't speak from start to finish ... the entire video doesn't make sense when you are
listening to it, even though it looks good ... I want you to fix that." Version 1 told an 1866 cotton story in pictures while he was silent (43 of
127 seconds). **The rule since then: the narrator speaks from the first second to the last, every picture shows the words he is saying at that moment,
and the video makes sense with the screen off.** A story he has no sentences for is not told.

- **The voice is Parity's narrator himself**, cut from the hero video (`parity-arbitrage-explained-1080p.mp4`, a dry track), five long pieces in
  his own order (`SEG` in `stage/kit.js`). Never HeyGen for this series. Left out: $50 billion and $640 billion, "Market depth fluctuates ...", "At scale
  ...". First word 0.38 s, last word 104.7 s, longest pause 0.72 s.
- **The scenes** (each border sits just before the sentence that opens it): the small stall on a small planet that lights up; the platforms and the crowd; more and
  more platforms and the "?" that turns into "not equal"; the lighthouse (Parity, not predicting, the gap); the person with two tickets and the $1.00 stack; the
  straight road that ties itself in a knot; the gap that closes on the stopwatch; the four parts of the architecture, one per phrase; the four checks;
  the signpost to the future, then the wall of prices scanned and ticked off; the closing card on "Discover the technology, the methodology and the
  strategy" and "Ask your referrer for their link".
- **The numbers are his:** YES 41¢ on Platform A, NO 55¢ on Platform B (so YES is 45¢ there), together 96¢, a potential 4¢ before trading costs. Every other
  price on screen is an example and the screen says EXAMPLE PRICES.
- **Files:** `stage/kit.js` (voice cuts, cues, drawing kit), `stage/stage.js` (scenes, headlines, captions on the tall shapes, closing card),
  `stage/words.js` (his words and times), `render.js`, `mix.py` (voice, join, srt), `sync.py`. `S(x)` is the moment in the cut of second x of the hero video.
- **Cuts:** `?s=16x9&v=site` (his page: JOIN PARITY NOW, no address), `?s=16x9&v=mtg` (YouTube), `9x16` and `4x5` with `v=mtg` (mtgtribe.com/parity on
  the button). Only the closing card differs between the two 16:9 cuts (frames from 2905 on).
- **Pictures used here, never again:** the stall and the little planet, the two screens and the crowd, the lighthouse, the person with two tickets, the $1.00
  stack, the knotted road, the stopwatch and the closing gap, the four architecture cards, the signpost, the scanned price wall. The 1866 pictures of version 1
  (cotton, two harbours, steamship, cable) were never published and are in the git history, free to use once a narrator can tell that story.
- Posting pack, covers and YouTube subtitles: `posting/`. Finished cuts privately on R2: `prenet-media/parity-explainers/gap01/`.
