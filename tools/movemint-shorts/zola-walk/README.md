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
42.6 s, made 4 Dec 2026, waits for MTG's OK); what can land in your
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
