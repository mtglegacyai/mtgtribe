# Parity's new minimums: what changed, and the two videos still to rebuild (21 Dec 2026)

MTG, 21 Dec 2026, with Parity's notice "PARITY | MORE FLEXIBILITY." (its official Telegram channel, with a flyer): "I want Claude Code to
update my parity website, and all relevant videos accordingly and publish." In the same message: more room and a very thin line between the
top bar and the hero on small screens, and one column, top to bottom, on every device ("just like on the mobile phone").

Parity's two changes, both live:
- **Additional deposits: $250 minimum**, for existing funded members. The initial deposit stays **$1,000**.
- **Withdrawals: $20 minimum**, "across all withdrawal categories" (so commissions too).

## Done on the branch `claude/parity-new-minimums-one-column` (the website)

- `parity/_build/build.py`: `ADD_MIN`, `WD_MIN`; The Terms, Up Front (seven tiles, two with a New badge); step 3; three FAQ answers and one
  new question; the HowTo; the WebPage abstract; `MODIFIED` 2026-12-21. `llms.txt`.
- `parity/_build/parity.css`, `watch.py`, `sky.js`: one column on every screen (`--col:720px`), the hero sized by the height on wide screens,
  22px of room and a 1px gold to teal line under the top bar. The video dashboard and every video page are one column too.
- `.claude/CLAUDE.md`: the three new rules, in the Parity section.
- Checked in headless Chrome from the built pages at 320x568, 360x740, 375x667, 390x844, 412x915, 768x1024, 1024x768, 1280x600, 1366x657,
  1440x790, 1536x740, 1920x950 and 2560x1300: no sideways scrolling, the menu opens, every section stacks. Not checked: a real iPhone or
  Android phone, Safari, the video pop-up, the client copies' last step (the name measurement needs a browser the task's container lacks).

## Still to do: the two videos that cover these terms

Only two of the ten videos talk about adding funds or taking funds out. Neither says anything false today; they gain the new facts.
The kits' work folders (Leo's take, Papi's clips, MTG's takes, his masked deposit screens) are on R2 (`prenet-media/`) and in the Parity
session's workspace, so they are rebuilt there, not in the task that wrote this file.

### 1. Your First Week With Parity (Leo, `tools/parity-explainers/ep06/`): the three cuts (mtg, neutral, site)

`script.py`, one Leo request for the two sentences (no "Parity" in them, so no pronunciation tag), fitted into the take the way
`reparity.py` fits a retake, or a new take of paragraphs 3 and 10 if that is cleaner:

- Paragraph 3, after "...expected to rise to between five and ten thousand.", add:
  **"Already funded? You can add more, from two hundred and fifty dollars."**
  Picture (scene D, after the rise pill `d9`): a gold plus chip, **ADD MORE LATER: FROM $250**, with "For funded members" under it.
- Paragraph 10 becomes:
  **"Taking funds out? Withdrawals start from twenty dollars. They are processed in up to forty eight hours, with a one percent fee."**
  Picture (scene L): **$20 MINIMUM** lands first under TAKING FUNDS OUT, then the hourglass, UP TO 48 HOURS and the 1% pill as now.
  (Leo dropped "Taking funds out?" in the first take: `DROPHEAD` in gen_tl.py.)

Then: the page cut to `parity/media/how-to-start-parity-arbitrage-first-week-9x16{,-1080p}.mp4` (poster frame 0 is unchanged), the mtg and
neutral cuts to R2 as before, `python3 tools/media/r2media.py sync`. In `build.py` `VIDEOS['week']`: `d`, `iso`, `sec`, `desc`, `transcript`
and `moments` (the times after 0:50 move by a few seconds). In `watch.py`: `PAGES['week']`. The posting pack (`ep06/posting/`): the description
lines that list the terms, with the X lines; not for TikTok.

### 2. How To Deposit On Parity From Binance (MTG Master Voice V3, `tools/parity-deposit/`): his cut and the client cut

`script.py`, one V3 request for one new paragraph (key `more`, take `new`), after `cutoff` and before `recap`:

- **"Adding more later? Once you're funded, additional deposits start at [$250.|two hundred and fifty dollars.] The steps are exactly the same."**
  Picture: a note in the "What happens next" style: **Adding more later?**, a gold **From $250**, and "Same steps: your address, the same
  network, your proof of payment". The phone can hold the credited screen. Add it to the chapter list if it reads well ("Adding more later").

Then: `parity/media/how-to-deposit-on-parity-arbitrage-from-binance{,-1080p}.mp4` and the client cut
`parity-arbitrage-deposit-tutorial-client{,-1080p}.mp4` (`tools/parity-copies/client_cut.py`), R2 sync, `VIDEOS['deposit']` and
`COPY['deposit']` in build.py (`d`, `iso`, `sec`, `transcript`, `moments`), `PAGES['deposit']` in watch.py, the dashboard's minutes, the
"Watch My Real Deposit (4:01)" labels follow `d` by themselves. Speech to text on the final mix, every word, as always.

### The other eight videos: no change

- Parity Arbitrage Explained (Parity's own), What Is A Prediction Market?, Is Parity Crypto Trading?, Everybody Sees The Game: no deposit or
  withdrawal terms. The game video's "fund it with a minimum of $1,000" is the first deposit, which did not change.
- Why Now ("The minimum to start is one thousand dollars ... fund it with a minimum of one thousand dollars"): still right.
- The Compensation Plan ("fund your account with at least one thousand dollars"): still right; it never mentions a withdrawal minimum.
- Turn On 2FA, Submit Your Proof Of Payment: no amounts or minimums.

## Publishing

Merge the branch (the client copies rebuild from the page on every build), R2 sync after the videos, the IndexNow ping, then look at
mtgtribe.com/parity/, /parity/videos/ and one video page on a phone width and a desktop width. The friend's standalone copy
(mtglegacyai/parity-page) is a snapshot: it still says "no minimum on commission withdrawals" until it is rebuilt with `standalone.py`.

## Done (21 Dec 2026, in the Parity session)

- The website branch was merged (PR #329) after player-check on /parity/ and /parity/videos/ (2,544 checks, 0 failures).
- **Your First Week With Parity:** one Leo request (HeyGen library item 9bbe8c6a-d79a-41a1-858e-35d09f1920e9; Leo said "Taking funds out?" this time),
  `PARAS2` in `ep06/script.py`, the second take loaded in `gen_tl.py` and brought to the first take's level in `mix.py`; the gold ADD MORE LATER: FROM $250
  chip with "For funded members" (scene D), $20 MINIMUM under TAKING FUNDS OUT (scene L), $250 and $20 in the captions. Page cut 3:00 (`VIDEOS['week']`),
  his cut 3:00, neutral 2:59, all three privately on R2 (`prenet-media/parity-explainers/ep06/`, the same names, with `voice-take2.wav` and `voice-raw2.json`).
- **How To Deposit On Parity From Binance:** one V3 request (HeyGen library item 3fe6e99a-dc03-4e0d-b77a-f87ecc4c91f3), take `more` (`more.wav`,
  `more_voice.json` beside the new take; `timeline.py`, `place_voice.py`, `client_cut.py` read it); a card "Adding more later?" with "Additional deposits:
  from $250" and "Same steps", the Add funds button ringed, the step band "+ Adding More Later". His cut 4:10, the client cut 4:03.
- Speech to text on all five final soundtracks: every word present (numbers come back as digits; "Papi" as "puppy").
- No posting pack existed for either video, so none was changed.
