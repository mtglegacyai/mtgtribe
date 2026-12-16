# ClickBaitPays shorts: one short teaser a day for the socials (MTG, 8 Dec 2026)

MTG: "I've been loving the explainer videos we've been making for Prenet, where my avatar is there, at the top of the video ... create
the similar explainer videos for clickbait pays. I do not want to take my step-by-step tutorial videos and my normal explainer videos
and post them on the socials. I want them to stay on my website ... 1 to 2 minutes ... more like teasers ... point the traffic to my
clickbaitpaysus.com website ... churn out these videos on a daily basis ... let's do the first one right now ... if I like it, then
we'll just build on that."

The website keeps the long explainers and the tutorials. These shorts exist to send people to https://clickbaitpaysus.com.

## The format (episode 1 is the reference until MTG says otherwise)

- **60 to 120 seconds**, one or two topics from the world of traffic, leads and marketing (what traffic is, clicks, leads, conversions,
  real eyeballs, campaigns that run while you sleep), even when the topic is not on the website. **Tease, never teach it all:** name
  the deeper things (campaigns, Login Ads, staggering, the 7 levels, the calculators) and send people to the website for them.
- **Every episode names:** MTG's income streams in his order (Bellver Cards, PRENET, MoveMint, Bitcoin Wealth, JetUP, Aureus Alliance;
  spoken "Bellver Cards, Prenet, Move Mint, Bitcoin Wealth, Jet Up, Aureus Alliance") and the categories (network marketing, MLM and
  affiliate programs, digital products, stokvel programs said "stock-fell programs", smart contract platforms, your own business); ClickBaitPays is a traffic source AND an
  income stream with streams inside it (paid for the ads you view, 10% of the campaigns your referrals buy): win, win, win;
  sign-ups are never promised (one calm line); the website copy (clickbaitpaysus.com/yourname, your link on every button).
- **Calls to action, like the website explainers:** clickbaitpaysus.com said at least twice ("clickbait pays us dot com"), big on
  screen the moment he says it and to the last frame; "Got a link? Get it seen."; the series quote "One ad. The right person. The
  right time." (tools/cbp/VIDEOS.md, SERIES_QUOTE). No WhatsApp group line (the job is traffic to the website).
- **MTG on camera:** HeyGen look "MTG Blazer Profile (talking head)" `31b9f6af40d5d3878589f987658bcf64` on Avatar 6 (the default
  engine), `create_video_from_avatar` with the voice file as `audioUrl`, 1:1, 1080p. One square render makes both sizes.
- **Voice:** MTG Master Voice V3 only, one request with word timestamps (no model override, no break tags). Credits per episode: one
  speech request plus one avatar render of the same length.
- **Look:** ClickBaitPays' own (cbp.css): deep purple night (#080015), neon cyan #00e5ff and magenta #ff00ff, gold for wins,
  Orbitron for headlines, Poppins for words, the ClickBaitPays disc logo top left, the small clickbaitpaysus.com pill top right,
  MTG in a circle with a turning cyan, magenta and gold rim, a neon floor grid. Captions: cyan key words, the address as a cyan pill.
- **Sound:** the PRENET explainers' mix (`mix.py`): his voice at -16 LUFS, "They Call Me MTG" in full under the end (51 s, -29 LUFS,
  +3 dB after his last word), the four signature sounds on the cues, master -14 LUFS. The slogan is on the end card, never in his voice.
- **Thumbnails, hooks, descriptions and the posting pack come after MTG approves an episode.** MTG posts on Pinterest too now.

## Build (per episode, `epNN/`)

1. `script.py` (the paragraphs) and `cues.py` (how words show in captions, key words, the sounds). V3 with word timestamps: save
   `voice.json` (`{"words": [[w, a, b], ...]}`) and `voice.wav` in a build folder outside the repo.
2. Avatar render from the same audio URL; `avatar.mp4` into the build folder; `bash frames.sh avatar.mp4 BUILD/stage/av` (check the
   ceiling rows stay clean: no hair above row 10).
