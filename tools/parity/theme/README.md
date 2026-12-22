# The background of the Parity pages (live since 22 Dec 2026)

MTG sent a recording of Parity's own sign-in screen: "use the exact same background ... the same colors, not everything else"; shown as a
preview, then: "Put this one live ... the others you created are boring and meaningless."

- **Where:** the main page, the video dashboard, every video page, the downloads page, and every client copy (hosted and standalone).
- **Files:** `parity/img/parity-background.mp4` (0.35 MB, a 12.76 s loop, no sound) and `.webp` (12 KB, the still that shows first). `bg.mp4` and
  `bg.webp` here are the same. The loop was lifted from his recording with `clean.py` (the sign-in words painted out); parity.club refuses automated
  visits, so the recording is the source (862x800). A clean file from Parity would be sharper: replace the two files under the same names, rebuild.
- **Code:** `SKY` and `NAVY` in `parity/_build/build.py`, `sky.js`, `.sky` in `parity.css`. The page's old slate-teal became the sign-in screen's
  navy everywhere in parity.css.
- **Manners:** the still first; the clip loads after the page has, never on 2G, 3G or Data Saver (where the browser says so) or with reduced
  motion; it rests while any other video on the page plays and while the tab is hidden. It never counts as a playing video for the bottom bar (parity.js).
- **Tried and dropped the same day:** "The Gap" (lines drawn in code) and "The Living Market" (a 3D scene): MTG found them "boring and meaningless".
  Do not bring them back.
