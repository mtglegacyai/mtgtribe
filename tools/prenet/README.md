# PRENET capture page (mtgtribe.com/prenet, MTG, 2 Dec 2026)

MTG: "The purpose of this page is to capture their name, email address, and cell number ... People don't have time to read all
of this, especially when they're watching ClickBaitPays ads. They want to click and move ... I want the ... form ... to not
appear until they click a CTA button. So when they click the CTA button, only then a small form appears." It is advertised on
ClickBaitPays. (His first draft, a long guide page with sections and FAQs, was "too busy": do not grow it back.)

## What the page does

1. ONE clean screen in PRENET's colours: the PRENET logo and "Invited By MTG", a small "Pre-Launch · Free Registration" tag,
   the headline "Get Your Free Place Before PRENET Launches.", one line ("100,000+ already registered. Watch the 93-second
   teaser, then claim yours."), PRENET's 1:33 teaser in the laptop player, one big gold "Claim My Free Place" button, and a
   small "Watch The Full Intro (2:54)" link that plays PRENET's intro in the pop-up laptop. One quiet footer line.
2. The form is NOT on the page. The button opens a small card: first name, email, WhatsApp number (a country picker that
   guesses the country from the time zone, then the language, then South Africa). One line under the button gives the
   consent (POPIA: MTG may contact them about PRENET by email and WhatsApp, unsubscribe any time). X, Escape, a tap outside
   and the phone's Back button close it. mtgtribe.com/prenet#claim opens the card at once (for ads and posts).
3. On submit: five answers go to MTG's Google Form (the WhatsApp number arrives as `ZA +27 821234567`: the country letters first, so
   Google Sheets keeps it as text; a number starting with + became a formula there, tested 2 Dec 2026), the card says "You're In, Name!", counts down 3 seconds and opens
   https://prenet.world/ref/mtg (REF), so the visitor registers with MTG as sponsor. "Wait, Stay On This Page" stops the
   countdown. A returning visitor's button reads "Continue To PRENET Registration" and the card welcomes them back
   (`?new` shows the form again).
4. A hidden honeypot box stops simple robots. If Google cannot be reached it tries a beacon; if the phone is offline it says
   so and keeps the details in the form.

## Files

- `prenet/_build/build.py` (words, videos, structured data, sitemap entry), `prenet.css`, `prenet.js`.
- `python3 prenet/_build/build.py` writes `prenet/index.html` and its `sitemap-home.xml` entry. It **stops until the Google
  Form is connected** (FORM), so no lead can be lost on the live site.
- `PN_PREVIEW=1 python3 prenet/_build/build.py <dir>` writes the private preview copy (relative links, no outer document);
  copy the light videos into `<dir>/media/` (made with ffmpeg: teaser 960 px CRF 29, intro 854 px CRF 30, both under 10 MB).
- `tools/prenet/covers.py` draws the two clean 16:9 covers (the stills from `src/`, no words) and the social preview.
- Videos: Cloudflare R2 bucket `bitcoinwealth-media` (Mtglegacyai account), folder `prenet/`, served at
  https://media.bitcoinwealthpays.com/prenet/ : `prenet-teaser.mp4` (720p), `prenet-teaser-1080p.mp4`, `prenet-intro.mp4`,
  `prenet-intro-1080p.mp4` (uploaded 2 Dec 2026, size and MD5 checked). The raw files stay in the private bucket `prenet-media`.

## Connecting MTG's Google Form (before go-live)

1. MTG makes a Google Form with five **Short answer** questions, none set to Required (the page checks everything):
   First name, Email, WhatsApp number, Source, Consent. Settings: no sign-in, do not collect email addresses (the page
   sends its own Email answer). Responses: Link to Sheets.
2. From the form's public link (`.../viewform`), read each question's `entry.<number>` (the page source lists them in
   `FB_PUBLIC_LOAD_DATA_`, or use "Get pre-filled link"). The form's address with `/formResponse` at the end is `action`.
3. Fill `FORM` in `build.py`, build, and send one test with a real email; check the row lands in the Sheet.

## Connected (2 Dec 2026)

MTG's form "PRENET Leads" (https://forms.gle/kJx1yJUswx1v4gkr6) feeds the Sheet "PRENET Leads (Responses)" in his Drive. Three
test rows (TEST, TEST2, TEST3, example.com emails) were sent from the page and landed there; MTG deletes them.

