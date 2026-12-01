# MTG's full MoveMint video, from Scott's 11-minute explainer (30 Nov 2026)

MTG sent a WhatsApp video (VID-20261130-WA0009.mp4, 360 x 640, 11:00): Scott, a MoveMint holder, explains the project to people a
friend shared it with. MTG: "put your good stuff in it ... not a short ... a full video ... include my website link mtgtribe.com/mint ...
once I'm happy with the version you create, we will also have a clean version ... without my personal branding". Not part of the website.

**MTG version (made 30 Nov 2026, approved and published by MTG: "Too nice, I love this one"):** `MoveMint-Explained-Full-Video-MTG.mp4`, 9:17, 1080 x 1920, -14 LUFS.
The raw video and the renders stay out of the repo (scratchpad `fv/`).

## What was done
- **Edit** (`edl.py`): 14 kept passages, pauses over 0.6 s cut to 0.28 s, 5% faster: 8:27 of Scott. Left out, with the reason in the
  file: price talk ("the timing is perfect", supply and demand, "the token's going to go up", "$300 goes to 320 ... 410"), his 10% bonus
  example (MTG's page: +20% with an invite), "send in $300" to a friend (MTG's guide: buy inside the app with an invite link), "within
  the hour", "less than savvy people", and "this is not MLM, not network marketing" twice (it reads as a dig at MTG's business). Kept:
  every honest line ("not financial advice", "no guarantees", "no promises of returns", "do what's comfortable for you", the
  guaranteed-return warning, "you control your wallet", "you can sell them").
- **Look**: Scott's 360p footage sharpened (hqdn3d, lanczos, unsharp; Real-ESRGAN was 10 s a frame, about 50 hours) and shown in a
  gold-rimmed card (832 x 1480 at 124,372) on MTG's dark mint set, a small subtle zoom change on every cut. The frame (`ov/frame.png`)
  is the set with a rounded hole, the rim, "MTG 👑 | YOUR DIGITAL ARCHITECT" at the top and "Original video: Scott, MoveMint community"
  under the card.
- **Hook** on frame 0 (HOW MOVEMINT / DROPS STOCKS / INTO YOUR WALLET 📈, EXPLAINED SIMPLY IN 9 MINUTES), then 27 chapter titles
  (`gen_tl.py` TT) and the link pill mtgtribe.com/mint with the bouncing 👉, always on screen.
- **14 graphics** (`cut/cut.html`, rendered by `rall.sh` / `rcut.js` at 832 x 1480, overlaid on the card): pump and dump, M-O-V-E-M-I-N-T,
  every trade pays a fee (buyer/seller, the grocery card, the developer keeps it), the fees go back to the community (a movement),
  tokenized stock cards (NVDA, COIN, META, MCD, GME, with "a tokenized stock follows the price of the real share"), what the fees buy
  (stocks, bonds, gold, silver, USDT, USDC, "1 is worth about $1"), dropped daily (5,000 vs 1,000 MINT, about 5 times more), how people
  got burned (send me $5,000, 1% a day, BURNED), your own wallet, price up or down, sell any time, on chain (blocks, the rewards bot with
  no numbers, blurred wallet names), how to get started, 10 tell 10.
- **Captions** (`make_ass.py`, libass): Montserrat Black (renamed MontBlack for libass), 1 to 3 words, each word pops in, the word being
  said in lime, key words gold; no captions under the spelled letters.
- **Sound** (`mix_full.py`): voice cleaned and levelled, a soft four-chord bed 16 dB under him that ducks while he talks, whoosh in and out
  of every graphic.
- **Ending**: MTG's own signature ending from MoveMint Part 2 (289.40 to 339.50 s of `movemint-part2-fixed.mp4`: "If this makes sense to
  you, don't just watch. Take your first step today ... It's all at MTG tribe dot com slash mint ... We learn best when we teach
  others ..."), with the theme song over the last 50 s, its PART 2 badge covered by `ov/badge.png` (MOVEMINT), joined with a 0.35 s fade.
  No new HeyGen credits.
- Thumbnail: `tools/youtube-thumbnails/movemint-explained/` (MTG's approved formula). Posting pack: `pack.py` (YouTube chapters from
  the real timeline; each chapter at least 10 s).

