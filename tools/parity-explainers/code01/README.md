# The hero video's style, made with code only (sample, 24 Dec 2026)

MTG: "study that video first ... create me a short summary video ... in that style, in that same voice ... without using my agent credits, just
using code only". A 58 s, 16:9 sample ("What Parity Arbitrage is"); **not published**. He decides whether a series follows.

**What the hero video is** (`parity/media/parity-arbitrage-explained*.mp4`, Parity's own, 2:18, 1920x1080, 30 fps): motion graphics that look coded,
not edited by hand (web type Inter and JetBrains Mono, glass cards with a lit edge, corner brackets, a numbered chapter label, a running clock and
ticker, a dot grid, words rising out of a mask with one gold phrase, a new picture every 2 to 4 seconds, whip pans whose blur is several moments averaged
into one frame, flashes on the key words, a cream closing card). The file does not name the program. The narrator is a male voice (median about 129 Hz),
probably a computer voice; the file does not name it. His track is dry: no music and no effects, digital silence between sentences.

**The voice here** is his own recording, his own sentences cut out of that video (`SEG` in `stage/stage.js`), so 0 credits, but it can only say what he
has already said. New words need a new recording: ask MTG. Never clone that narrator without Parity's permission.

**New pictures, not copies:** the final that may go to penalties on two screens; the fan of futures that closes into THE GAP; one dollar as 100 bars (41 + 55
= 96, four left); the bars leaving one by one; coins through four gates. Platform A and B, never logos; "Example prices" always on screen.

1. `node render.js test 0,12.5 OUT` to look (prints text that leaves the frame); `node render.js range FROM TO WORK/fr` in four parallel parts (90 s in all).
2. `python3 mix.py voice WORK parity-arbitrage-explained-1080p.mp4 SND` (SND: the series' music and effects we already have).
3. `python3 mix.py join WORK WORK/fr OUT.mp4`, then `python3 sync.py OUT.mp4 HERO.mp4`: every line must be found where it is expected. (The first mix was
   0.3 s early: ffmpeg's amix drops the silence before a layer's first sound, so every layer now has a silent base.)