## Go-live checklist

When PRENET announces a new registration count, change `COUNT, COUNT_SRC` in build.py (100,000+ since 2 Dec 2026, at MTG's request).


`python3 prenet/_build/build.py`, then `tools/qa/hscroll.js` (0 problems), `PAGES=/prenet/ tools/qa/player-check.js`
(0 failures), `python3 tools/og/check_og.py`, one real test lead, the `llms.txt` PRENET section (added 2 Dec 2026), merge main, PR, merge, check the live
page and the redirect. Then, if MTG wants every PRENET visitor to pass through the form, point the PRENET buttons on the
dashboards to mtgtribe.com/prenet.

## Checked on 2 Dec 2026 (the one-screen version)

hscroll 0 of 36 views; the form card at 320 to 1366 px with normal and 130% text, 0 problems; player-check 0 failures;
check_og OK; Impeccable 0 quality findings at 360 and 1280 px; the button on the first screen from 320x568 to 1920x1080
(portrait); the intro plays in the pop-up laptop (720p on phones, 1080p on computers) and Close brings the page back; the
form flow (hidden until the button, errors, email typo fix, phone formats, saving, "You're In", 3 second redirect to
prenet.world/ref/mtg, X, Escape and Back close it, return visit, #claim deep link) with a stand-in form address.

## The guide: mtgtribe.com/prenet/what-is-prenet/ (MTG, 3 Dec 2026)

MTG: "optimize ... when people search for anything to do with prenet ... What is prenet? How does prenet works? Is it a scam? ...
Google search results and AI search results ... optimize the videos." The capture page stays one screen, so the answers live on
their own page, built by `prenet/_build/guide.py` (with `guide.css`, `guide.js`; `PN_PREVIEW=1 ... <dir>` for a private preview).
Every button there goes to `/prenet/#claim`, so every reader can still leave their details.

- Sections, each a question people type, answered in its first sentence: what it is (old way and PRENET way, the stadium picture),
  how it works (three phases), the four structures (drawn, gold = you), how to join (6 steps), is it legit (checkable facts:
  register HRB 284602 B, DPMA trade mark 3020262065201), does PRENET pay you (no, PRENET's own rules), what is coming (NEX, PAIOS,
  project areas), ranks (13, three careers), countries (3 Dec 2026), 12 questions, sources.
- Videos: the intro (2:54) in the hero; PRENET's 6:48 "What is Prenet" explainer in #what (MTG, 6 Dec 2026: "insert it exactly where it
  will make sense"; `prenet-what-is-prenet.mp4` and `-1080p.mp4` on R2 bitcoinwealth-media/prenet/, cover from its own frame at 6:04,
  `src/whatisprenet-still.jpg`, drawn by `covers.clean_cover('whatisprenet')`); PRENET's 10:10 film "One Community. Infinite Worlds." in #next after the 4 Sleeping Giants (MTG, 8 Dec 2026, pre-approved;
  `prenet-one-community-infinite-worlds.mp4`, 720p like the original, on R2; cover `prenet-worlds-cover-*` redrawn 8 Dec 2026 at MTG's request ("boring ... the beautiful brown lady"):
  the woman holding the PRENET phone (9:38) on the left, the galaxy wall, the film's purple portal where the play button lands, three world
  windows (AI Studio, Health with PAIOS, Travel); source `tools/prenet/worlds-cover/cover.html`); and PRENET's explainer (4:12, `prenet-how-it-works.mp4` on R2 bitcoinwealth-media/prenet/, uploaded
  3 Dec 2026, 848x480 like the original), each with key moments (time buttons, `?t=63#v-intro` opens it there). The capture page
  keeps only the teaser in its structured data and sitemap entry (with 6 key moments, `?t=` works there too): each video is
  listed once, where it is the main thing.
- Structured data: Article, WebPage, BreadcrumbList, FAQPage, HowTo, PRENET as an Organization (legal name, register number;
  `#prenet`, shared with the capture page), Person (MTG), both VideoObjects with Clips. `build.py` writes both sitemap entries.
- Never: income, earnings or money; the total member count (the capture page keeps 100,000+); the managing director's name.
- Dated facts to refresh when they change: countries and MTG's numbers (`COUNTRIES`, the spillover and Joined After Me lines),
  `MODIFIED`/`CHECKED`. Covers: `tools/prenet/covers.py howitworks og-guide`.
