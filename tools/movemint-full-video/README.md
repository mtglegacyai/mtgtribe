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
