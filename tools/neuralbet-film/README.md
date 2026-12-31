# The 3D films of mtgtribe.com/neuralbet (27 Dec 2026)

MTG: "design something that is just breathtaking ... that will stop the scroll and explain whatever topic needs to be explained ... almost impossible to misunderstand ... even use the 3D art effect, HD art effect, again, without
touching my agent credits ... without necessarily making it longer than it is. It is 1 minute 17 seconds." And on the play button: "designed differently from the other videos ... I want that little distinction."

Page 1, What Is Neural Bet?, is live since 27 Dec 2026. MTG the same day: "do the next page, one page at a time, show me the preview first, if I like it, I'll tell you to put it live."

Page 2, How Does Neural Bet Work? (`how/film.js`, 1:07 and two extra answers): its method as a place. One ring of light on black water (96 marks, one for every quarter of an hour of a day) with five stations; the robot rides
the ring, the camera stands inside it and turns from station to station: two boards of prices, two jigsaw pieces that fit only when question, deadline and rules agree, an adding machine and a gauge with a gold line at 3%, two orders
that leave in the same instant and come back chained together, and the list (one small loss among the sample lines). The two builders are seen from behind, unlit: page 3 shows them.

Page 3, Who Is Behind Neural Bet? (`team/film.js`, 0:59 and one extra answer): two towers on black water, a teal one for the product side and a violet one for the markets side. The robot finds them with a torch, a shutter opens, and what
the team lists about each founder flies in as blocks, word by word, and slides into the tower. On "together" the cables meet in the middle, the deck closes, and six small people walk over it with their phones; between the two sides stands
the app, which opens like a door for page 4. **Real people:** their two public photos stand still in a gold frame, exactly as on the page; nobody here moves, redraws, lights or speaks for them, there is no 3D likeness, and AS
PRESENTED BY THE TEAM stands over each photo from the first fact on. Company names in letters only, never a logo. Extra answer: the two companies behind the app, from Quick Answers.

Page 4, How Does The App Work? (`app/film.js`, 0:57 and one extra answer): the app is one giant telephone on black water. Its screen parts, we fly in, and its three cards are three small living worlds. **Open:** the way home, the queue, the
sofa, the button in the chat. **Fund:** digital dollars roll along a rail from the exchange, and the Auto-deposit switch is a real one: green, the points lead to the company and LENT rises in gold as big as anything on the card; grey, they
lead to a glass that waits. **Follow:** a board whose lines turn over, day by day, with losses among the gains; SAMPLE DATA stands on the board from its first moment and NOT A FORECAST joins it on the word. The address is dots, never
letters. At the end we fly out the same way and the screen closes. Wide: the telephone lies on its side, cards next to each other. Tall: it stands, cards one under the other, and the camera scrolls. Extra answer: how you log in. The
walkthrough video of the same page stays under the film; `sitemap.py` keeps both.

Page 5, What Will You See Each Day? (`daily/film.js`, 1:02 and one extra answer): one LINE is the hero. YES and NO clap together and become a bar with its time and its result; lines pile into a day, seven days are a week, thirty a month.
Then the day opens: its 24 lines fly out and lie down as the steps of a staircase on black water, each one higher or lower than the last by exactly its own cents, and you walk it: **the curve**, with the gains so far over your head, down a
step at the red one. **Each line** is taken apart (question, time, result) and goes back into the list, where the red one is clipped in with its minus sign. **The count** is three glass tubes, one ball for a trade whatever its size, and
digital dollars are turned away at a barrier. **The scale** is $100 as a wall of 100 coins, one of them pulled out as a dial of 100 cents. All of it is one and the same sample day (`DAY`: 24 trades, 21 gains, 3 losses, +$0.31), so every
number agrees with every other one, always beside SAMPLE DATA or SAMPLE DAY; the days, the week and the month carry no amounts. Then NOT A FORECAST, FROM NEURAL BET and NOT LIVE on their words. Extra answer: why above 97%, on a pair of
scales, one disc for a cent. A line of hers that is heard wrong can be recorded alone and laid into its own slot, so the pictures keep their times ("Your gains, so far": the comma gives the s back).