## The clean version (later, after MTG approves this one)
Same edit and graphics. Change: the frame without the MTG brand line (keep Scott's credit), the pill with a neutral line instead of
mtgtribe.com/mint (or the client's address), and the white-label MoveMint ending instead of MTG's (see `tools/movemint-neutral/`
WHITE-LABEL.md: the MoveMint logo, "Best Regards", soft music instead of the theme song).

## Version 2 (MTG, 30 Nov 2026: no white gap, everything inside the frame, a softer theme)

MTG: "there is that huge white gap above the person's head ... change the orientation ... pull the part that has my url down ... make
sure everything fits inside the phone frame ... no overlapping of anything, smooth transitions ... All without using my Heygen credits ...
Create a more softer, more clean, more smoother, more refreshing, more soothing, and more melodic theme sound." Same edit, words,
chapters and signature ending as version 1 (so the thumbnail, the posting pack and the YouTube chapters still fit). Kit: `v2/`
(run from the scratchpad `fv/` folder, which holds the raw video and the version 1 files; the paths in `build_v2.sh` point there).

- **Layout** (`v2/layout.json`, drawn by `v2/ov/assets.html` + `shots.js`): 1080 x 1920. Brand line at the top, the chapter title in its
  own band (y 62 to 294), Scott in a **4:5 card** (940 x 1175 at 70,300, gold rim), the captions in their own band under the card
  (centre y 1566), the link pill mtgtribe.com/mint with the bouncing hand lower down (y 1620 to 1792), Scott's credit at the bottom.
  Nothing overlaps anything else.
- **No white gap**: `v2/facescan.py` finds Scott's face every 0.5 s (YuNet); `v2/sr_job.py` crops each kept passage to 4:5 around his
  face (eyes at about a third of the height, a little head room, the empty wall cut away), alternating a 1.05 and 1.12 zoom on every
  cut, then upscales every frame 4x with Real-ESRGAN (general x4v3, 0.3 to 0.9 s a frame on the CPU) and grades it gently. Frames
  that a graphic fully covers are not upscaled (`card_covered.json`).
- **Graphics**: all 14 redrawn for the 4:5 card (`v2/g/scenes/*.js`, one file each, Playwright at 940 x 1175, every move on Scott's
  words; `v2/g/brief/` has the cues). `node v2/g/r.js <id> check` tests every 0.1 s for overlaps, the 44 px safe margin and small
  text; all 14 pass. They dissolve in and out of Scott with a soft zoom (0.48 s in, 0.42 s out).
- **Titles**: the old title lifts away before the new one rises in (never two at once). **Captions** (`v2/make_ass_v2.py`): Montserrat
  Black 74 px in their band, long lines split, never squeezed.
- **Music** (`v2/music/music.py`, synthesised here, no samples, no credits): a new soft melodic bed, D major at a calm tempo: warm
  electric piano chords, a gentle music-box melody, airy pads, a soft glass shimmer and a round bass, in sections that change every
  half minute. `v2/mix_v2.py`: voice -16 LUFS, the bed about 16 dB under him with a smooth duck while he talks, the signature whoosh,
  tick and pop, then -14 LUFS (true peak -1.5).
- **Build**: `v2/build_v2.sh card` (upscaled frames to the card video), `gfx` (the graphics), `comp` (`v2/comp.py` composes every
  frame and burns the captions), `join` (the signature ending, a 0.35 s fade): `v2/MoveMint-Explained-Full-Video-MTG-v2.mp4`.

## Version 2, the QA rounds (30 Nov to 1 Dec 2026)

MTG: "Blow me away right now, take your time, no rush, perfection matters way more than speed on this one." So v2 went through
independent review panels (each a set of reviewers with one lens each, then a skeptic who tries to refute every serious finding) and
was rebuilt after each one. The current kit is `v3/` (run from the scratchpad `fv/` folder): `edl3.py` (the edit), `voice.py` (the
voice on the edit), `onset.py` + `gen_tl3.py` (timeline, caption word onsets, graphic cues), `make_ass3.py` (captions), `card3.py`
(Scott's card), `comp3.py` (compositor), `music/music3.py` + `mix3.py` (sound), `build3.sh card | gfx | comp | join | wa`, and
`pack_v2.py` (posting pack). Each script opens with a comment explaining its choices.

- **Round 1** (65 findings) and **round 2** (43): the edit's joins moved into silence, zero-length words restored, the compositor
  frame-exact, the voice filter's delay taken out, smoothstep dissolves, a neutral grade, the music softer with a held duck, the end
  handed to the signature ending over a bare background, AAC without TNS (no codec clicks), BT.709 throughout.
- **Round 3** (1 Dec 2026), fixed:
  - **Lip sync**: Scott's WhatsApp file has its sound about 90 ms behind his lips, so his picture now runs 3 frames later (`K0 = 4`).
  - **Smooth motion**: the 5% speed-up no longer drops a whole frame every 20 frames; the two frames around each drop are optical-flow
    in-betweens, checked both ways (the nearer real frame is used where the flow disagrees, so nothing tears). Doubled source frames
    found relative to the motion around them (`v3/dups.json`). Same-pose cuts get a 12% zoom step. The goodbye eases to a looser framing.
  - **No icon on Scott's face**: a graphic fades in in two stages, Scott into the graphic's empty background, then the graphic.
  - **Edit**: the stumbles "There's a, there's a" and "I got my, I got my" cut; "It's not financial advice" starts on its vowel; a
    murmur and a long pause cut.
  - **Captions**: onsets from a speech detector that ignores breaths and clicks (`v3/onset.py`); missing words added; lines chosen by
    an optimal line breaker (each at least 0.3 s, breaks at sentence ends and commas); no last word shown for only 1 or 2 frames.
  - **Graphics cues** on the voice (pump, McDonald's, Send Me $5,000, 1% A Day, YOU CONTROL IT, the drop, the stocks row, 10 People);
    tick slots brighter, the tell counter centred, assets and wallet without a dead beat.
  - **Sound**: the bed re-rendered to the new length (it ran out early), 3 dB softer in the phone band, the loud opening ridden down.
  - **Layout**: the brand line larger. **Encode**: the join on the frame grid, calmer keyframes.
