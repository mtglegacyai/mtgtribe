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
4. "The narrator is not saying the words in full ... invitation ... market ... Every word, each and every single word must be pronounced in
   full ... to the last letter" and "if you find another way of making [the button] more punchy, more impactful without making it too long":
   the full-words version, below (1:50).
5. "Approved, now put my URL on the CTA button ... animate it ... pointing fingers from all directions, from above, below, left and right ...
   the commentator says the strongest call to action ... put it in the section that was actually created for this video ... the horizontal
   one ... with a beautiful thumbnail ... put it live ... I will use the rest of the videos for other people": **MTG's own cut**, below.

**The narrated video:** 1:50, five sizes, in `parity/media/` (the full-words version replaced the 1:43 one under the same names):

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

## MTG's own cut (`VARIANT=mtg`, 18 Dec 2026): live on mtgtribe.com/parity

`parity/media/parity-everybody-sees-the-game-mtg.mp4` (720p) and `-mtg-1080p.mp4`, 16:9, 1:54, first in the laptop of the game card (`#v-game`,
`VIDEOS['game']` and `game_video()` in `parity/_build/build.py`; cover `parity/img/parity-game-cover-*.webp` by `cover.py`). The same video as the
neutral cut until the end card; then: "Same event. Two prices. Parity finds the gap." (the "Ask the person who shared this video" line is left
out), the button **mtgtribe.com/parity** appears, "Everybody sees the game. Now, you see the market." on the music's hit, then a second V3
request (`voice-cta.wav`/`.json` in WORK, the same delivery and pitch, about 1 credit): "Your invitation is waiting! Go to MTG tribe dot com slash
Parity, and claim your place today!" BY INVITATION ONLY stamps in on "invitation", four pointing fingers (👇 above, 👆 below, 👉 left, 👈 right,
Noto Color Emoji) fly in on "Go" and keep tapping toward the button, the button punches on "MTG", "Claim your invitation today" on "claim",
and all of it holds 3.6 s to the last frame. In 16:9 the end card is a landscape layout at full size (`#endui.wide`: Parity left, the address and
the fingers right) so the address reads in a small laptop on a phone; the tall sizes use `endm` in game.js. Build: `VARIANT=mtg timeline.py`,
`VARIANT=mtg mix.py`, `VARIANT=mtg FMT=169 node render.js ...`. The page now plays the vertical cut (below); builders' copies
(`parity/_build/standalone.py`) play the neutral 9:16 in the same place.

**Vertical (MTG, 18 Dec 2026: "Yes" to a 9:16 of his cut, then "Replace the horizontal video with the [vertical one], leave the thumbnail as is, the
vertical video looks much better"):** `parity-everybody-sees-the-game-mtg-9x16-1080p.mp4` (1:54, his address: his page's game card plays it in the
pop-up phone from the same laptop thumbnail, `-mtg-9x16.mp4` is its 720p for phones; also for Reels, Shorts, Facebook, WhatsApp and Telegram status) and `parity-everybody-sees-the-game-tiktok-9x16.mp4` (`VARIANT=tiktok`, 1:51): TikTok's rules
(`tools/prenet-shorts/README.md`: "links only as 'link in bio'", in the voice and on screen), so the spoken address is left out (the voice ends
on "Your invitation is waiting!") and the button reads **Link In Bio**, the same four fingers around it. No new credits.
**Retired 19 Dec 2026** (MTG: "Never use 'Link in bio' CTA ever again on any of my videos. Always use the given website address"): TikTok gets
MTG's own vertical cut, and `VARIANT=tiktok` stops with a note.

## Leo's voice (MTG, 18 Dec 2026: "Swap the commentator voice with Leo voice, the voice we used for Bitcoin Wealth Leo character")

