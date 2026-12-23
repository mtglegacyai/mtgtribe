# The backgrounds of the Parity pages

**Live today: the globe with its orbits, in slate-teal and gold** (MTG, 23 Dec 2026, with a screenshot of it: "Restore this background"). It is drawn in
code: `parity/_build/sky.js` and `.sky` in parity.css. Nothing in this folder is used by the website; it keeps the two others.

## The sign-in screen (live on 22 Dec 2026 only)

To bring it back: `git apply tools/parity/theme/signin/switch.patch`, move `signin/parity-background.{mp4,webp}` to `parity/img/`, run build.py.
The notes below describe it as it was live.

MTG sent a recording of Parity's own sign-in screen: "use the exact same background ... the same colors, not everything else"; shown as a
preview, then: "Put this one live ... the others you created are boring and meaningless."

- **Where:** the main page, the video dashboard, every video page, the downloads page, and every client copy (hosted and standalone).
- **Files:** `parity/img/parity-background.mp4` (0.35 MB, a 12.76 s loop, no sound) and `.webp` (12 KB, the still that shows first).
  The loop was lifted from his recording with `clean.py` (the sign-in words painted out); parity.club refuses automated
  visits, so the recording is the source (862x800). A clean file from Parity would be sharper: replace the two files under the same names, rebuild.
- **Code:** `SKY` and `NAVY` in `parity/_build/build.py`, `sky.js`, `.sky` in `parity.css`. The page's old slate-teal became the sign-in screen's
  navy everywhere in parity.css.
- **Manners:** the still first; the clip loads after the page has, never on 2G, 3G or Data Saver (where the browser says so) or with reduced
  motion; it rests while any other video on the page plays and while the tab is hidden. It never counts as a playing video for the bottom bar (parity.js).
- **Tried and dropped the same day:** "The Gap" (lines drawn in code) and "The Living Market" (a 3D scene): MTG found them "boring and meaningless".
  Do not bring them back.

## The crowd (MTG, 22 Dec 2026): passed on for now, never live

**MTG's verdict, the same day: "it looks great on mobile phones, but not so great on bigger screens, so I'll pass on it for now, until you design something
truly breathtaking for me."** The phone version is the part he liked: start from it. Do not show him the two tall
side pictures on a wide screen again: a big screen needs a scene made wide from the start.
Everything is kept here in `crowd/`, off the website; `git apply crowd/switch.patch` (made on top of the sign-in screen: apply that patch first) brings the preview switch back (then crowd.css and crowd.js go to
`parity/_build/`, the six crowd-* files to `parity/img/`).

MTG: "the celebratory, exciting, emotional, shocking" moments of the game video as "a silent background video that will be playing over and over ... look its best
on all the screen sizes, operating systems, and browsers ... if I like it, I will tell you to put it live. If not, we'll just continue with the current one".

- **What it shows:** Papi and the fans hold their breath, the ball drops in, everybody erupts. A tall screen has one picture (11 s loop). From 1000 px wide
  (and wider than tall) each side of the column has its own (12.5 s, in step): Papi on the left, the ball and then his friend on the right, so the vertical
  footage is never stretched, on any width.
- **Files:** `crowd/crowd-{phone,left,right}.mp4` (1.2, 2.1, 1.9 MB) and `.webp` stills. Made by `crowd/loops.py SHOTS OUT` (SHOTS: a, b, c, f.mp4, the clean
  shots, R2 `prenet-media/parity-game/`) then `crowd/web.sh OUT parity/img`. The camera flashes are taken out and fast moves use real frames only.
- **Code:** `crowd/crowd.css`, `crowd/crowd.js`; `CROWD` in build.py. Off unless `PARITY_SKY=crowd`: the live page is byte for byte the same without it.
- **Manners:** as the current one (still first, never on 2G, 3G, Data Saver or reduced motion, rests while a video plays or the tab is hidden).
- **Measured:** the words keep at least 4.5 to 1 against the brightest moment of the loop (6.0 on a phone's hero, 13 on a laptop); page work equal to the current one.
- **Preview:** https://preview.mtgtribe.com/parity-crowd/ (main page only; the next standby sync removes it).
