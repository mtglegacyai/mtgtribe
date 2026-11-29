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

## Part 2 (done 29 Nov 2026)

No new voice credits: the only line naming MTG's site ("It's all at MTG tribe dot com slash mint") is replaced by Part 1's new
ending line, word for word. Blurred: the invite banner (@mtg, mtgtribe.com), MTG's Me page (MTGTRIBE.COM, @mtg, his join link
app.movemint.vip/join/mtg) and the Share my card screen, where the square card's QR code (it opens his link) is found with OpenCV's
QR detector and covered, and his small profile photo on the card and on the style thumbnails is covered too (`part2/blur_extra.json`).
MTG's own Part 2 still shows that photo for about 2.5 s (4:26 to 4:29): offered to MTG as a fix, not changed without his OK.
How It Works and the trailer are MoveMint's own videos and stay as they are.

## On the client pages

`mint/_build/clone.py` uses `movemint-part1-neutral.mp4` and `movemint-part2-neutral.mp4` (mint/media, 720p, CRF 27) with the neutral
covers and posters (`-n-` in mint/img, made by `tools/mint-covers/make_client.py covers` and the tall poster templates).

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

## Partial re-renders (lesson, 29 Nov 2026)

When only some frames change (a new blur, a fix on a few frames), re-render just the output frames that show them, then re-encode from
`frames_c` and `mix.wav`. Read the list of ranges with `while read a b || [ -n "$a" ]`: a plain `while read` drops a last line without a
newline, and that once left 15 unblurred frames in a video. After any change to the timeline (a new greeting, a shorter line), the exact
frames the stage draws change too: run `ocr_find.py` and `blur_mtg.py` again for the new timeline before rendering, then the full QA.