HeyGen **Leo deep (MTG mascot lion)**, `4ec6a65bf38040b680767204ad759374` (the Bitcoin Wealth presentation's voice: pitch about 98 Hz there, 93 Hz in
its preview, MFCC match 0.97 against 0.88 for the other Leo), no pitch shift, the same script and tags. Its own WORK (takes in the private bucket,
`prenet-media/parity-game/voice/leo/`): `patches.json` (its "contracts settle" place, for `fixtake.py`), `mix.json` (`{"voice": 0.74}`: Leo's take
is about 2.5 dB hotter, this keeps the approved voice-to-arena balance). Leo's call to action needed `<pron ipa="/ˈpærɪtʰiː/">Parity</pron>` (a crisp
t; without it "slash Parity" was heard as "slash parody"). His slower first line makes the opening slow motion 0.74 (`RATE_A` adapts), and his longer
"Everybody sees the game." holds the music's quiet break 1.55 s longer (mix.py bridges it with soft pieces of the tail, never the hit). 2:02 in his
voice. **Approved and live on MTG's page the same day** ("Approved, put Leo's version live"): `parity/media/parity-everybody-sees-the-game-leo-9x16*.mp4`.
Every other cut followed in Leo's voice the same day (no new credits): the neutral five sizes (1:57, `parity-everybody-sees-the-game-<size>.mp4`,
the copies' `-9x16-720p` and `-16x9-720p`), MTG's horizontal cut (`-mtg-1080p.mp4`, `-mtg.mp4`, 2:02) and the TikTok cut (`-tiktok-9x16.mp4`, 1:58).
The `-mtg-9x16*` files are the earlier MTG Master Voice V3 page version, kept, no longer live.

## Leo's voice (MTG, 18 Dec 2026: "Swap the commentator voice with Leo voice, the voice we used for Bitcoin Wealth Leo character")

HeyGen **Leo deep (MTG mascot lion)**, `4ec6a65bf38040b680767204ad759374` (the Bitcoin Wealth presentation's voice: pitch about 98 Hz there, 93 Hz in
its preview, MFCC match 0.97 against 0.88 for the other Leo), no pitch shift, the same script and tags. Its own WORK (takes in the private bucket,
`prenet-media/parity-game/voice/leo/`): `patches.json` (its "contracts settle" place, for `fixtake.py`), `mix.json` (`{"voice": 0.74}`: Leo's take
is about 2.5 dB hotter, this keeps the approved voice-to-arena balance). Leo's call to action needed `<pron ipa="/ˈpærɪtʰiː/">Parity</pron>` (a crisp
t; without it "slash Parity" was heard as "slash parody"). His slower first line makes the opening slow motion 0.74 (`RATE_A` adapts), and his longer
"Everybody sees the game." holds the music's quiet break 1.55 s longer (mix.py bridges it with soft pieces of the tail, never the hit). 2:02 in his
voice. **Approved and live on MTG's page the same day** ("Approved, put Leo's version live"): `parity/media/parity-everybody-sees-the-game-leo-9x16*.mp4`.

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
| "Same event. Two prices. Parity finds the gap. Ask the person who shared this video for your invitation." | the end card; the gold button **Ask For Your Invitation** on "Ask" (a shine crosses it every 2.4 s), "from the person who shared this video" under it on "person", the pill **BY INVITATION ONLY** stamps in on "invitation" (Parity joins by personal invitation) |
| "Everybody sees the game. Now, you see the market." | the music falls silent again and hits on "Now"; the end card and its button stay to the last frame (3.6 s) |

Honest: no returns, rates or income; Parity's own condition spoken in full; Parity's risk line on the end card.

## How it is made

