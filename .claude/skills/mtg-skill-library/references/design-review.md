# Design review: premium, never the "AI template" look

Use on every page, section, dashboard, calculator, flyer, cover, thumbnail and social preview, before the private
preview link goes to MTG. Run it beside the QA scripts we already have (`tools/qa/hscroll.js`,
`tools/qa/player-check.js`, `tools/og/check_og.py`). Design reference: musathegiant.com/cards/bellvercards.

Source: Impeccable by Paul Bakaus (Apache 2.0, `pbakaus/impeccable` at b49177d32788, impeccable.style), built on
Anthropic's frontend-design skill. Its craft floor, slop list, modes and command vocabulary, adapted for MTG.

Impeccable's own first rule, taken whole: **the brief wins.** MTG's standing rules (phone and laptop frames, the play
button in the middle, covers, gold-titanium style, Bellver cards look) always beat any taste below.

## First, name the page's mode

The mode says what success looks like for the visitor, so it decides how bold the design should be.

| Mode | MTG pages | What matters |
|---|---|---|
| **Persuade** | Landing pages, sales letters, order forms, promo pages, the main page of each guide | The first screen makes the offer clear and wanted, shows one obvious action, and proves something only this offer can prove (MTG's own BellverCards story, a check on chain, a real redacted screen). Bold, committed, distinctive. |
| **Operate** | Dashboards, calculators, back-office tours, order steps | Clarity, consistency and what the visitor already knows beat expression. The brand lives in precise details. |
| **Read** | Guides, FAQs, glossaries, step-by-step pages, watch pages | Structure for understanding: short answers first, scannable steps, comfortable reading. |

## The "AI template" tells to refuse

An agent left to itself reaches for these again and again. Any one of them makes a page look assembled, not designed.

- The whole page built from same-size cards (icon, heading, text). Cards inside cards: always wrong.
- Gradient text, purple-to-blue gradients, glass and blur used as decoration.
- Grey text on a coloured background. Tint the secondary text from the background's own colour.
- A coloured bar down one side of a rounded box. Use a full border, a tint or a leading icon.
- Hard block shadows (`4px 4px 0`) or zero-offset glow halos. Real shadows have an offset and a soft blur.
- A big-number hero (huge stat, small label, three supporting stats) as the default opening.
- One identical fade-in on every section. Motion should be one considered moment, smooth, and respect reduced motion.
  The page's motion budget, easing, speeds and phone fixes: `motion-feel.md`.
- Section numbers (01, 02, 03) that carry no meaning. Real step numbers in a tutorial carry meaning and stay.
- Monospace text as a "techy" costume. Keep it for code, addresses and data.
- Browser defaults nobody styled: text selection colour, focus rings, scrollbars, link underline offset. Theming
  them from the palette is the cheapest sign that a page was built with care.
- A small label above every heading (an "eyebrow"). Keep one only when it tells the visitor something they need.
- A default system font as the headline voice. Our display font is chosen and loaded on purpose.

## Show the real thing (from Taste Skill)

Source: Taste Skill by Leon (MIT, `Leonxlnx/taste-skill` at 952435f, 27 Nov 2026, tasteskill 2.5.1), its house rules,
copy, layout, photos and icons references. Its root idea, in our words: a page looks AI-made when nothing on it could
only belong to this one offer. Fix the cause, not the styling.

- **Real material on every screen.** MTG's own redacted back-office screens, his real dashboards, real coin logos and
  exchange icons (the brand's own icon, never a drawn stand-in), real photographs. A generic dashboard mock, stock
  "crypto" art (glowing coins, blue circuit boards) and drawn brand icons read as template. When a real screen exists,
  show it at a size people can read, in the phone or laptop frame MTG already uses.
- **Photographs, licensed and credited.** When MTG has none, use licensed photographs (Wikimedia Commons, Unsplash) of
  the real thing (a Durban street, a phone with a wallet app open, people at a meetup), credited in one footer line, never
  a caption under each picture. Never a photo of a person presented as a member or a customer: that would be a fake
  testimonial.
- **The first screen says what it is and for whom.** The main heading names the thing and the person it is for ("Bitcoin
  Wealth explained for beginners", not "Your journey starts here"), with one hard fact on that screen (a number, a date,
  a real requirement) and one main button.
- **Every heading carries a noun**, so it means something on its own; every button is a verb and its object ("Open the
  calculator", "Watch the 2-minute tour").
- **Equal left and right edges.** Every section lines up on the same left and right content edges at every width.
  Uneven edges are the quickest way a page looks assembled.
- **One main action a screen**, and on a phone a slim bottom action bar is fine; no newsletter pop-ups, chat bubbles,
  badge strips or back-to-top squares fighting it.
- **Each section has one idea and its own picture.** Two sections in a row never share a picture or a layout, and no
  fact is said twice on one page.
- **Heroes carry the real subject** (the product's screen, MTG on camera, the actual card), not an abstract background
  with text on it.

## Checks on the built page (look at it at 360 px and at desktop width)

- **Contrast:** body text at least 4.5:1, large text at least 3:1, including text on photos and covers.
- **Spacing:** tight inside a group, generous between groups, more space above a heading than below it.
- **Type:** comfortable line length on desktop (about 65 to 75 characters), clear steps in size and weight, nothing
  overflowing at any width (MTG's no-sideways-scroll rule, at normal and larger Android text size).
- **States:** hover, keyboard focus, loading, error and empty states all designed, not left to the browser.
- **Copy:** buttons name their action and its value ("Watch the 2-minute video", not "Learn more"). Errors say what went
  wrong and how to fix it.
- **Coverage:** everything the brief asked for is on the page and findable within seconds.

## Words MTG can use to steer (Impeccable's vocabulary)

He can say any of these about a page or one part of it, and we act on that part only (narrow targets give better results).

| Say | It means |
|---|---|
| **critique** | A scored review: Nielsen's 10 usability heuristics (0 to 4 each), how much the visitor has to think, and walk-throughs as real visitors (a first-time crypto beginner on a 360 px Android phone, a prospect arriving from WhatsApp, a returning member). Fixes ranked. |
| **audit** | A technical check: accessibility, speed, responsiveness, findings ranked P0 (blocking) to P3 (polish). |
| **polish** | The final pass before a preview. |
| **bolder** / **quieter** | Turn up a safe, bland design, or calm a loud one. |
| **distill** | Remove what the page does not need. |
| **clarify** | Rewrite unclear labels, buttons and messages (with `voice-pass.md`). |
| **adapt** | Make it work at every screen size. |
| **harden** | Edge cases: long names, empty states, errors, slow connections. |

## Running the checker (MTG approved it on 26 Nov 2026)

Impeccable's checker has 62 rules and runs with no AI and no API key. Nothing is installed into the sites: run it from
the scratchpad with npx, against the built pages served locally, **rendered in a real browser** (a file scan gave false
alarms: text "on" the phone frame's rim, "flat" headings, "cramped" padding, all gone once rendered).

```bash
cd <scratchpad>/imp
printf '#!/bin/sh\nexec /opt/pw-browsers/chromium --no-sandbox "$@"\n' > chrome-nosandbox.sh && chmod +x chrome-nosandbox.sh
(cd /home/user/mtgtribe && python3 -m http.server 8765 >/dev/null 2>&1 &)
IMPECCABLE_BROWSER=$PWD/chrome-nosandbox.sh npx -y impeccable@4.10.0 detect --json --viewport 360x780 http://localhost:8765/cbp/ > phone.json
IMPECCABLE_BROWSER=$PWD/chrome-nosandbox.sh npx -y impeccable@4.10.0 detect --json --viewport 1280x800 http://localhost:8765/cbp/ > desk.json
```

Then **look at every flagged element before acting**: each finding names a `selector`; screenshot it with Playwright
after animations settle (a reveal caught mid-fade looks like low contrast). Sort the findings:

- **category "quality"** (contrast, text under 11 px, tight line height, long lines, text overflow): real readability
  problems. Fix them.
- **category "slop"** (glows, gradient text, eyebrow labels, marquees, palettes): the checker's taste. Judge each one
  against MTG's brand. Approved by MTG, keep: the play button's pulse and rings, the gold glow and silver and gold
  headings, the ClickBaitPays neon palette, the "Independent guide by MTG 👑" chip (it carries trust information).
  Worth proposing: glow on every element (keep it for the one focal point), same-size icon cards (show the flow instead).

Keep its "live" mode off (`IMPECCABLE_LIVE_COPY_AGENT=off`): when no chat is connected it can start an agent with
permission checks turned off. Never inject it into a live site. The design hook (`npx impeccable install`) is not set
up; ask MTG before adding it to the repo.

**First scan, 26 Nov 2026** (mtgtribe.com, /cbp, /bw, /jetup, at 360 px and 1280 px; nothing changed yet):

- /jetup: the main buttons ("WATCH THE 5 CHECKS FIRST", "JOIN JETUP") put white text on a purple to pink gradient,
  2.7 to 2.8:1 at the pink end (4.5:1 needed). Readable, but weakest where it matters most. Darken the gradient a touch.
- /jetup footer disclaimer: grey #6e678a on near-black, 3.6:1. The risk line must be easy to read.
- mtgtribe.com: the ticker's second line (rand price and CoinGecko time) and the engine's "01 to 05" labels: 10 px grey,
  3.3 to 3.5:1.
- /bw: the bottom menu labels (Home, Dashboard, Start, Sign Up) at 10.9 px; aim for 12 px. One long line (about 177
  characters) on desktop; /jetup has three (92 to 146).
- False alarms after a look: "WE" on mtgtribe.com (caught mid-animation) and the faint step numbers on /cbp's cards
  (deliberate background numerals).

**Fixed and approved by MTG on 26 Nov 2026 (private preview first, then live on mtgtribe.com and bitcoinwealthpays.com):** JetUP's white-text
surfaces use a new `--grad-btn` (each stop darkened just enough for 4.5:1), JetUP's `--faint` lifted to #8b85a1, the
home ticker line and engine labels at 11 px in `--muted`, the /bw bottom menu at .75rem and the current side menu line
in `--muted`. Lessons for the next fix:

- **Before changing a shared colour, find every place it is used.** JetUP's `--grad` also colours gradient headings on
  the dark ground, where darker colours would hurt; a separate token for the surfaces that carry white text fixed the
  buttons without touching the headings.
- **Bigger text can wrap.** Measure the line against the live site at 320, 360, 384 and 412 px; tighten letter spacing
  before accepting a new line break (the ticker kept today's behaviour at 11 px with .02em).
- **Rescan pages you have not scanned yet** after a fix: the same issue often sits next door (the side-menu Join button,
  the /bw current menu item).
- **A stylesheet-only change on /bw** does not need the full builder (which needs mtg-studio's masters): the builder
  copies `bw/_build/src/assets/bw.css` to `/bw/assets/bw.css` and stamps every page with its md5 (first 8 characters).
  Do exactly that, check every page carries the new stamp, and do the same on bitcoinwealthpays.com at go-live.
- **Preview for pages outside /bw:** `tools/qa/preview_bundle.py` (see `tools/qa/README.md`).

## Not taken, and why

- Its ban on emoji: MTG's brand emoji stay (👑 💪 👉 in his signature, captions and descriptions). For interface icons
  in menus and feature lists, drawn SVG icons in one consistent style still look more premium than emoji.
- Its "kicker above a heading is always banned": softened to "only when it carries information", so existing pages
  are judged case by case, not rebuilt.
- Taste Skill's "one section per screen" (every section exactly one or two screen heights, fixed by CSS): built for
  company sites at 1440 px; it would break MTG's long step-by-step guides and FAQs on a phone. Taken only as "one idea a
  section".
- Taste Skill's scripts, dealers and finish gate (Node 22, Chrome, about 1,600 files, and a hook that runs its checker
  after every reply): too heavy for our static sites, and its choices by dice clash with MTG's set style. Not installed.
- Taste Skill's ban on emoji bullets and its "no caption under any image": MTG's brand emoji stay, and his tutorial
  screenshots keep their step labels, because they teach.
