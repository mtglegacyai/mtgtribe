# Zola walking explainer (MTG, 4 Dec 2026)

MTG: "stop using [my avatar] ... continue using the lady ... I want her to walk while she's speaking ... everything in sync ...
soft raindrops ... light, but it doesn't stop raining ... the chart ... moved on the screen ... include more things like that ...
up to 1 minute ... she mustn't explain something halfway ... strong call to action ... make sure that she says mtgtribe.com".

The series format: one topic per video, explained in full, 15 to 60 s. This first one: "What if your crypto wallet could
collect stocks?" (51.6 s), CTA "MTG-tribe dot com slash mint" (spelled like that for the Tori voice: it then runs as one word).

## How it is made

1. Voice: HeyGen Tori (speed 1.05) with word timestamps -> `words.json` (the raw wav stays outside the repo).
2. Look: Zola mid-stride on the park path (`create_image` with her portrait as reference, then `create_photo_avatar`).
3. ONE Avatar 6 render of the whole script (walking motion prompt). **Never splice takes or hold a frame while she speaks**:
   that is what broke the lip sync on MTG's avatar. The only held frame is after her last word, under the end card.
4. `reframe.py take.mp4 stage/av 230 670`: a gentle virtual camera keeps her face the same size and place.
5. `build.sh`: `gen_tl.py` (titles, captions, cues from the words; `VO_OFF` 0.023 = where HeyGen placed the voice),
   `mix.py` (voice -16 LUFS, a made rain bed at -30 LUFS that never stops, stepping back 5 dB under the address,
   soft signature sounds, master -14 LUFS / TP -1.5), Playwright render of `stage/stage.html`, x264 CRF 17.
   The stage needs the fonts, logo and node_modules from the earlier MoveMint shorts kit next to it.

