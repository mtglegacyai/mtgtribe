# MoveMint founder clips (Shorts and Reels from the founder Zoom call)

MTG's approved formula, locked on 29 Nov 2026 ("Perfect, approved"), clip 1 and clip 2 made with it. Not part of the website (`tools/` is excluded).

## The locked style (what MTG approved, do not drift)

- **Vertical 1080 x 1920, 30 fps**, about 30 to 45 seconds, the founder's own voice 6% faster, pauses, fillers ("you know"), stutters and
  any money talk cut. Only lines where the founder is on camera (his own tile, never another attendee's name or face; a line that starts on
  someone else's name card gets `vmin`, the first allowed frame, in the EDL).
- **Frame 0 is the thumbnail and the hook:** three big Anton lines at the top, the founder on screen, the link pill in the bottom band;
  after about 2.3 s the hook flies up into the title zone and the pill rises under it.
- **The link pill `mtgtribe.com/mint` is on screen the whole time** with the bouncing 👉, a shine and a glow; it taps with a ripple on the end card.
- **Title zone** (top, y 288 to 464) flips to whatever matters right now (items, names, key phrases), Title Case, an emoji per state.
- **Founder near full screen** (935 x 1676 at 40,142, sharpened 4x with Real-ESRGAN general x4v3, denoise 0.6), punch-ins on cuts.
- **Captions:** Montserrat 900, 1 to 3 words, each word pops in when said, key words gold, emoji on key words, bottom of the safe band.
- **3D and 2D cutaways that show each idea** (three.js, studio lighting, gold, silver, coins, phones, maps), the founder keeps talking off
  screen. **No founder circle** (MTG removed it, 29 Nov 2026).
- **End card:** "Watch Every Video / And The 4 Simple Steps 👇", the pill, and a **wide gold phone (692 px)** with a browser bar
  `mtgtribe.com/mint` showing the real page at MTG's own phone size (351 x 573 css px): the hero, then a slow 71 px scroll that ends exactly
  like MTG's screenshot (header, headline, trailer, OFFICIAL line, bottom bar). Layers in `stage-assets/site/` (`common/page-layers.js`).
- **Sound:** only the four signature sounds (whoosh, tick, pop, click), **no theme song on these clips** (MTG, 29 Nov 2026), a calm outro
  composed in `common/mix.py` (pad, bells, air), about 6 dB under the voice, fading to silence on the last frame. Master -14 LUFS, TP -1.5.
- Honest: no amounts, no price talk, tokenized stocks follow the real share price, Mint Points can turn into MINT when approved.

## Every clip ships with

A thumbnail (`cover.html`, 1080 x 1920, key text inside the 3:4 grid crop y 240 to 1680) and a posting pack marked per platform
(YouTube Shorts title and description, TikTok, Instagram Reels, Facebook Reels, Telegram status under 200 characters): plain text code
blocks, label, blank line, `👉 mtgtribe.com/mint 👈`, one calm line, his signature, hashtags last (`clipN/pack.py` checks dashes and lengths).

## Rebuild

Needs: the call video (MTG's Drive file `1Umae7dNPcwuuZWg90c3KsKjW6dQSlIrt`, 640 x 344, founder tile at x 223 to 415), ffmpeg,
`pip install faster-whisper torch` (CPU), the Real-ESRGAN weights `realesr-general-x4v3.pth` and `realesr-general-wdn-x4v3.pth`
(github.com/xinntao/Real-ESRGAN releases v0.2.5.0) next to `common/sr/srvgg.py`, and in the stage folder
`npm install three@0.160.0 @fontsource/montserrat@5.0.19`. The scripts still carry the scratchpad paths of the session that made them:
change them to your folders (`mix.py` imports `common/mtg_ending.py` for the four sounds).

1. Pick lines from `founder-call-transcript.txt`, check every second is the founder's tile, write `edl.json` (source seconds) with cut
   points on quiet spots (loudness at 20 ms steps).
2. `cut.py` (audio sped 1.06, frames named by source frame), `up.py` (sharpen), Whisper on `talk_raw.wav` -> `words_raw.json`.
3. `gen_tl.py` -> `stage/timeline.js` and `mixcues.json`; the stage is served over http (`python3 -m http.server`) because of ES modules.
4. `render.js test t1,t2,...` to look, `mix.py`, `build.sh` (4 render workers, then x264 CRF 17), `qa.py` (speech to text, loudness, contact sheet).
5. `cover.js` for the thumbnail, `pack.py` for the posting pack.

Clip 1 "Stocks Dropped In Your Wallet" (clip1/), clip 2 "Why He Built MoveMint" (clip2/), clip 3 "Even The Founder Can't Open Your
Wallet" (clip3/, 30 Nov 2026), clip 4 "AI Checks Every Push-Up, But The Workout Is Optional" (clip4/, 30 Nov 2026). Next on MTG's list:
"nothing to claim, sell any time" (11:59), "check every drop yourself" (54:21).

**Clip 5 "He Got Rug Pulled. So He Built This." (clip5/, 30 Nov 2026) and why its format is different.** MTG on clip 4: "these clips are
getting boring ... more or less the same thing ... find something unique, something more compelling." Clips 1 to 4 each explained a feature
with the same rhythm (founder, 3D cutaway, founder). Clip 5 tells a story instead (1:07:54 to 1:09:20: rug pulled and scammed, crypto needs a
change, it needs a movement, the name, "I'm building for someone" for his first child on the way), and its format is new:
- a **cold open** on the rawest line over a literal 3D rug pull (a coin on a red rug, the rug yanked, the coin falls), then SCAMMED stamped
  in red and A MILLION TIMES; the hook still sits on frame 0 and the link pill is still always on screen;
- a **dictionary card** that teaches the word (Rug Pull (noun): when the people behind a coin take the money and disappear);
- **kinetic words** instead of 3D: MOVEMENT drops in letter by letter, then MOVEMENT turns into MOVEMINT (the E flips into an I, MOVE + MINT);
- **mood**: film grain, a red cast while he talks about being scammed, a warm gold cast and the calm outro starting 9 dB under his voice on
  the last line (`outroFrom` in `mixcues.json`, `duck` in `mix.py`).
His swear words are cut out cleanly ("It needs a movement. Literally.", "I don't sleep."), and the name card of the caller (Kent) covered
"I've been rug pulled" (4080.5 to 4083.7), so that line is the cold open over the 3D scene; `cut.py` also swaps any name-card frame
(left edge darker than 60) for a founder frame. Next time, pick the moment first by what it makes people feel (story, contrarian stance,
humour, surprise), not by which feature is left. Still open from the call: "I could pump it, I won't" (1:01:00, slow and steady) and the
rock-and-roll plant (56:08, his voice over our animation, he is not on camera there).

Clip 4 notes: lines from 44:28 (push-up contest, up-downs and burpees next), 44:49 (AI tracks every move, perfect push-ups only), 44:55
("so yes, there's other ways to work out and play the game and earn"), 46:29 (walking, sprints, catching things), 45:02 (updates every day)
and 47:57 (the twist: "you don't have to work out at all, you still earn the rewards"). Left out: the "10,000 tokens" prize, the $500
question, "dividends" on screen (he says the word; the screen says stocks and metals). **The caller's tile (orange hoodie) takes over the
screen three times while the founder talks** (2666.8 to 2668.4, 2673.7 to 2676.2, 2877.0 to 2878.2): `cut.py` finds every such frame
(chest area R minus B above 50) and swaps in the nearest founder frame of the same line, and the burpees line sits under a cutaway. Run the
final speech to text with fillers kept (`initial_prompt="Um, uh, so, I I just."`): it found "So I just, I just", "Um, I am" and
"there's a lot, there's a lot to come", which the plain pass had hidden. Captions start only once the link pill has risen (hook end + 0.5 s).

Clip 3 notes: lines from three moments of the call, in a new order that builds (34:33 the decentralized wallet and "if I wanted to get
access to your wallet, I couldn't", 28:55 "any wallet", 51:31 "it's all automatic ... wherever you're holding your tokens"). Left out: the
$500 private deal and "I send you the tokens". `GAP` in `cut.py` adds a breath before a line; the 51:31 line starts on the founder's first
frame (3091.72 s, the caller's name card is on screen until then). "Any wallet" is shown as **Any Solana Wallet** (only a wallet that holds
Solana tokens can receive MINT). Cutaways: a face scan and a gold padlock (3D), SOL, MINT and stocks flying from MoveMint to Phantom (3D),
the wallets he named (2D: Phantom, Trust Wallet, Jupiter, SafePal, letters on colour, no logos), rewards landing in three wallets (3D).