Page 6, Where Does Your Money Go? (`money/film.js`, 1:08 and one extra answer): two islands and one drawbridge. On yours a giant leather wallet with one lock, and you hold the only key. The big **switch** hangs over the way out like a gate: green, the bridge lies down and
what arrives rolls straight across; grey, the bridge stands up and the coins wait in the wallet. Across it they roll through the ring (ULENDY, a lending program) into the company's glass room, and a paper flies back to you: THE LOAN, OWED TO YOU. The way back is a small
ferry, steered by the robot: you ask, the board with the terms of your loan says when, and it brings the coins home. Then what being paid back rests on: one pillar, the company, and next to it only the outline of where collateral would stand. No amount of money is shown, so
nothing can look like a result; the extra answer (a neighbour, $100, a watch) is marked EXAMPLE. Its square thumbnail is drawn for itself (`money:SQF`, `money/sq.webp`).

Page 7, Deposits And Withdrawals (`io/film.js`, 1:13 and one extra answer): a cable car at night with three stations on snowy peaks: your exchange, your Neural Wallet, the company. The five ropes are the five networks, and choosing one in the app leaves only that rope lit. The
cabin carries your coins, its destination sign is your address, and the long board on its roof is the hash (marked EXAMPLE), the same one that the explorer shows. A withdrawal is a cabin that comes down to you. How long: a station clock with a green slice of minutes, 48 marks round
its edge, and the page with your terms, which sets the hands. Paid by card: a wall of 30 days that opens the barrier. Extra answer: the five ropes side by side with the coins each one carries, then USDT and BEP20 at both ends. On a phone the same world is stacked upwards.


## Every film ends properly (MTG, 28 Dec 2026)

**A new cut gets a new file name** (`TAKE` in encode.py: `...-explained-2-wide.mp4`), never the old one: media.mtgtribe.com is one storage for the live website and the
private preview, so uploading a changed film under a live name would put it on the live page before MTG said yes, with the old subtitles. `r2media.py dry` first: it must only add.

MTG on page 2's first ending ("A robot does the work. Next: who built it?"): "sounds like it was cut off before it actually finished what it was explaining. Fix this such that this and all videos end properly." So, on every film:

1. **The idea is closed:** one short line that sums it up ("So, that's the whole loop: watch, match, compute, buy both and report."). Never end on a question or a bare "Next".
2. **What the next page gives you**, as a full sentence ("On the next page, you'll meet the two people behind it.").
3. **"Thank you for watching."**, with THANK YOU FOR WATCHING in the picture, the robot waving, and a picture that closes too (page 1: the coin that opened the film clicks shut).
4. **A calm hold** of about 1.9 seconds after her last word (`end` in `voice/<page>.json`) before the phone closes.
5. **The extra answers finish their sum** as well (page 1: $1.00 comes back, the fees first, the rest is the gain) and hold for 1 second (`start` in film.js).

Listen to the last ten seconds alone before showing it: does it sound finished with the screen off?

- **What it is:** one connected 3D world (black water, two market towers, the robot in its phone, one person, a coin that parts into YES and NO), one camera that never stops, every move on the word it belongs to. Her voice alone, no sound
  effects, no music. No HeyGen, no credits, no stock pictures: our own WebGL2 renderer, drawn with the Chromium that is already here.
- **Honest pictures:** 48¢ + 49¢ lie in a tray that is one dollar wide, to scale; the 3¢ gap is as small as it really is, the fees fill it first, the gain is what is left. IT'S A LOAN is the biggest word of the film. No growing piles
  of money, nothing that looks like a promised return. The prices carry EXAMPLE.
- **Two shapes:** wide (16 to 9) and tall (4 to 5, phones), each with its own cameras and places (`wd(wide, tall)` in film.js), never one cropped out of the other. Her subtitles run on the lowest fifth of the wide picture and under the tall
  one, so nothing important goes there.

## The files

