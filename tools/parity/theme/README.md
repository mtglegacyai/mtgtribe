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
