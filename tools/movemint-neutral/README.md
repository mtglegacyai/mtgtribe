# Neutral MoveMint tutorials for client copies (MTG, 29 Nov 2026)

Client copies of the MoveMint guide (order form mtgtribe.com/mintcopy, each copy at mtgtribe.com/mint/theirname) play
**neutral versions** of MTG's tutorials, so the videos never need editing per client. Not part of the website (`tools/` is excluded).

## What changes from MTG's own version

- **MTG stays the presenter** (his greeting, his V3 voice, his badge and his Crypto-Regards signature), but nothing points to him:
  no `app.movemint.vip/buy/mtg`, no mtgtribe.com, no username `movewithmtg`, no name MusaTheGiant, no MTG socials on the end card.
- **Voice:** every line that named MTG's link is replaced with a line in MTG Master Voice V3 that points to "the person who shared this
  video". Part 1 (one HeyGen request, 18.9 s, `part1/new-lines-words.json`):
  1. "Open the invite link from the person who shared this video with you, so you join with them." (was "If I invited you, open my invite link ...")
  2. "Step one. Open the invite link in your phone's browser. The page shows who invited you." (was "... Buy mint with MTG tribe dot com.")
  3. "Want to learn more, or watch every step by step video? It's all on the website of the person who shared this video with you.
     Reach out to them, and plan your next steps together." (was "It's all at MTG tribe dot com slash mint.")
  4. "I picked move with MTG." is cut (no credits).
  New lines are level-matched to their neighbours (`gain_db` in the paragraph list).
- **On screen:** "Open their invite link", "The invite link you were given", "Their name shows here", "On their website",
  "Reach out to them", "Plan your next steps together"; the end card shows "Open their invite link" and "Learn more on the website of
  the person who shared this video" instead of mtgtribe.com/mint and the five social badges (`MTG_NEUTRAL=1` in `mtg_ending.py`).
- **Recording:** every frame the edit shows is blurred where MTG's strings appear (his link, mtgtribe.com, @mtg, his usernames, his
  name, the "Join mt..." tab title, cut-off headings). Words like "BUY MINT WITH [blur]" stay readable.
- **Music:** MTG's theme song "They Call Me MTG" is replaced by soft, gentle music composed in `compose_soft.py` (51.36 s, F major pad,
  music-box arpeggio, ends on F major and fades on the last frame), 2 dB lower than the theme song (`MTG_TRACK_LUFS=-19`).

## Steps (Part 1 as the example)

1. Copy the tutorial's build folder to a new folder (never change MTG's own build). Apply the changes in `part1/neutral-changes.diff`.
2. One V3 request for the replacement lines (ask MTG first: credits), word timestamps on; cut at the real pauses; add them to the
   paragraph list with their file and `gain_db`.
3. `python3 make_tl.py` with `MTG_NEUTRAL=1`.
4. `OMP_THREAD_LIMIT=1 python3 ocr_find.py 1` (OCR of the exact frames the stage draws, `used_frames.py` uses the same formula as
   `engine.js`; one thread per tesseract or it crawls), then `python3 blur_mtg.py` (keeps the originals in `clips/R_orig`, blurs
   OCR boxes, carries each box to nearby frames by template matching, plus the anchored boxes in `blur_extra.json` for fields
   while they are being typed and the tab title).
5. `python3 compose_soft.py soft_track.wav`, then `build.sh` (render, signature ending, mix with the soft track, encode).
6. `OMP_THREAD_LIMIT=1 python3 qa_neutral.py` must flag nothing but "my tribe" in the Why scene; speech to text must not contain
   "mtg tribe", "move with", or "my invite link". Look at a contact sheet of every changed moment before MTG sees it.