| File | What it does |
|---|---|
| `gl.js` | the renderer: metal, glass, letters with real depth, water that mirrors, soft light, lens blur, glow |
| `world.js` | the actors: robot, phone, tickets, towers, person, chair, Bitcoin, the YES and NO coin |
| `what/film.js` | page 1: the 18 shots (`SH`), what happens when, `COVER` (the 6 second loop behind the play button) |
| `how/film.js` | page 2: the shots go by station (a heading, `STEP`), the whole ring is turned under the lens so the light always comes from the camera's side; `atTop` turns every station to the camera when it is seen from above |
| `team/film.js` | page 3: two towers, one bridge (`pylon`, `bridge`, `app3`), the small people who walk over it (`crowd`), the robot's places (`BP`), the two companies in its extra answer (`answer`). The founders' photos are the ones of the page, never moved, lit or changed: `PHOTO` undoes the film's own tone so they look the same here |
| `app/film.js` | page 4: the telephone (`giant`), its three cards (`open1`, `fund`, `follow`), what is not in use waits under the water (`sunk`), names over the cards (`names`) and inside them (`here`), the login in its extra answer (`answer`) |
| `daily/film.js` | page 5: the sample day in cents (`DAY`, everything reads it), the calendar (`cal`), the staircase (`steps`, `walkAt` = where you are on it), the line taken apart (`parts`), the list (`listB`), the tubes (`count`), the wall and the dial (`scale`), the pair of scales in its extra answer (`answer`) |
| `money/film.js` | page 6: the switch and the bridge that follows it (`sw`, `br`, `gate`, `bridge`), the wallet (`wallet`), when each coin arrives, crosses and comes home (`DROPS`, `WAITS`, `CROSS`, `BACKS`), the papers (`papers`), the ring (`ring`), the company (`firm`), the ferry and its board (`ferry`, `board`), what the loan rests on (`rests`), the page with the terms (`terms`), the neighbour and the watch (`answer`) |
| `io/film.js` | page 7: the peaks (`peak`), the three stations, the gates and their ropes (`gantry`, `ropes`), where each cabin is (`cabA`, `cabQ`), the address and the hash on it (`tagAt`), the explorer, the note that asks (`ask`), the clock (`clock`), the 30 days, the robot's places (`BP`), the five networks (`answer`) |
| `render.js` | pictures: `node render.js what wide .4 test 8.6,33.4 OUT` for a look, `range` for the film |
| `farm.sh` | every picture of the film: `bash farm.sh what 111 $W` (about 2 hours) |
| `encode.py` | pictures and her voice become the films, the covers and `neuralbet/_build/voice/what.film.json` |

## Change something

1. Change `what/film.js`, look at a few seconds with `render.js ... test`, in both shapes.
2. Delete the pictures of the seconds that changed (30 a second, `f00000.jpg` on), start `farm.sh` again: it only makes the missing ones.
3. `python3 tools/neuralbet-film/encode.py what $W`, then `python3 tools/media/r2media.py sync` (the films play from media.mtgtribe.com and are never in git), then `python3 neuralbet/_build/build.py`, `python3 tools/neuralbet-film/sitemap.py` and `og.py what-is-neural-bet`.

A new recording of her voice moves the words: the times in `what/film.js` follow `neuralbet/_build/voice/what.json` and are changed by hand.

## The player and its play button

**Every video of the guide plays in the smartphone frame** (MTG, 30 Dec 2026: "make sure all the videos play inside a smartphone frame ... Each video must have a clean thumbnail as well ... a square shape so that they take a small space on
the website, and they look small, clean, professional, and fresh like they on a small app"). The frame, Close, Full Screen and the way back to the page are the shared player's (`assets/tribe/mtg-player.*`), the same as on his other sites.
`neuralbet/_build/src/film.js` adds what is under a film's picture: her words, play and pause, the line you can drag, the sound. Nothing lies on the picture. When a film or an extra answer is over, the phone closes itself. Full Screen on a wide
screen, and a phone turned on its side, get the wide picture with her words in its lowest fifth. A slow line gets the light film; a film that cannot be loaded leaves its cover, the voice and the words. No film starts by itself.

**Thumbnails:** `python3 neuralbet/_build/thumbs.py` draws the small squares (`neuralbet/img/sq-*.webp`), without words: a moment of the film, its middle free for the play button. A new film needs its line in `SQ` (`f-<page>`), each extra answer too
(`x-<page>-<key>`). On the page: `thumb()` in neural.py, `.vt` in nb.css, one large square and the small ones in a row under it.

**The explainers' play button (`.x .pb`)** is a round glass jewel, teal to violet. Every explainer of this guide gets this one. Gold stays for the tutorial and app films.

A page gets a film by its name in `FILMED` (build.py), its extra answers in `EXTRA` there (when each one starts, its name: 16 letters or less, it stands under a small square), its words in `voice/<page>.json` and its files in `voice/<page>.film.json`. `NB_LOCAL=1 python3 neuralbet/_build/build.py` plays the films from this folder, for local checks
only: build without it before publishing.

**Before sending films to storage, look at the names, not only the count** (29 Dec 2026): `r2media.py sync` sends every file that differs from storage, so a checkout that is behind main can put an older video of another page back on the live site. Bring the branch level with main first; if a name that is not yours is still on the list, send only your own new files.
