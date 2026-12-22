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