3. `BUILD/stage/`: `stage.html`, `fonts/` (Orbitron.ttf, Poppins-ExtraBold.ttf, Poppins-Black.ttf), `logo-disc-256.webp`,
   `mtg-tribe-logo.webp`, `s/` (the stream tiles from `cbp/assets/s/`, plus `tools/cbp-shorts/assets/`: the Bellver logo without its tiny
   "Card" word and the MoveMint robot cut out).
   **The top row of streams is designed in the stage, not pictures** (MTG, 8 Dec 2026: "crystal clear and clean and readable ... the
   gold Bellver card ... MTG Tribe as the name on the card"): the gold Bellver card (MTG TRIBE, VISA, number masked), PRENET with its
   own line "Build Once. Connect To What's Next." (from /prenet), MoveMint with the robot and MTG's line "Hold MINT. Earn Tokenized
   Stocks.". Every word on a card at least 18 px; nothing inside a card touches.
4. `python3 gen_tl.py BUILD/voice.json BUILD/stage <avatar frames>`. In `stage.html` every element names its word: `data-c="para:word"`.
5. `python3 mix.py BUILD` (needs `theme.mp3` in BUILD: MTG's song, never in the repo).
6. `BUILD=... node render.js v|h test t1,t2 OUT`, then `range` for every frame; x264 CRF 18 with `mix.wav`.
   The ranges must reach round(T x 30) frames (T from gen_tl.py): episode 1 v2 runs 102.6 s, so 3,079 frames, not 3,000.
7. QA: speech to text, frames at full and phone size, no dashes, addresses right, nothing private.
   **Nothing overlaps or touches** (MTG, 8 Dec 2026: "make sure that nothing overlaps. Nothing is touching each other ... Everything
   has a nice space"): `BUILD=... node check_overlap.js` must say NOTHING OVERLAPS (every box of every scene, 10 px apart, in both sizes).
   Groups of chips go in a flex-wrap row with gaps, never at hand-placed positions.
8. **Say "leads" as "leeds" in the voice text** (V3 says "lads" or "leds" for "leads"; MTG, 8 Dec 2026: "It's a lead"). Captions
   show "leads" (`SHOW` in cues.py). Check each such word alone with speech to text.

## Episodes

1. **A Secret, Not A Business** (8 Dec 2026, 1:39): what traffic is (clicks, leads, sign-ups), whatever you promote, a TikTok live
   ends but ClickBaitPays runs 24/7, 1 account 3 wins, the teaser list, your own copy, the quote. v2 (MTG's notes, 8 Dec 2026): no
   overlapping boxes, "leads" said right, "stokvel programs" and "smart contract platforms" added. v3: the designed top-row cards.
   **Approved by MTG (8 Dec 2026: "100% happy with version 3 ... we have the most powerful hook ... keep this momentum and just build on
   it").** Posting pack: `ep01/POSTING-PACK.txt` (hooks to rotate, YouTube, Shorts, TikTok, Reels, Facebook, Pinterest, Telegram,
   WhatsApp). Thumbnails in every shape: `tools/youtube-thumbnails/cbp-short-01/` (`node shoot.js OUT_DIR`). Every next episode gets
   the same kit after MTG approves it.

2. **Fresh Eyes, Not The Same 50** (9 Dec 2026, 1:44): posting to the same 50 people is a traffic problem, not a marketing problem;
   the same circle versus fresh eyes; the best shop on a quiet street moved to a busy street; whatever you promote; ClickBaitPays as
   the busy street (campaigns, login ads, 24/7); an income stream too; honest line (nobody can promise sign-ups); the teaser questions,
   your own copy, the quote. Build: `ep02/` (1 V3 request, 1 avatar render). **Approved by MTG (9 Dec 2026: "Approved").**
   Posting pack: `ep02/POSTING-PACK.txt`. Thumbnails: `tools/youtube-thumbnails/cbp-short-02/` (`node shoot.js OUT_DIR`).
3. **More Lines In The Water** (16 Dec 2026, 1:45): why some people get sign-ups and others don't (how many people see the link), fishing:
   one line in a small pond versus many lines in a big lake (a big lake doesn't guarantee a bite), the funnel (see, click, join: that's
   normal), MTG's streams in his order of 15 Dec 2026 (PRENET, Parity, Bellver Cards, MoveMint, JetUP, Aureus Alliance; a designed Parity
   card), ClickBaitPays as the big lake, the series parts. **Approved by MTG (16 Dec 2026: "Approved").** Posting pack pasted in the chat,
   record `ep03/POSTING-PACK.txt`. Thumbnails: `tools/youtube-thumbnails/cbp-short-03/`.
   **From episode 3 on, the spoken stream list is MTG's order of the day** (`streams.json`), never the list in this README's format notes.
