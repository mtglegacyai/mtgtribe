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
