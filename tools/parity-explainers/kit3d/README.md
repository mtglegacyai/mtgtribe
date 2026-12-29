# kit3d: the shared 3D kit of the seven remade Parity explainers (24 Dec 2026)

MTG approved video 2 (`../how02/`) as the standard ("Approved, start on the other six videos"). These six are built the same way: code only, the
narrator's voice copy (HeyGen, voice only, all six readings done, nothing more needed), the series' own music, no Papi, no HeyGen pictures. Nothing here goes live before MTG says so.

A film is a folder with `script.txt` (his words, `@site` and `@mtg` endings), `words.js` (when each word is said), `scenes.js` (cameras and pictures), `film.js` (headlines,
chapters, closing card) and `sfx.py` (a soft sound per picture). The words set the time: `q('word',about)` is the second he says it. The audio stays outside the repo.

| Film | Video | Its pictures (never use them again) |
|---|---|---|
| `what01` | 1 What Is A Prediction Market? | jar of sweets, hill of guesses, telescope, station split-flap board, price gauges, a glass tube of one dollar, a new train line, two crowds, the question machine |
| `../how02` | 2 How Does Arbitrage Work? | two shops on one street (see its README) |
| `diff03` | 3 Is This Crypto Trading? | theme park at dusk, roller coaster, greed and fear balloons, the engineer with a ruler, two glass jars that must fill, the gate where every gap is checked |
| `why04` | 4 Why Now? | a road that grows from 2 to 6 lanes, car-park towers (1 car = $1 billion), filling-station prices, JD's real photo on a billboard, the bridge, the pre-launch wall, Panama palms, balloon arch |
| `start05` | 5 How Do I Start? | an airport: booking, passport control, luggage belt, the slip, the gate, a plane, a ring of 90 days |
| `timing06` | 6 When Does My Money Start Working? | a bakery: dough, oven, shelf, the closed sign, a calendar that slides one day, the sourdough jar, loaves of every size |
| `plan07` | 7 How Does The Compensation Plan Work? | a choir: 1, 10, 100, 1,000 singers (all really there), the slice of the day's earnings, the song sheet, the $1,000 podium |
| `luck08` | 8 Is This Gambling? (new, 25 Dec 2026) | a grand hall: the roulette wheel and its 37 numbers ($37 in, $36 back), the coin toss, two ticket windows, a calculator, the wall of questions, stepping stones over a stream, two doorways |

**Video 4 must be updated** after 24 Jan 2027 (the summit) and after the launch.

- `node kit3d/lint.js FILM 16x9 site` headlines on their words, frames, fast flights. `./kit3d/sheet.sh FILM 16x9 site 1.2,5.8,.. OUT.jpg 4 560` a contact sheet of moments: look at every scene before rendering.
- `python3 kit3d/mix.py FILM voice WORK site SND` sound; `./kit3d/run.sh FILM 16x9 site WORK/fr FRAMES` render (3 browsers, 1 to 1.5 hours a film, safe to start again); `python3 kit3d/mix.py FILM join WORK site WORK/fr OUT.mp4`.
- `node kit3d/cover.js FILM OUT.jpg` the cover (words in `covers.json`). `./kit3d/finish.sh FILM NAME` joins, makes the small file, checks and puts both on the private preview.
- Colours are six digits (`#ffffff`, never `#fff`). Many people at once: `folk()` in props.js makes a whole row one shape, so 1,110 singers cost little.
- `VARIANT mtg` is the cut for his socials (the address said and shown); 9:16 and 4:5 come from the same scenes after his OK.

Publishing order (25 Dec 2026: the Download button of a new video answered 404 for a few minutes): run `parity/_build/build.py` first, THEN
`tools/media/r2media.py sync`, never both at once: the build writes `parity/_build/downloads.json`, the list of saving copies the sync uploads.
In a headline (`hl()` in core.js) write an equals sign as `&#61;`: a bare `=` ties a word to a spoken word and prints nothing.

**MTG's own coaching film, `lead09/`** (28 Dec 2026, his V3 voice, his signature ending and closing track; its pictures are listed in its README).
**His second coaching film, `invite10/`** (29 Dec 2026, how to invite without chasing; its pictures are listed in its README; `man()` got a party hat, `o.party`).

**Never send an `@label` to the voice** (29 Dec 2026): labels such as `@site`, `@mtg` and `@client` are for our scripts only. One was read aloud after
the last line of the coaching film and went live. Strip them from the text first, and listen to the very end of every finished film.