1. **Key frames** (HeyGen create_image, gpt-image-2.6, from Parity's picture `tools/parity/material/2026-12-18-everybody-sees-the-game.jpg`):
   kwide (the picture without its text, 9:16), krelease (clock 0.3), kcrowd (Papi and his friend), khoop (the ball over the rim, 0.0), krelax (Papi with popcorn).
2. **Shots** (image_to_video, 5 s): a = Kling 4.5 from krelease to kwide (start and end frame pin the ball's flight); c = Kling 4.5 swish;
   d = Kling 4.5 rim out (c and d start from the same picture, so the freeze, the rewind and the second ending join without a jump); b, e, f,
   s1 = HeyGen Video 1 (s1, its first 1.5 s only: its ball later flies at the camera).
3. `python3 tools/parity-game/prep.py WORK` (frames and `stage/data.js`), `python3 tools/parity-game/fixtake.py WORK` (once: words the take
   itself swallowed, today the double "s" of "contracts settle"; keeps the untouched take as voice-take.*), `python3 tools/parity-game/timeline.py WORK`
   (WORK/voice.json from create_speech with word timestamps: writes `stage/timeline.js` and WORK/timeline.json).
   **Every word in full (MTG, 18 Dec 2026):** HeyGen's end time for the last word before a pause runs 0.2 to 0.6 s early (it marks "mar"
   of "market"); the first narrated cut was cut there and lost "ket" and "tion". timeline.py now measures every word's real end in the take
   (the last 10 ms above -50 dB before the next word), cuts after it, counts every pause from it, and refuses lines that overlap. Never cut
   narration on HeyGen's end times alone, in any video. Then check a transcription of the final mix against the script, word by word.
4. **Picture, per size:** `FMT=916|45|11|169|23 node tools/parity-game/render.js tools/parity-game/stage OUT 6`. The titles, boards and cards sit
   on one 1080x1920 plane that `FMTS` in game.js scales and places per size; the footage is framed per size around its subject (`CROP`), the
   ring follows the ball in every size; 16:9 puts the footage in a framed panel over a blurred copy, with the words beside it, and its split
   screen side by side; the panel sits in the middle during the live action (no words beside it yet) and glides left in the
   last 0.7 s before the freeze (`slide()` in game.js), so the opening never leaves the right side empty. `window.QA()` lists any text that leaves its box or the frame, or two text blocks that overlap: check every size
   (a moment list and a Playwright loop, as in the 18 Dec session) before a render. A cue game.js asks for that timeline.js lacks stops the
   page, and render.js stops on any page error (18 Dec: a lost `T2B` once hid "Not everybody sees the market." without a word).
5. **Sound:** `python3 tools/parity-game/mix.py WORK` (voice bus with warmth and presence; the bed, music plus crowd plus the shots' sound,
   ducks under the voice by itself; accents on top; -15 LUFS, true peak -1; `STEMS=1` also writes the voice and the bed alone: every line was
   8.6 to 23 dB above the bed in the full-words version). The ducking also hears the voice 0.3 s late, so the music stays down through a soft
   ending ("ket", "tion") and only then comes back; each line's ending (past HeyGen's end time) is lifted 5 dB; the two lines on the music's
   hits get +2.5 dB; the bed +2 dB to keep the approved arena level. The ducking key is padded to the video's end (`apad`): without it the
   ducked bed stopped with the last word, so the music cut out about 3 s before the end (fixed 18 Dec in every cut). The music's quiet break before the big hit is held longer (`MUSIC_GAP`,
   0.51 s) so "Everybody sees the game." ends in full before the hit; the opening slow motion is 0.80 (was 0.866) so "lets it fly!" ends
   before the buzzer.
6. **Encode:** `ffmpeg -framerate 30 -i OUT/f%05d.jpg -i WORK/mix.wav -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart ...`.

**Kept privately** (R2 bucket `prenet-media`, folder `parity-game/`): the key frames, the shots, the music, and both narration takes with
their word timings (`voice/2026-12-18-narration-v1.*` and `-v2.*`; the patched take and its timeline as `-v2-full-words.*` and
`2026-12-18-timeline-v3-full-words.json`), so any re-edit costs no credits.

**Credits:** 115 for the first cut (12 key frames, 87 for the three Kling shots, the rest HeyGen Video 1), then two V3 voice requests for
the narration (the first was replaced the same day by the richer script).

## The cut on his page (`VARIANT=site`, MTG, 19 Dec 2026)

MTG: "change the call to action to tell the person who is already on my website ... there is no point in telling them to go to mtgtribe.com/parity
because they are already there ... a strong call to action that tells them to click the button and register and create their account ... [not] for
free ... to get started with Parity, they need to fund their account with a minimum of $1,000 ... put it onto my website, replacing the one that's
already there." So his page plays `parity/media/parity-everybody-sees-the-game-site-9x16.mp4` (720p) and `-site-9x16-1080p.mp4` (2:08, 9:16, in the
pop-up phone from the same laptop thumbnail). The video is Leo's MTG cut until the end card; then a new Leo request (`voice-cta-site.wav`/`.json` in
WORK, `CTA_SITE` in timeline.py, the same delivery tags, about 1 credit): "Your invitation is right here, on this page! Tap any gold Join button,
register, and create your account. Then fund it with a minimum of one thousand dollars, and claim your place today!" (every Join button on his page
is gold: "Join Parity Now" and the bottom bar's Join). On screen: YOUR INVITATION IS RIGHT HERE stamps in on "invitation", the four fingers fly in on
"Tap", the button reads **Join Parity Now** (no address) and punches on "Join", "Register and create your account" on "register", the gold pill
**Minimum To Start: $1,000** on "minimum", all of it held 3.6 s to the last frame. Build: `VARIANT=site timeline.py`, `VARIANT=site mix.py`,
`VARIANT=site FMT=916 node render.js ...`. Every other platform keeps his own cut with the address (`VARIANT=mtg`): this one only makes sense on his page.
