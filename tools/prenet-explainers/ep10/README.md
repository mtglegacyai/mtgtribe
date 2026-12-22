# PRENET promo 4: "150,000+ In 30 Days. Final Phase Of Prelaunch." (21 Dec 2026)

MTG sent PRENET's 150,000+ poster and announcement and asked: "Craft a new promotional video based on this announcement." Every fact is
PRENET's own (the announcement of 21 Dec 2026): over 150,000 members in 30 days, 235 countries and territories, still in prelaunch, "now
entering the final phase of our pre-launch", new videos members can personalize and share, a Christmas video in several key languages.
The video says "Prenet says" for the final phase and shows "Source: PRENET's announcement" under it. No dates, no launch promise, no income
words (TikTok safe: `script.py` checks the banned list).

**The first promo under the living-characters rule** (MTG, 18 Dec 2026, CLAUDE.md): no dots. Little emoji people in mixed skin tones walk in
with a bob and a lean, hop twice when they arrive (a sparkle over the head), now and then bounce, some dance. Noto's walkers face left, so the
ones walking right are mirrored (`drawP()` in stage.html; checked at 160 px). The scenes:

1. Hook (frame 0 is the preview): the counter climbs to 150,000+ as he says it, a crowd walks in from both sides (back row smaller), "Still
   In Prelaunch 🚀" on "launched".
2. "The Latest PRENET News": the newspaper spins in.
3. The counter again, "Members 🎉", people pop up around a turning globe (🌍🌎🌏), 235 countries counts up, a "Month 1" stamp lands.
4. "The Big One 👀": the prelaunch bar fills, a runner reaches the glowing final stretch and dances; "The Final Phase 🔥".
5. "The Doors Are Open": the door swings open, people walk in through it; "Projects Start Later", "Free To Register".
6. "Everyone Who Joins After You Is Placed After You": people walk in and line up behind YOU.
7. "More Is Coming 🎬": a phone with the video, the name tag becomes "Your Name", three cards fly to three friends who hop; at Christmas
   the screen turns to the Christmas video, greetings pop over them, snow falls.
8. "This Festive Season 🎄": the gift shakes, the lid flies off, "Your Free Place" rises out with confetti, two friends celebrate.
9. to 12. As promo 3: No Pressure, No Promises, Learn First; Step 1 mtgtribe.com/prenet; Step 2 mtgtribe.com/group; the end card with both
   addresses and "Final phase. Don't watch from outside."

**Sizes:** `v` 1080 x 1920 (TikTok, Reels, Shorts), `f` 1080 x 1350 (WhatsApp status: MTG, 18 Dec 2026), `h` 1920 x 1080 (YouTube, after approval).

**Build:** one V3 request (`script.py`, 1:07), the avatar from the same audio URL (look 31b9, default engine Avatar 6 Turbo, 1:1, 1080p, no
motion prompt), `bash frames.sh avatar.mp4 $B/stage/av 0.04`, `python3 gen_tl.py $B/voice.json $B/stage 2008`, `python3 mix.py $B`,
`BUILD=$B node render.js v|f|h range A B $B/<dir>`, x264 CRF 18 with mix.wav. `gen_tl.py` turns "one hundred and fifty thousand" into 150,000,
"two hundred and thirty five" into 235 and "thirty" into 30; `SPLIT` keeps "the final phase" on one caption line.

**Lip sync (measured before MTG saw it):** MediaPipe lip gap against the voice (`../ep08/qa/`), the same method on the approved promo 3:

| raw HeyGen render | lips close on b/p/m vs the sound | envelope lag |
|---|---|---|
| Promo 3 (approved) | +1 ms | 90 ms early |
| Promo 4 | +70 ms | 70 ms early |

This render's lips ran about one frame later than promo 3's, so the frames start 0.04 s into the render (`frames.sh ... 0.04`): no new render,
no credits, the voice untouched.

Files (R2 bitcoinwealth-media `downloads/prenet-explainers/`, private copy in prenet-media `explainers/`): PRENET-Promo-4-150000-Final-Phase-9x16.mp4, -16x9.mp4,
-4x5.mp4. Approved by MTG 21 Dec 2026; thumbnails in `thumbs/` (`cover.html`, `shoot.js`), posting pack `POSTING-PACK.txt` (utm_campaign=promo4_150k).
