# PRENET posts (MTG, 3 Dec 2026)

MTG: "I want to post about PRENET regularly ... TikTok and all the socials ... Telegram status." On format he said "do what is
best, use your intuition", so: short 9:16 videos (about 30 s), **no voice** (no HeyGen credits; most status and feed videos play
muted first), text and motion carry the message, one true proof point each, the night-sky look of mtgtribe.com/prenet, and the
link pill `mtgtribe.com/prenet` on screen the whole time. One post a day across his platforms, each with a posting pack.

Rules for every post: PRENET's own rules forbid income talk (`tools/prenet/BACKOFFICE.md`): free, early position, community,
never money, earnings or returns. Numbers come from MTG's back office and carry their date. Never show other members' names.
Every link in a caption carries `?utm_source=<platform>` so his Sheet's Source column shows which platform brings leads
(TikTok and Instagram captions are not clickable: "link in bio" and the plain address).

## Build

`npm install` here (fonts), serve this folder (`npx http-server@14.1.1 -p 8811 -s -c-1 .`), then:
`node render.js p01 test 0,6.8,12.5` (look at moments), `bash build.sh p01 <name>` (900 frames, mix, x264 CRF 17).
**The sound is soft nature, never a beat** (MTG on post 1's first mix, 3 Dec 2026: "too loud ... not soft at all ... soft, refreshing,
almost like the raindrops ... an ocean ... a gentle breeze"; he loved the picture). **MTG picked the soft rain (3 Dec 2026) and asked for half the volume: `mix.py pN` is rain at -24 LUFS, every post.**
(`mix.py pN ocean` still exists: waves in front, breeze, light rain behind.) Rain: gentle rain in front, distant waves: a wave breaks as the key number lands and on the call to
action, a very soft pad and a few water-drop notes, MTG's four signature sounds quieter, master -24 LUFS (true peak -8), silence on
the last frame. **Every moment on screen has its own sound (MTG, 3 Dec 2026: "each and every thing that pops up ... must not just appear
silently ... mustn't irritate the ears"):** `sfx.py` (bubble pops, glass bells, checks, airy whooshes, the counting flutter that
climbs with a counter and the "ding-DING" with sparkles when a number lands; no cash register sound, PRENET never suggests money)
and each post's `pN/sfx.json` (time, kind, options: one line per thing that appears). The bed stays at -24 LUFS; the effects sit
on top (`FXG`, default .75; a gentle limiter, true peak about -4). A new post is not done until every pop-in has its line.
To change only the sound of a finished post: run `mix.py`, then put `out/mix.wav` on the existing mp4 (`-c:v copy`). Each post: `pN/stage/index.html` + `timeline.js`, `pN/pack.txt`.
Finished files are kept in the private R2 bucket `prenet-media`, folder `posts/`.

## Posts

1. **p01 "64,863 People Joined After Me" (3 Dec 2026):** hook "11 Days Ago, I Joined Something Free. Since Then...", the counter
   from ME down the Global Line, the queue picture (where it stops: "It Counts People, Not Money"), free / no investment / no
   promises, 92,900+ members in 228 countries with South Africa #2, the live page in a gold phone.
2. **p02 "17 Days In. Level 4 Unlocked." (9 Dec 2026, MTG: "make it, with the TikTok-safe wording"):** MTG reached Leader, level 4 of 13.
   A gold 04 medal and the hook, the climb (Fusor, Starter, Builder, Leader, "I'm Here"), the proof cropped from his Career & Ranks
   screenshot (the "32 Direct Partners / 36 Team" chips covered), the 13 levels with Diamond next ("What Does Each Level Take?", answered
   by the guide's ranks section), 115,000+ members and "Everyone Starts At Level 1. The Sooner You Start, The Sooner You Climb.", the
   live page in the gold phone. TikTok-safe as is: no money, team-building or structure words. Covers: `p02/cover/cover.html?v=916|pin|yt`.
   Renders from the files (`BASE=file://$PWD`, render.js allows file access), no server needed.

3. **p03 "130,000+ Members In 24 Days" (14 Dec 2026, MTG: "Animate this like you did the other one"):** PRENET's own poster (`p03/stage/poster.jpg`),
   kept whole and brought to life, 15 s: fireworks at the top corners, 130,000+ lands with the counter and ding, each line punches in with its
   own sound, gold shines, the robot's eyes glow, the city lights on the globe twinkle, the prelaunch banner breathes. Frame 0 is the whole
   poster (the preview). `?v=916` (1080x1920, hook "Still Free To Join. Still Early." above, the pill and two pointing fingers below) and
   `?v=45` (1080x1350, the poster alone): `Q='?v=45' VH=1350 FR=frames45 node render.js p03 all 6`. Files on R2 (`prenet-media/posts/`,
   public copies in bitcoinwealth-media `downloads/prenet-posts/`).

4. **p04 "140,000+ Members In 27 Days" (18 Dec 2026, MTG: "Animate the attached image such that it stops the scroll, grabs the eyeballs, and make
   someone take action to go to mtgtribe.com/prenet ... And join"):** PRENET's new poster (`p04/stage/poster.jpg`, 1022 x 1280), post 3's motion
   re-mapped to it (the regions in `R`), plus a light burst and rays where the hands meet (`hi5`, four times), the robot's antenna glowing like a
   beacon and the parrot catching the light. 9:16: hook "They Didn't Wait." / "Free To Join. Are You In? 👀", then "Join Free Here 👇", the gold
   mtgtribe.com/prenet pill with 👉 and 👈 pointing in from each side and ☝️ below, all bobbing and flashing gently; 4:5: the poster alone.
   34 sound moments (`p04/sfx.json`), rain bed. Files on R2 like post 3.
   **MTG chose the 4:5 (18 Dec 2026: "I like the second one, put my URL on it, just below the AND WE ARE STILL IN PRELAUNCH ... The vertical video is
   too tall and doesn't display in full on my WhatsApp status"):** `pill45()` puts the gold mtgtribe.com/prenet pill on the globe under the banner, 👉 and
   👈 each side and ☝️ below on soft dark halos, all bobbing and flashing gently, from frame 0. File: `PRENET-140000-Members-4x5.mp4`.

Next ideas, in order: the old way vs the PRENET way ("every new company makes you start from zero"); South Africa #2 (country
pride, then Nigeria, the Philippines); what PRENET is and is NOT; spillover is real (Binary 15 vs 13 referred); inside the back office (32 languages, team broadcast, live counter). Vary the format every time.
