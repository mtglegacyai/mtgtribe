# Checks for the Parity pages (from the 21 Dec 2026 audit)

Serve the repository (`npx http-server . -p 8765 -c-1 -s`), build with the demo copy when the copies are in question
(`PARITY_COPY_DEMO=1 python3 parity/_build/build.py`, then take `parity/thandi` away again before committing), and run from this folder.
Each prints one line per screen size and ends with exit code 1 when something is wrong. `BASE=https://mtgtribe.com` runs them on the live site,
`PAGE=/parity/<slug>/` or `PAGES=...` on other pages.

| Check | What it proves |
|---|---|
| `node buttons-fit.js` | every gold Join button on the page has the same width and height at 14 widths (320 to 1440), words on one line with room to spare |
| `node buttons-larger-text.js` | with a phone's larger text (every font 1.3 times bigger, `SC=1.3`) no word of a button is cut: the long one takes a second line |
| `node faq.js` | Quick Answers: one answer open at a time, the tapped question keeps its place (0.5px), tap again closes it, the keyboard works |
| `node smoke.js` | no script errors, no failed requests, no sideways scroll, Up and Down clear of the hero, the search data last in the page |
| `node updown.js` | at every scroll stop of every page: a visible Up or Down button never lies on a gold Join button, and they still show elsewhere |
| `node slow-connection.js` | the squeezed player styles mean what the written ones do; a 3G or Save-Data visitor gets the light cut (480p), a fast one the usual file |
| `node app.js` | the app (/parity/app/): every screen at 11 sizes, the tabs and Back, the five ticks, The Gap, the search, the player, installing, offline, without scripts |
| `node app-same.js` | the website's sections look the same inside the app (a style name used twice cannot spoil one unseen) |
| `python3 seo.py /home/user/mtgtribe` | title tags (60), descriptions (160), one h1, canonical, previews, alt texts, structured data, sitemap, for all twelve pages |

Then the site's own: `tools/qa/player-check.js` (PAGES with a leading slash, BASE without a trailing one), `tools/qa/hscroll.js` (BASE with a
trailing slash) and `python3 tools/og/check_og.py`. No em or en dashes.