## Moving graphics
MINT coin and Solana tag; 20 bars rising with the 20+ counter; the wallet filling (Apple, Nvidia, Google, Coca-Cola,
McDonald's, gold, silver); the checks; the live, scrolling price chart (real shares vs tokenized stock, "never guaranteed");
1ST with confetti; the padlock and key; the 3 steps; +20% counting up with the bonus bar growing by a fifth; the link pill
lighting up word by word as she says it; the end card.

## Checks before MTG sees it
- `qa/lipsync.py video.mp4 voice.wav`: mouth shape vs voice loudness. Her take: mouth leads by 2 to 3 frames, steady from
  start to end (natural speech leads by about 100 to 200 ms); any drift or a jump between windows means something is wrong.
- Whisper small and medium on the final file: "mtgtribe.com slash mint" and "Meet MoveMint" must come through.
  No sound effect may land on the first 150 ms of a key word (a whoosh turned "Meet" into "Eat").

## v2 (MTG, 4 Dec 2026): lip sync to the letter, no background
MTG: "I'm still not happy with the lip sync. It's not exactly to the split second each word is said ... get rid of the
background ... leave only the transition effects sounds."

- **No background bed.** `mix.py` keeps the rain generator but silences it (`RAIN=1` brings it back): her voice and the
  four effect sounds only.
- **Why a time shift could not fix the lips:** the walking take was early on some words ("Meet": the lips opened before
  the M) and late on others ("slash mint"). `qa/mouthsheet.py` shows it: mouth close-ups, 40 ms apart, over the waveform.
- **The fix:** HeyGen `create_lipsync`, mode `precision`, on the same walking take with the same voice (cfr, no dynamic
  duration, keep the format): about 1.5 credits a second (a 12 s test cost 18; the full 49.6 s about 75). Its output
  keeps the voice at 0 ms and lines up with the take to under half a pixel, but the face comes back softer (about half
  the detail). So `mouthpatch.py orig_frames lipsync_frames out_frames` keeps the sharp take and blends in only the
  mouth and chin (a soft oval from YuNet's mouth corners, sharpened back and colour matched). Then `reframe.py` as before.
- Checks: lips closed on the M of "Meet" and "MINT" as the sound starts; `qa/lipsync.py` moved from a 2 to 4 frame mouth
  lead to 0 to 1 frame (exact on the address); Whisper small and medium hear "mtgtribe.com slash mint".
- For the next videos in the series: render the walking take, then the precision lip sync and the mouth patch, every time.

## The series: one video per topic, down the /mint page (MTG, 4 Dec 2026)
"We're starting from the top and going down the website ... covering each and every single bigger topic ... anything from
15 to 60 seconds per video." Order (from `mint/index.html`): 1 the hero, "Your wallet collects stocks?" (done, live);
2 "3 Ways MoveMint Rewards You" (hold, share, move: `v2-three-ways/`); 3 "MoveMint Explained With Pizza" (`v3-pizza-shop/`,
made 4 Dec 2026 with Zola; the same evening MTG asked for himself instead: "replace Zola with my avatar ... the one where I'm
wearing a blazer and a white t-shirt ... make me walk", so video 3 is presented by MTG, see "MTG as presenter" below); what can land in your
wallet; watch first (the live call replay); the 4 steps to start; good to know; official channels; then each FAQ.
Each one: Zola walking (Tori voice), the precision lip sync and mouth patch, her voice plus the four effect sounds only,
moving graphics for every idea, the address said as "MTG-tribe dot com slash mint" with the pill lighting up, a cover,
a thumbnail (`tools/youtube-thumbnails/zola-*`) and a posting pack (`POSTING-PACK-<n>.txt`).

**Word timings (found on video 2):** HeyGen's speech timestamps ran up to 0.3 s early against its own audio from about
15 s on, so captions, graphics and sounds would land early (the lips follow the audio and were fine).
`v2-three-ways/fixwords.py` shifts every word by a rolling median of Whisper medium's offsets; then
`qa/mouthsheet.py` must show each word's yellow frame where its sound starts. Run it on every new voice before `gen_tl.py`.

**Telegram is a status (MTG, 4 Dec 2026):** one short line and one CTA link, never a long channel post.

**Video 3 notes:** its stage is built from parts (`stage/common.css` shared, `scenes.css`, `body.html`, `scenes.js`;
`stage/build_stage.py` joins them, `build.sh` runs it first). Gold words get a drop shadow, not a text-shadow: a text-shadow
paints over the clipped gradient and turns the gold muddy. At the call to action the caption before it ends as the pill
starts to fly up, and the next caption waits 0.35 s until the pill has passed the caption band.

## MTG as presenter (video 3 onward when he asks; MTG, 4 Dec 2026)
"Zola is just standing there ... replace Zola with MTG ... same environment, background and everything ... I must be walking
nice and slow as I explain." Why Zola looked static: her video 3 prompt had no camera-backward walk, and `reframe.py` locks the
face size and place, which cancels any approach. Now:
- **His look:** "MTG MoveMint Park Walk (blazer)", look `bd4d0f22f3b06f51ae7fd1e65f6460ad` in his avatar group: made with
  create_image (gpt-image-2.6) from a Zola frame of the same park (scene and framing), his "MTG Blazer Profile" look (face and
  outfit: navy blazer, white crew-neck t-shirt) and his park walk look (full-body identity); calm face, lips closed.
- **His voice:** MTG Master Voice V3 only, the same script, then Whisper word fix (`fixwords.py`) before `gen_tl.py`.
- **No motion reference for this look.** With `reference_look_id` (his digital twin "Motion Look") plus "less expressive" and a
  walking-and-hands-only prompt, the pizza take still grinned with teeth and raised eyebrows in about half the frames (MTG hates
  that). 5 s tests on the worst line ("Hold a little ... bigger slice"): Avatar 6 Pro, NO reference, `motion_expressiveness`
  "less", the body-only prompt below: calm, composed face, still walking with hands. Avatar 6 Turbo WITH the reference: still
  grinned. The lip sync pass keeps the take's expression (checked on Zola), so the take itself must be calm.
- **Prompt (body only, never face words):** "He walks slowly along the park path toward the camera the whole time, the camera
  moving backward in front of him at the same distance so the trees and the path move past behind him: two or three slow steps,
  a brief pause on a key point, then on again. Both hands move with the words he stresses, palms open or fingertips together,
  then relax at his sides."
- **Check before the lip sync credits:** `facegrid.py` style close-ups every 0.25 to 0.5 s labelled with the word spoken; any
  grin with teeth, raised eyebrows or a big smile on the last words fails the take.
- **Keep the walk visible:** frame with a slow virtual camera (zoom follows the face size over about 6 s, framing over 2.5 to
  3 s) instead of `reframe.py`'s face lock, so his steps, bob, sway and hands stay in the picture.

- **The voice drives the grins (found 4 Dec 2026).** The avatar's face follows the voice's energy: the default V3 reading gave
  big grins, `expressivenessBoost` 0.3 ("calm") fewer, 0 with `pitchVariance` 0.5 ("flat") the calmest face. The grins come back
  on the same happy lines in every take ("and cash", "get a little slice", "busy night", "quiet night", the last words), so a
  new take alone does not fix them.
- **Never re-cut the take (MTG, 4 Dec 2026: "the hands ... glitching ... not in sync with what I'm saying ... jumpy").** The
  first MTG version jumped to calm stretches of the take at 8 edits: at each one his hands moved 30 to 50 times their normal
  speed in one frame, the gestures came from other sentences, and a 5 % zoom punch made it worse. One continuous take only,
  and no zoom punch: the camera drifts 3 % over 1.2 s on scene changes (`gen_tl.py`, `scenes.js`).
- **What shipped (v2, 4 Dec 2026), one continuous take:**
  1. **Final voice:** the calm V3 reading (boost 0.3), lip synced on top. Nobody hears anything else.
  2. **Driver (drives the take only, never heard):** a flat V3 reading (boost 0, pitchVariance 0.5) of the same script with
     calm stand-in words on the lines that made him grin, one word for one ("slice" to "portion", "busy night" to "normal
     morning", "treats" to "assets", "cash" to "bonds", "clever" to "key"), word times by Whisper; `driver.py` re-times it
     phrase by phrase onto the calm reading; `deflate.py ... speech` then cuts its pitch movement to 35 %, lowers the
     formants 6 % (less "smiling" tone) and evens the loudness. A wordless hum driver fails on HeyGen ("generation failed").
  3. **Gentle hands prompt:** "He is calm and relaxed: his arms hang loosely and swing gently with his steps. Now and then, on
     a key word, one hand lifts slowly to waist height in a small open-palm gesture, then lowers smoothly back to his side.
     Every movement is slow and smooth." The older "one or both hands rise to chest height" gave a stiff both-hands snap.
  4. **Precision lip sync on HeyGen's own take link** (about 15 credits), `mouthpatch`, `reframe_walk.py` with no `CUTS`.
  5. **Check:** `qa/motion.py` (MediaPipe pose, every frame): no picture jumps, no wrist faster than 6x its median; face grids
     every 0.25 s; `qa/bilabial.py`; Whisper against the script; -14 LUFS.
- **The wallet is a crypto wallet, never 👛** (MTG: "I don't know why you're using the woman purses ... think of a crypto
  wallet"): `stage/wallet.svg` (coins, a circuit and a gold clasp) in the title, the caption (`em: 'wallet'`) and the holders.
  Swapped the same evening in videos 1 and 2 too (their stage, captions, video 1's cover and thumbnail): a stage rebuild only,
  no credits, the voice and the take unchanged.
- **Hands: do better next time (MTG, 4 Dec 2026, after v2: "Thank you, but let's do better work with those hands next
  time").** v2 is smooth but the gestures are still generic. For the next video with MTG:
  1. **Show MTG a hands test before the full take:** one 8 to 10 s line with a clear key word, rendered two ways (the gentle
     prompt, and arms swinging only with no gestures), side by side. The full take only after he picks.
  2. **A gesture must land on a stressed word.** Check it: the wrist speed peaks from `qa/motion.py` against Whisper's word times;
     a hand that lifts in a pause, mid-word or on a filler word fails, and so does a gesture that does not match the meaning
     (an open palm on "only you", a small count on "three ways").
  3. Fewer gestures beat many: if the test shows random lifts, ship arms swinging with his steps and let the graphics carry
     the emphasis.
- **The v2 fix (smooth, one take) cost 42 credits** (2358 to 2316): an 11 s test, the failed hum test (not charged), take 4 and
  its lip sync on HeyGen's own link. Total for video 3 with MTG: 324.
- **Credits for video 3 with MTG: 282** (2640 before, 2358 after): his look, short motion tests, one 40 s take with its lip sync
  (about 48 together), and **159 for the lip sync of the re-cut**. A precision lip sync on a HeyGen take (its own video link)
  cost about 15; the same 40.8 s lip sync on an uploaded video cost about ten times more: always lip sync HeyGen's own take link.
  Speech teeth on open words ("cash", "MTG") are normal talking, not a grin.

## Video 4, "What Actually Lands In Your Wallet?" (MTG, 5 and 6 Dec 2026)

- **Hands: MTG chose B, arms swinging with no gestures** ("B of course, A is weird"). The hands test (`MoveMint-4-Hands-Test-A-vs-B`,
  one 9 s line rendered with the gentle gesture prompt and with arms only) came first, as planned above. From now on, MTG walks with his
  arms swinging naturally and makes no gestures; the graphics carry the emphasis. The prompt: "He strolls slowly along the park path
  toward the camera the whole time, the camera moving backward in front of him at the same distance so the trees and the path move past
  behind him. He is calm and relaxed. His arms hang loosely at his sides and swing naturally with his steps the whole time. His hands
  stay low and make no gestures. Every movement is slow and smooth."
- **Story:** a delivery box that arrives every round (round 1 company shares, round 2 gold, silver, copper, round 3 digital dollars and
  US T-bills), one kind per round, straight into your wallet, nothing to claim; a tokenized stock follows the real price, not broker
  shares, yours to keep or sell; where the picture stops: you don't pick what comes, and how much depends on trading.
- **Kit:** `v4-wallet-box/` (same pipeline as video 3: driver, calm voice, take on HeyGen, precision lip sync on its own link,
  `mouthpatch.py`, `v3-pizza-shop/reframe_walk.py ... 230 670`). The stage is split into parts: edit `stage/_mid.js` (the pieces) and
  `stage/_r.js` (the motion), then `python3 stage/assemble.py` and `python3 stage/build_stage.py`. `build.sh` renders on port 8802.
- Cover and thumbnail: `tools/youtube-thumbnails/mtg-wallet-box/`. Posting pack: `POSTING-PACK-4.txt`.
