# "Everybody Sees The Game": the Parity video (MTG, 18 Dec 2026)

MTG asked for it in three rounds, the same day:
1. "a professionally made video that will paint a clear picture of what that card says ... make the viewer feel like they are seeing real
   action, live and in person!" (no voice, no theme music): the first cut, 36 s, music only.
2. "Fix the small issues ... the gap text should be inside the box ... have a deep voice narrator narrating what is happening ... with
   enthusiasm, with energy ... finish strong" and "give it to me in different sizes ... 9 by 16, 16 by 9, and a square ... even the sizes
   that I didn't mention", then Parity's full story text: "give this more context ... even the name of the character ... so that the person
   who is watching this video can understand it even much, much better ... rich with action, with context, with sense", and "the CTA part ...
   must stay on the screen even after it has completely finished playing."
3. The narrated cut, below.

**The narrated video:** 1:43, five sizes, in `parity/media/`:

| File | Size | For |
|---|---|---|
| `parity-everybody-sees-the-game-9x16.mp4` | 1080x1920 | TikTok, Reels, Shorts, Stories, WhatsApp and Telegram status |
| `parity-everybody-sees-the-game-4x5.mp4` | 1080x1350 | the Instagram and Facebook feed |
| `parity-everybody-sees-the-game-1x1.mp4` | 1080x1080 | feeds, WhatsApp, X, LinkedIn |
| `parity-everybody-sees-the-game-16x9.mp4` | 1920x1080 | YouTube, the website's laptop player, Facebook and X landscape |
| `parity-everybody-sees-the-game-2x3.mp4` | 1000x1500 | Pinterest |

The first, music-only cut stays as `parity-everybody-sees-the-game*.mp4` (36 s, 9:16). Neutral, both: no MTG name, logo, theme song or
signature on screen (the narrator is MTG Master Voice V3, his only approved voice, but it never says his name), so every builder's copy can
use them. Nothing is on a page or an account yet: that waits for MTG's OK.

## The story (cues in `stage/timeline.js`, from `timeline.py`)

The narration (one V3 request, `[deep voice]` and `[like a sports commentator]` delivery tags, pitch -1.5, 18 lines) is Parity's own story
with two short teaching lines added: what a prediction market is, and Parity's three steps. The first part is locked to the music; after the
hit every card, board and line appears on the word that names it.

| Narration | Picture |
|---|---|
| "Panama City. Final second. Number eleven rises, and lets it fly!" | LIVE, the release (shot a, gentle slow motion), the clock 0.3 to 0.0, the buzzer |
| "The clock hits zero! The ball is in the air. Thousands of fans, all hoping for one outcome." | the ball in the air (s1), the crowd (b) |
| "And Papi? Papi is cheering for Panama." | the name tag PAPI, Cheering for Panama, pointing at him (the teal mascot) |
| "But there's another game being played, entirely." | the ball slows to a stop over the rim (c) |
| "Everybody sees the game." / "But not everybody, sees the market." | freeze in the music's silence; the hit on "not everybody" |
| "On a prediction market, people buy YES or NO ... The price is the crowd's best guess ... the side that turns out right, pays one dollar." | the card How A Prediction Market Works, three lines on their words |
| "But across prediction markets, the same event can be priced differently. On one platform, YES costs forty one cents. On another, NO costs fifty five cents." | the ring and the two boards (as on the page) |
| "Together, that's ninety six cents. And one of them pays a full dollar. That's the gap." | Together 96c, One side pays $1.00, Gap 4c |
| "Shot goes in? YES pays one dollar." / "Shot misses? NO pays one dollar." | the swish (c) and the fans (f), rewind, the rim out (d) |
| "If both positions are executed, and the contracts settle as expected, it doesn't matter whether the shot goes in, or misses." | both endings side by side, then "Either way, one side pays $1.00." |
| "The opportunity lies in the difference between the prices. Not in the outcome of the game." | over the fans; the 96c bar with its 4c gap |
| "But gaps like this can close in milliseconds. Finding them, filtering out the false ones, and executing with speed and precision. That's where Parity's technology comes into play." | Parity's Technology: 1 Find the gaps, 2 Filter out the false ones, 3 Execute, each ticked on its word; the bar: found, checked, both sides in, closed |
| "So let the fans predict the outcome. Let the AI find the inefficiencies." / "And Papi? Papi can enjoy the game." | Papi with his popcorn while the fans panic |
| "Same event. Two prices. Parity finds the gap. Ask the person who shared this video for your invitation." | the end card; the button on "Ask" |
| "Everybody sees the game. Now, you see the market." | the music falls silent again and hits on "Now"; the end card and its button stay to the last frame (3.6 s) |

Honest: no returns, rates or income; Parity's own condition spoken in full; Parity's risk line on the end card.

## How it is made

1. **Key frames** (HeyGen create_image, gpt-image-2.6, from Parity's picture `tools/parity/material/2026-12-18-everybody-sees-the-game.jpg`):
   kwide (the picture without its text, 9:16), krelease (clock 0.3), kcrowd (Papi and his friend), khoop (the ball over the rim, 0.0), krelax (Papi with popcorn).
2. **Shots** (image_to_video, 5 s): a = Kling 4.5 from krelease to kwide (start and end frame pin the ball's flight); c = Kling 4.5 swish;
   d = Kling 4.5 rim out (c and d start from the same picture, so the freeze, the rewind and the second ending join without a jump); b, e, f,
   s1 = HeyGen Video 1 (s1, its first 1.5 s only: its ball later flies at the camera).
3. `python3 tools/parity-game/prep.py WORK` (frames and `stage/data.js`), `python3 tools/parity-game/timeline.py WORK` (WORK/voice.json from
   create_speech with word timestamps: writes `stage/timeline.js` and WORK/timeline.json).
4. **Picture, per size:** `FMT=916|45|11|169|23 node tools/parity-game/render.js tools/parity-game/stage OUT 6`. The titles, boards and cards sit
   on one 1080x1920 plane that `FMTS` in game.js scales and places per size; the footage is framed per size around its subject (`CROP`), the
   ring follows the ball in every size; 16:9 puts the footage in a framed panel over a blurred copy, with the words beside it, and its split
   screen side by side; the panel sits in the middle during the live action (no words beside it yet) and glides left in the
   last 0.7 s before the freeze (`slide()` in game.js), so the opening never leaves the right side empty. `window.QA()` lists any text that leaves its box or the frame, or two text blocks that overlap: check every size
   (a moment list and a Playwright loop, as in the 18 Dec session) before a render.
5. **Sound:** `python3 tools/parity-game/mix.py WORK` (voice bus with warmth and presence; the bed, music plus crowd plus the shots' sound,
   ducks under the voice by itself; accents on top; -15 LUFS, true peak -1; `STEMS=1` also writes the voice and the bed alone: every line was
   7.5 to 23.6 dB above the bed on 18 Dec).
6. **Encode:** `ffmpeg -framerate 30 -i OUT/f%05d.jpg -i WORK/mix.wav -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart ...`.

**Kept privately** (R2 bucket `prenet-media`, folder `parity-game/`): the key frames, the shots, the music, and both narration takes with
their word timings (`voice/2026-12-18-narration-v1.*` and `-v2.*`), so any re-edit costs no credits.

**Credits:** 115 for the first cut (12 key frames, 87 for the three Kling shots, the rest HeyGen Video 1), then two V3 voice requests for
the narration (the first was replaced the same day by the richer script).