- **Layout (MTG, 3 Dec 2026, second version: "people are visual ... in the hero section there must be a video ... break the text down
  into easy to read blocks and cards ... nice transitions ... easy to navigate up and down, left and right"):** the 2:54 intro in the
  hero laptop (phones: title, video, gold button on the first screen; desktop: words left, laptop right), key moments as a row of
  cards to swipe, At A Glance tiles (numbers count up), every answer in cards, rows of cards to swipe on phones (structures, what is
  coming) with arrows and dots, steps and phases as timelines, sections that rise into view, the menu button in the top bar (below:
  it replaced the first section bar the same day), a gold progress line, and the gold Up and
  Down buttons (`/assets/updown.js`, loaded directly so the preview has them too). Rules that keep Down landing on headings: every
  section starts exactly at its heading (no padding above the h2; bands and dividers are drawn outside the section box), no `footer`
  element inside the page (updown stops at every footer), small card titles are h4, and `guide.js` sets the next screens' cards in their
  final place just before Down measures. The swipe rows (`.rail`) and the section bar (`ol.sn`) are scrollers by design in `hscroll.js`.
- **The menu, on both PRENET pages (MTG, 3 Dec 2026: "I really, really liked how you designed the mint ... hamburger menu ... design a
  same menu for the prenet pages as well. Even on the bigger screen"):** `menu.py`, `menu.css`, `menu.js` in `prenet/_build/`, used by
  `build.py` and `guide.py`. One menu button in the top bar on every screen size; it opens /mint's floating glass panel in PRENET's
  navy and gold, placed right under the button: the parts as icon tiles (3 a row, 4 a row on the guide from 760 px), Take Action
  (PRENET News On WhatsApp, MTG's Income Streams), the gold Claim My Free Place last. Guide: 12 tiles jump to its parts and the part
  you are reading glows gold (`guide.js`); capture page: Watch The Full Intro plays the 2:54 intro right there, 8 tiles open the
  guide's parts, Claim opens the card. A tap outside only closes the menu; Escape closes it and gives the focus back; opened with the
  keyboard, it starts on the lit tile. The guide's top bar: logo, Invited By MTG (from 561 px), Join Free, the menu button.
- **The presentation and Log In (MTG, 3 Dec 2026: "a small section just for the presentation PDF slides, to be downloadable ... a nice
  thumbnail ... on the menu ... a button ... to log in"):** section `#presentation` right after What Is Coming To PRENET? (the slides
  end on the same projects): three real slides fanned like a deck (`prenet/img/prenet-presentation-slide-*.webp`, cover in front), a red
  PDF tag, the slide count, a gold download badge under the deck, the blue Download The Presentation button (`download` attribute, saves
  as PRENET-Business-Presentation.pdf) and Open It In A New Tab. The file is `/prenet/pdf/prenet-business-presentation.pdf` (5.4 MB,
  23 slides, from `prenet-media/presentations/`; every page checked identical to the original; the designer's name removed from the
  file's hidden details; the names on its dashboard pictures are the designer's samples). One calm line says the bonus slides belong
  to partner projects with their own terms. Search: a DigitalDocument in the structured data, the PDF in sitemap-home.xml, a line in
  llms.txt. The menu's Take Action is now a 2 by 2: Log In To PRENET (https://prenet.world/login, new tab: the login page in the search
  index; MTG's recording shows the back office at prenet.world/dashboard; prenet.world refuses automated checks), Presentation (PDF),
  PRENET News On WhatsApp, MTG's Income Streams. Both pages.
- **The audit before go-live (MTG, 3 Dec 2026: "audit it thoroughly ... dominate the rankings, conversions, and beyond"):**
  - Speed: Manrope comes from this site (`/prenet/fonts/manrope-latin.woff2`, the latin variable file from Google Fonts, SIL Open
    Font Licence, preloaded), on the guide and the capture page; no blur behind cards (only the top bar), covers in 640, 960 and 1280
    with `sizes` matching the laptop screen (86vw on phones). Lighthouse mobile, local server: guide 95 / 100 / 100 / 100, capture
    page 100 / 100 / 96 / 100 (performance, accessibility, best practices, SEO); GitHub Pages also compresses, so live is faster.
  - Card titles right under a section heading (the three points, Does PRENET Pay You?, the three careers) are
    `<p class="ct" role="heading" aria-level="3">`: the right level for screen readers, and not an h3, so Down does not stop on them.
  - Slide-in cards: the "revealed" rule comes after the slide-in rules, so on phones they settle exactly in place (before the audit
    they stayed 30 px low and crowded the next block).
  - Two calm gold strips (`.strip`): after the stadium picture (the Global Line timing line) and after Is It Legit? ("Checked the
    facts?"). With the hero, How To Join and the end card, the guide has a Claim button in every part of the read.
  - **Where guide leads come from:** the gold buttons stay plain `/prenet/#claim` (one clean address in search). `guide.js` hands the
    source to the capture page through this visit's `pn_src`: a tagged link to the guide (`?utm_source=facebook`) or the site that sent
    the visitor (`from www.google.com`), then `via=guide`. In MTG's Sheet a Google reader who signs up shows as
    `mtgtribe.com/prenet | from www.google.com | via=guide`.
- Internal links (3 Dec 2026): the footers of the home page, /cc/, /cntn/ (and the Canton reports), /mint/ link PRENET to /prenet/;
  the dashboard card's guide chip links the guide; `streams.json` and llms.txt name it.

## The focused PRENET pages (MTG, 11 Dec 2026: "Build them")

`python3 prenet/_build/topics.py` writes four pages next to the guide, one search question each (`PN_PREVIEW=1 ... <dir>` writes private previews):
`/prenet/login/` (login help), `/prenet/was-ist-prenet/` (the guide's core in German, hreflang de with the guide as en and x-default),
`/prenet/global-line-matrix/` and `/prenet/nex-generation-systems/`. They reuse the guide's helpers, CSS, menu and bottom bar, and every
button leads to `/prenet/#claim`. Each has its own FAQ (FAQPage), breadcrumb and Article; the login and German pages also a HowTo. No
VideoObject and no video in their sitemap entries: the videos stay listed once, on the guide (the German page shows the 2:54 intro,
the others link into the guide's videos at the right moment). build.py adds their sitemap entries; llms.txt lists them. The guide links
to them (the More PRENET Guides block before its last call to action, and one line each in #structures, #join and #next);
clone.py takes those links and the hreflang line out of the partner copies. Same rules as the guide: only facts already checked there.

## The bottom bar on both PRENET pages (MTG, 6 Dec 2026)

"Like the Mint page ... 4 primary buttons ... the one at the center ... my registration link ... premium app." `M.dock()` in
`prenet/_build/menu.py` (styles and the active-tab script in `menu.css`, `menu.js`): Home (/prenet/), Guide (the guide's top), the raised
gold **Join Free** in the middle (https://prenet.world/ref/mtg, `rel="sponsored noopener"`: straight to PRENET's registration with MTG as
sponsor, his choice, not the form), Roadmap (the 4 Sleeping Giants, #next) and FAQ. Phones and tablets: a full-width glass bar; above
820 px a floating dock. On the guide the tab of the part you read glows gold. The Up and Down pair sits above it. On short phones
(720 px tall or less) the capture page drops its Pre-Launch pill and tightens the headline so the Claim button stays clear of the bar.


## The German explainer (11 Dec 2026)

MTG: "Put it live on the German page". PRENET's own "PRENET erklärt" video in German (4:17, 848x480), `prenet-was-ist-prenet-de.mp4` on R2
bitcoinwealth-media/prenet/ (size and MD5 checked), cover `prenet/img/prenet-wasistprenet-de-cover-*` from its own frame at 1:09 ("Vier Strukturen.
Ein Netzwerk."). It is the main video of mtgtribe.com/prenet/was-ist-prenet/ with 13 German key moments and its own VideoObject (inLanguage de):
`G.VIDS['de']` in `prenet/_build/topics.py`. The English guide does not list it.

## English | Deutsch (11 Dec 2026)

MTG: "add all three and publish". The PRENET menu opens with an English | Deutsch switch (`lang_switch()` in `prenet/_build/menu.py`, `lang=` on
every `M.panel()` call; words, not flag emojis, because Windows shows flags as letters). The guide's hero has "Auf Deutsch lesen", the German
page's hero "Read In English" (`.langsw` in guide.css). The capture page's footer has "Auf Deutsch lesen: Was ist PRENET?". The short address
mtgtribe.com/prenet/de forwards to the German page (`prenet/de/index.html`, noindex, canonical to the German page, not in any sitemap).
Partner copies get none of it (clone.py removes `.dlang` and `.langsw`).
