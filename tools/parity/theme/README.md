# The sign-in background for the Parity page (preview, 22 Dec 2026, waiting for MTG's yes or no)

MTG sent a recording of Parity's own sign-in screen: "use the exact same background ... the same colors, not everything else ...
show me the preview if it looks better than the current one ... if not then we'll drop it."

- Code: `parity/_build/theme.py`, `theme.css`, `theme.js`. Off unless `PARITY_THEME` is set, so the live page is unchanged.
- `bg.mp4` / `bg.webp`: one 12.76s loop lifted from his recording with `clean.py` (the sign-in words painted out). parity.club refuses
  automated visits, so the recording is the source (862x800). Original files from Parity would be sharper.
- Preview: `PARITY_THEME=1 PARITY_COPIES=0 PARITY_THEME_BASE=/parity-theme/ python3 parity/_build/build.py`, copy parity/index.html
  (set robots to noindex) and the two files into a folder `parity-theme/`, upload with `tools/cf-site/r2patch.py` to bucket
  `mtgtribe-site`, then `git checkout` the built files. Link: https://preview.mtgtribe.com/parity-theme/ (the next standby sync removes it).
- **Yes:** copy the two files to `parity/img/theme/`, make the theme the default in theme.py, carry the colours to the video pages,
  downloads page and client copies, run the checks, publish. **No:** delete this folder and the three theme files.

## The third look, "The Gap" (22 Dec 2026)

MTG: "I am undecided between these two themes ... do you think that you can do 10 times better than both themes?" `PARITY_THEME=gap`
(`theme-gap.js`, `theme-gap.css`): the sign-in screen's navy with a background that acts out the headline, drawn in code. Platform A and
Platform B, two price streams between them, a scanning light, the gap locks in gold (YES 41c, NO 55c, THE GAP 4c), then it closes; it
alternates sides every 7 seconds. On a phone it runs level under the top bar. Same manners as sky.js (still for reduced motion and Data
Saver, rests while scrolling); measured on a phone screen it costs about the same as the live page's sky. No artwork of Parity's in it.
Preview: https://preview.mtgtribe.com/parity-gap/ (build with `PARITY_THEME=gap PARITY_COPIES=0`, then as above).

## The fourth look, "The Living Market" (22 Dec 2026)

MTG on The Gap: "not amazing at all ... give it another best shot"; on this one: "What is the idea or the meaning behind it?" (his headline as a
place: two markets, one higher than the other, gold light in the gap), then "Finish moving version". A real 3D scene, made from scratch with
Blender (`pip install bpy`), no HeyGen credits, nothing of Parity's website in it. `PARITY_THEME=market` (`theme-market.css`, `theme-market.js`).
- `market.py wide|tall OUT 0 239 3 10 .8` renders 80 frames each (about 20 to 25 s a frame on 2 threads); `loop.sh OUT NAME 33` makes the pictures in between
  (`smooth.py`), the glow (`bloom.py`) and a 10 second loop that closes. Laptop: the river crosses behind the video. Phone: it runs along the
  right edge, clear of the words.
- The first frame shows at once; the clip loads after the page, never on 2G, 3G, Data Saver or reduced motion, and rests while a video plays, when
  the tab is hidden and, on phones, below the top of the page. The browser does about a third less work than with the live page's drawn sky.
- Preview: https://preview.mtgtribe.com/parity-market/ (the next standby sync removes it). Checked in Chrome only.
