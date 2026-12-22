# Parity explainers in Leo's voice (MTG, 19 Dec 2026)

MTG: "the first parity explainer video, just an educational video that explains, just the basics about prediction market. What is prediction
market? How does it work? Examples of prediction market, companies, systems, platforms ... and then tie it all back to parity with a strong
call to action for people to learn more on mtgtribe.com/parity ... compelling ... very educational ... a compelling call to action without
being pushy or salesy ... the same Leo voice ... do not use my theme music. Do not use my voice."

So every Parity explainer: HeyGen **Leo deep (MTG mascot lion)** `4ec6a65bf38040b680767204ad759374` (no pitch shift, delivery tags, word
timestamps), never MTG Master Voice V3, never his theme song, name, signature, photo or socials in the voice. Music from HeyGen's catalog.
Two cuts from one take: **mtg** (his address, mtgtribe.com/parity, said and on the button, a small address pill in the header; for every
platform except TikTok: TikTok removed explainer 1 on 20 Dec 2026 for Regulated Goods and Services, so no Parity video goes there) and **neutral** (builders' copies: "Ask the person who shared this video to show you, step by step").
**Never "Link in bio"** (MTG, 19 Dec 2026: "Never use 'Link in bio' CTA ever again on any of my videos. Always use the given website address"):
the TikTok cut made that morning was retired the same day.
Honest and calm: no returns, no income, the risk line on the end card; facts checked the day they are written (sources in each `script.py`).

## Episode 1: What Is A Prediction Market? (`ep01/`, 19 Dec 2026)

2:58 (mtg, every platform), 2:56 (neutral), 9:16, 1080x1920. The picture: one focal point at a time, on the word that names it.

| Narration | Picture |
|---|---|
| What if you could put a price on tomorrow? | PRICE, a gold price tag swinging, its digits rolling (frame 0 is the preview) |
| Will it rain? Will interest rates fall? Who wins the final? / billions / It's called a prediction market | three question cards, $ BILLIONS, PREDICTION MARKET in a ring, "How it works, in 2 minutes" |
| where people buy and sell answers ... two sides. YES, or NO. / a price between zero and $1.00 / right answer pays $1.00, wrong pays nothing | the market card: people, BUY and SELL, YES and NO, the 0 to $1.00 ruler, Right answer $1.00 (a coin drops in), Wrong answer $0 |
| The price is the crowd's best guess ... about a 70% chance | the crowd's dots flow into one price, YES 70c, the 70% gauge |
| Like a weather forecast ... thousands of people ... moves as the news comes in | Weather Forecast 70% beside Prediction Market 70%, one weather service against thousands of dots, a live price line jumping on the news |
| Will it rain in Cape Town tomorrow? 70c / clouds, people buy YES, 85c / it rains, YES $1.00, NO $0 / sell any time | the example card: a price chart, clouds, BUY YES chips, the line climbs, rain, the result, "Sell any time before the end" |
| markets on almost anything | six tiles: Weather, Elections, Sports, The Economy, Crypto, Award Shows |
| 1988, the University of Iowa ... often beat the polls | 2026 rolls back to 1988, the Iowa Electronic Markets card |
| Kalshi, regulated in the United States, Polymarket, built on the blockchain, tens of billions every month | the two names as plain text (never their logos), TENS OF BILLIONS, the source line |
| But here's what most people never notice. | the eyes |
| the same question, two prices, 41c and 55c, 96c, one side pays $1.00, a price gap | Platform A and B (each with its own crowd), 41c YES, 55c NO, Together 96c, the gap bar (4c) |
| Gaps can close in milliseconds. Finding, checking, acting fast ... what Parity is built to do | the gap closes, 1 Find 2 Check 3 Act fast, Parity's mark |
| So now you know ... / Everybody sees the question. Now, you see the market. | the recap, three ticks / the closing line on a flash |
| the call to action (one per cut) | the end card, held 4.4 s to the last frame: Parity, "Want to see how Parity finds the gaps?", the gold button with four pointing fingers, "Learn first, then decide.", the risk line |

**Credits:** one Leo request (the whole script with the three calls to action) and one short retake: in the first take "YES, and NO." was heard
as "yes and oh" (the n of "no" runs into "and"), so paragraph 3 was retaken as "YES, or NO." (`fix3`). No video credits (the picture is code).

## Build (episode 1)

WORK is a folder outside the repo with `voice-raw.json` and `voice-take.wav` (the take), `fix3.json` and `fix3.wav` (the retake), `snd/` (the
music `m_2143f.wav` and the effects). The takes and the music are kept privately in R2 (`prenet-media/parity-explainers/ep01/`).

1. `python3 ep01/script.py tts` prints the text for the voice request (IPA for Kalshi and Parity).
2. `python3 ep01/gen_tl.py WORK mtg|neutral`: the timeline (cues on words, captions). Every word in full: each paragraph is cut where
   the take really goes quiet, never on HeyGen's end time.
3. `python3 ep01/mix.py WORK VARIANT` (`STEMS=1` also writes the voice and the bed alone): -15 LUFS, true peak -1; Leo 14 to 18 dB above
   the music, which ducks under him and plays to the last frame.
4. `node ep01/render.js VARIANT test t1,t2 OUT` to look (it prints `window.QA()`: text that leaves the frame), then `range` for every frame
   (about 15 frames a second per worker; three workers), x264 CRF 19 with `mix-VARIANT.wav`.
5. QA: a transcription of the final mix against the script, word by word (faster-whisper medium.en; it hears Kalshi as "Cauchy" unless told
   the name), frames at every scene change (no two scenes at once), no dashes, the end card to the last frame.

## On MTG's Parity page (19 Dec 2026, MTG: "Put explainer 1 live on my Parity page")

A video on his page never sends the viewer to the page they are already on (MTG, the same day, about the Papi video). So the page has its own cut,
`VAR site` (`parity/media/parity-what-is-a-prediction-market-site-9x16.mp4`, 720p, and `-site-9x16-1080p.mp4`, 3:02): the same video, the header's
address pill hidden, and its own call to action, one more Leo request (`ctasite.wav`/`.json` in WORK, paragraph 22 in script.py): "Want to see how Parity
finds the gaps? Keep scrolling: it's all explained, step by step, right here on this page. And when you're ready, tap any gold Join button to register
and create your account." The end card: "Keep scrolling: it's all explained right here.", the gold Join Parity Now button with the four fingers,
"Register and create your account". The page opens it from the New To Prediction Markets? card at the top of section 01 (Watch This First) and from the
FAQ "What is a prediction market?" (`VIDEOS['predict']` in `parity/_build/build.py`, poster `parity/img/parity-predict-poster.webp`, frame 0).
Builders' copies play the neutral cut (`-story-` names in `standalone.py`; the 720p is `parity-what-is-a-prediction-market-9x16-720p.mp4`).
Socials keep the mtg cut with the address.

## Series rules MTG added on episode 2 (19 Dec 2026)

MTG on the first episode 2: "You quickly ran out of analogies ... the rain and the Cape Town analogy ... We want to have something different on each
and every single video ... Papi is not live, like he's just a picture. I want to see him move ... act ... dance ... Remember Leo and Tandy, how they
were interacting? Give Papi a real life ... the background music was boring ... stick with the background music you used in the previous video ...
Let's be consistent ... It doesn't have any strong hooks." So, for every next episode:

- **Fresh pictures every episode, never a repeat.** Used so far, never again: episode 1, the weather forecast and "Will it rain in Cape Town
  tomorrow?", 41c + 55c = 96c; episode 2, the rocket and the Moon, the dollar torn in two, mangoes in two towns, two doors and both keys, an empty
  seat on a busy bus, 37c + 58c = 95c; episode 3, concert tickets, phone messages, stadiums to a city, a chef tasting the dish, early-bird pricing;
  episode 4, the network of lights (you, 10, 100, 1,000), the skyline of builders, the candle lighting ten, the $100 line, recruiting struck for
  teaching, the night clock at 2:47 AM, the video call grid, event seats, footsteps followed, a phone going live, 60 people sorting, the salary bar
  that runs out before the month, the dream cloud, the road to where you want to be. No taxis (MTG's rule). Say where each picture stops ("except
  here, nothing has to travel").
- **Papi's reactions answer the exact words they sit on** (MTG, 19 Dec 2026, on episode 4: "everything that Papi does congruent with the script
  ... exactly when he says it ... let him dance when something ... is actually making him dance"): serious and pointing at a building on "builders
  build", a calculator on the big numbers, a chalkboard on "teach", his watch on "on time", a hand on his heart for the hard lines. Plan each
  reaction from its line first, then make the clip.
- **Papi points AT the call to action with his LEFT hand, close to the button** (MTG, 19 Dec 2026: "He must use his left hand because his left hand
  will be closer and points directly into the gold CTA button ... each and every single video that features Papi"): the `leftpoint` clip (key frame
  "his LEFT arm (the arm on the right side of the image) raised high ... toward the top right corner"), placed `{x: -182, y: 1082, s: 560}` so his
  fingertip sits just under the gold button, from the moment the button appears to the last frame (his two jabs, then the arm held out: loop 3.7 to
  5.0 s); hide the end card's left 👉 and put the lines under the button to his right (left 340). Look at the end card frame before rendering.
- **Papi acts every line he appears on** (MTG, the same evening: "He mustn't just show up for the sake of showing up ... He can't be sleeping while he
  is standing"): episode 4's night is his bed clip (asleep, the alarm rings on "can", the flip, the landing; `bed`, 6.54 s, eyes open at 2.42 s), then
  his laptop clip ("Wide awake. Time to build.", the clock at 2:48) for 3.3 s before the call to action; episode 3 got a gaze over a huge crowd
  (`visor`, arms wide on "city") and a chef tasting (`chef`). New clips live in the work folder `pv3/` (keys, clips, masks, pf).
- **MTG reviews a video for his page in its page cut** (MTG, 19 Dec 2026: "all the videos that I'm going to be putting live on my website mustn't
  have my mtgtribe.com/parity as a call to action"): send him the page cut ("Tap any gold Join button"), not the social cut with his address.
- **Papi is alive and talks with Leo** (the Leo and Thandi way, `mtg-studio/projects/bitcoin-wealth/videos/cartoon-01-the-missing-piece/PRODUCTION.md`):
  his own clips, never stickers. Leo narrates (voice only, so the neutral cut stays neutral); Papi is on screen and asks, reacts, dances.
- **The music is explainer 1's track, every episode:** HeyGen's `m_2143f.wav` ("calm, curious, upbeat explainer ambient with light electronic
  pulses"), looped on its beat grid as in `ep01/mix.py`.
- **A hook every few seconds:** a question Papi asks out loud, a "remember that, it's about to matter", a "so why isn't everybody doing it?".
- **How Leo says Parity: `<pron ipa="/ˈpærɪti/">Parity</pron>`, PAIR-ih-tee, the stress on the first part** (MTG, 19 Dec 2026, on Why Now: "I do
  not like the way that Parity is pronounced by Leo ... I want Leo to say this correctly. It's Parity. Fix that."). The older `/ˈpærɪtʰiː/` (used in
  episodes 1 and 2 and the game video, chosen because without IPA "slash Parity" was heard as "parody") drew the last part out (pari-TEE). Every new
  Leo request uses `/ˈpærɪti/`. A test of five spellings (one short request) is in the session notes: `/ˈpærɪti/` kept the first part strongest.

## Episode 2: How Parity Finds The Gap, with Leo and Papi (`ep02/`, 19 Dec 2026, the remake)

2:59 (mtg: every platform, TikTok too, under YouTube Shorts' 3:00), 2:57 (neutral), 3:01 (his page), 9:16. The first version ("One Question, Two
Prices", stickers, the bread and the rain) is in the history (commit 37a2fa6); MTG turned it down the same day.

| Leo (narrator) / Papi (on screen) | Picture |
|---|---|
| Same question. Same second. Two different prices. / Papi: "Wait... is that even allowed?" | SAME QUESTION. TWO PRICES., two phones (Platform A, B), the same rocket question, clocks ticking the same second, YES 37c vs YES 42c, the gold not-equal sign; Papi peeking at the bottom (frame 0 is the preview), then in his card |
| It is, Papi! It happens every day ... you'll spot it too. Let's go! | Papi dances, full body |
| Will a rocket land on the Moon this year? YES has a price, NO has a price ... right side $1.00, the other zero | the night sky, the rocket flies toward the Moon (stops short, a question mark: the picture never answers), YES and NO, then $1.00 and $0 |
| Picture one dollar, torn in two. YES is one half, NO the other. Together, one whole dollar. / Papi: "Two halves, one dollar. Got it!" | a dollar bill tears, YES and NO halves, back together, YES + NO = $1.00 |
| Remember that. It's about to matter. | the pinned rule; it stays as a small badge (top right) until the gap, where it flashes |
| every platform has its own crowd / mangoes in two towns, one packed (the price climbs), one quiet (it stays low) / Papi: "Same mango... two prices?" | four platforms with their own crowds; two market stalls with mangoes, a crowd, $1.00 climbing to $1.60, $0.90 |
| Exactly. Except here, nothing has to travel. One question, two screens. | the stalls become Platform A and B (YES 37c, YES 42c) |
| Platform A: YES 37c. Platform B: NO 58c. / Papi counts: "Thirty seven... plus fifty eight..." / 95c, for two halves that make one whole dollar / Papi: "Whoa! A five cent gap!" | the two boards, 37c + 58c = 95c, the bar (YES 37c, NO 58c, the 5c gap glowing), the badge flashes; Papi points at the gap |
| two doors, a dollar behind one ... both keys for 95c ... rocket lands or not, one side settles at $1.00 | two doors with question marks, two gold keys (YES 37c, NO 58c), each door opens on $1.00 in turn; Papi wiggles, delighted |
| In real life, it only works when both platforms settle by the same rules, and fees don't swallow the gap. | a calm card with two ticks |
| So why isn't everybody doing it? ... like an empty seat on a busy bus: blink, and it's taken. Thousands of questions. / Papi: "Too many! I can't watch them all!" | the thinking face, a bus with one glowing GAP seat, a blink, TAKEN!; a wall of prices flickering faster and faster |
| No person can. That's where Parity comes in ... three things, around the clock: Find, Filter, Execute (Parity's own words) | the wall freezes, Parity's mark; the three steps: a radar over the prices finds the two matching questions (Papi with his magnifying glass); the false gaps struck out (Papi shakes his head); both sides taken, the gap closes (Papi claps and pumps his fist) |
| So Parity doesn't need to know if the rocket lands ... two prices, and the gap. / Papi: "So nobody has to guess. Just watch the gap!" | the wobbling rocket and a question mark, three rows |
| Everybody sees the question. Now, you see the gap. / the call to action | the line on a flash, Papi with his popcorn; the end card with the four fingers, Papi waving and dancing to the last frame |

**TikTok-safe, every word (voice, screen, caption):** no betting words (bet, odds, wager, gamble), no earning, income or "pays" for money (a side
"settles at one dollar"), no platform names (Platform A to D), no returns or rates, no recruiting words. End card risk line: "Education only, not
financial advice. Arbitrage involves execution, liquidity and settlement risks."

### How Papi is made alive (reuse for every episode)

1. **Key frames** (`create_image`, nano-banana-2.1, 1:1, 1 credit each): Papi from waist up for his talking lines, on flat magenta (#FF00FF), from his
   seven poses of the first version (`raw-*.png`, full body, also used directly as key frames for his silent clips). Prompt: "Edit this image. Keep the
   character exactly identical ... Keep a flat, solid, pure magenta background ... New framing: a medium close up from the waist up ... Change ONLY his
   pose and expression". (A prompt with keys in his hand was refused by the image filter: no reason given.)
2. **Clips** (`image_to_video`, HeyGen Video 1, 1080p, 5 or 6 s, quality enhancement, about 7.5 credits each): a talking clip has his line in quotes
   ("speaks to the viewer right away, with clear, natural lip sync, in a bright, playful, cheeky young male cartoon voice ... saying: ..."), a silent
   one "He does not speak ... Audio: no voice and no dialogue". Every word came out right the first time. But the model sometimes changes the
   background (green, red, black, teal) or zooms in mid clip: 6 of 14 here.
3. **Cut out** (`papikey.py`): magenta clips by a magenta key (free); the others with HeyGen's background removal mask (`create_background_removal`,
   layers mask, a few credits each, handles teal on teal), then the soft edge cleaned. 800 px frames in WORK/pf, linked as `stage/papi-frames` (never
   in the repo).
4. **His voice:** each clip speaks in a random voice, so all seven lines go in one file (`voice/papi-slots.wav`, each clip's sound in its own slot,
   a second of silence between) and one `convert_speech` turns them into **"Papi (Parity mascot)"** `5a3a84cb8057485ba4e30845c663d43d` (designed with
   `design_voice`: playful, cheeky, bright young male cartoon voice). Timing stays within 0.1 s, so his lips still match. One line came back as "Get
   it!" for "Got it!": that line alone was converted again with another seed (`voice/proud-conv2.wav`), then right.
5. **On screen:** a talking clip plays in his card (gold rim, PAPI tag), its long pauses cut down to 0.22 s with a punch in at each cut (`PCUT`, `PKEEP`
   in gen_tl.py); a silent clip plays as his whole body in the scene (or in the card, for the two that zoom in). The scene squeezes up for the card and
   to the right for his whole body (left), so what he reacts to stays on screen. Never two Papis at once (gen_tl.py closes a card as his body arrives).
   His captions are teal. A cartoon boing each time he appears.

**Credits for episode 2 (the remake): 132** (1,020 before, 888 after): 7 key frames (7), 14 clips (about 105), 7 masks, one voice design, one Leo
request, two voice conversions. The first version's stickers and Leo take were not reused.

### Build (episode 2)

WORK (outside the repo; private copy in R2 `prenet-media/parity-explainers/ep02r/`): `voice-raw.json`, `voice-take.wav` (Leo), `clips/` (Papi's 14
clips), `masks/`, `key/` and `pf/` (cut out, 1080 and 800 px), `papi/<line>.wav` and `.json` (his lines in his voice, word times), `clips.json` (each
clip's length and where his speech starts and ends), `tempo.json` (`{"tempo": 1.06}`: Leo a touch faster, pitch kept, so MTG's cut stays under 3:00),
`snd/` (`m_2143f.wav`, explainer 1's music, and the effects with `s_boing.mp3`).

1. `python3 ep02/script.py tts` for Leo's request; `PAPI` holds Papi's lines, `SEQ` the order, `DROP` two short phrases left out for length
   ("Quick refresher." and Leo's "It isn't guessing.", which Papi says).
2. `python3 ep02/papikey.py clips/NAME.mp4 key/NAME [masks/NAME.mp4]`, then the 800 px copies in `pf/`.
3. `python3 ep02/gen_tl.py WORK mtg|neutral|site`, `python3 ep02/mix.py WORK VARIANT`, `node ep02/render.js VARIANT test|range ...` (three workers),
   x264 CRF 19. QA: the final mix against the script word by word (all 414 words, both voices), frames every 2 s, no empty moments, no two Papis.

## Episode 3: Why Now, the section video for 03 Why Now (`ep03/`, 19 Dec 2026)

MTG: "identify ... a section ... on my Parity page ... that is going to explain that section even much better through a video. Papi doesn't have to
speak, but he just needs to react on the most important parts ... the call to action must be relevant ... join Parity now ... because the person ...
will be on the Parity page already ... very educational, opens a bulb moment ... hooks from start to finish ... without being pushy". The first of the
section videos; each section video gets a card with a Watch button at the top of its section (the pop-up phone).

2:32, 9:16, one cut (`parity/media/parity-arbitrage-why-now-founder-ceo-jd-osorio-9x16.mp4`, renamed for search on 19 Dec 2026, was `parity-why-now-9x16.mp4` 720p and `-1080p.mp4`; poster `parity/img/parity-arbitrage-why-now-founder-ceo-jd-osorio-poster.webp`, frame 0; JD's face in the founder card since 19 Dec 2026, `ep03/stage/jd-face.webp`): it never
says MTG or an address ("tap any gold Join button, register, and create your account. Then fund it with a minimum of one thousand dollars"), so his
page and builders' copies play the same file. From Parity's presentation (the slides MTG sent on 19 Dec 2026, now in 03 Why Now): $27B to $79.5B a month
(the chart), what volume means (face value, not deposits, revenue or profits), 24 times the daily activity, 10 times the traders, more gaps to find,
Bernstein's $10 trillion forecast (a forecast, not a promise), JD Osorio and the story so far, pre-launch at $1,000 (expected to rise to between $5,000
and $10,000), the Panama Leaders Summit and the launch. Fresh pictures: concert tickets, phone messages, stadiums to a city, a chef tasting the dish,
early-bird pricing.

**Papi reacts, never speaks:** 13 reactions, his clips cut out (`ep02/papikey.py`, now with `--size`, `--largest` and `--nored`), five of them new
(mind blown, an impressed nod, checking his watch, a sunglasses dance for the Panama summit, pointing at the Join button), the rest reused from episode 2
(head shake, clap and fist pump, wiggle, magnifying glass, popcorn as the chef's tasting, dance, goodbye wave). Credits: 3 key frames, 5 clips, 2 masks,
one Leo request, then a second Leo request on 19 Dec 2026 for the corrected Parity (MTG; the take is `voice-take.wav`, the first one kept as
`v1/`). Build: `ep03/gen_tl.py WORK`, `ep03/mix.py WORK site`, `ep03/render.js`; QA: the mix against the script word by word, frames every
2.5 s, then the page's player and sideways checks.

## Parity said the new way in the older videos (19 Dec 2026, `reparity.py`)

MTG: "Yes, revoice them and publish" (explainers 1 and 2 and the game video, after the Why Now fix). Re-rendering would have changed every
cue, so only the sentences where Leo says Parity were replaced: one Leo request with each of those paragraphs, the same delivery tags,
`<pron ipa="/ˈpærɪti/">Parity</pron>`; a second request with three takes each of the two lines first heard as "parody" (the clearest
chosen). `reparity.py NEW_DIR OUT_DIR` cuts each old sentence from its first sound to where its last word really ends (HeyGen's delivery
tags are timed like words: they are skipped as neighbours), fits the new one to the exact length with Rubber Band (0.92 to 1.11),
matches its level and joins it in the silence (a 30 ms crossfade where the old take keeps sounding). Then each cut's own `mix.py` on a
copy of its work folder, and ffmpeg puts the new soundtrack into every published file with the picture copied (in sync to the
millisecond). Checked: every changed passage transcribed in the final mixes. Note: a quickly spoken "slash Parity" in an address
line flips between "parity" and "parody" in the transcriber whatever the take; it is the approved pronunciation and the address is on screen.

## Episode 4: The Compensation Plan, for the builders (`ep04/`, 19 Dec 2026)

MTG: "This one is for the builders ... the leaders ... someone who doesn't settle for just okay ... let's say someone has a team of 10 direct
referrals, and each one ... is earning $100 a day on average ... 9% ... level 2 ... 4% ... level 3 ... 2% ... put everything together ... and also the
number of the people ... each one teach one ... we learn best when we teach others ... make it hard to go to bed after watching it."

Three cuts, 9:16: MTG's (2:50, his address, every platform except TikTok: pay-plan words), neutral (2:48, "Ask the person who shared this video
to help you start"), his page (2:51, "Tap any gold Join button, register, and fund your account with at least one thousand dollars").
Files: `parity/media/parity-arbitrage-compensation-plan{-mtg,}-9x16*.mp4` and the page cut `parity-arbitrage-compensation-plan-explained-9x16*.mp4`.

**The math, on screen as it is said** (MTG's example at Parity's own $100 example number, the same for every person): level 1, 10 people x $100 =
$1,000 of daily income x 9% = $90 a day; level 2, 100 x $100 = $10,000 x 4% = $400; level 3, 1,000 x $100 = $100,000 x 2% = $2,000; together
$2,490 a day from a team of 1,110, and you introduced 10. The turn: the smallest percentage gives the biggest number, because that is where the
people are, so the work is teaching ("Each one, teach ten. Then teach them to teach. Because we learn best, when we teach others.").
**Honest, never a promise:** EXAMPLE ONLY, NOT A PROMISE on screen from the example to the honest line; Leo says "Parity's own number", "Real
income goes up and down", "This is an example, not a promise: real teams grow at their own pace, and daily income varies"; the rules (from daily
earnings, never deposits; commissions need a $1,000 trading balance); no monthly or yearly totals; no Parity rates or returns.

**Fresh pictures:** the team as a network of lights (you, 10 gold, 100 teal, 1,000 white, drawn in code, `#team`), a skyline of builders, the plan
with bars sized 9/4/2, a $100 line that goes up and down, a candle lighting ten candles, "recruiting" struck through for "teaching", go fast
alone or far together, the night clock at 2:47 AM ("Sleep on that. If you can.").
**Papi reacts, never speaks:** two new clips (Papi sweating at a giant gold calculator; Papi teaching at a chalkboard, its circles a tree of dots),
both in his card (they zoom in), and ten from episodes 2 and 3. A third new picture, Papi awake in bed, was refused by the image service's
content filter: the night scene is drawn in code with his watch clip instead.
Credits: 2 key frames, 2 clips (about 17), one Leo request. Build: `ep04/gen_tl.py WORK VARIANT`, `ep04/mix.py WORK VARIANT`, `ep04/render.js`
(`?v=VARIANT`); WORK `pe04` (voice-raw.json, voice-take.wav, clips.json, pf/ with the new clips cut out by `ep02/papikey.py` and links to
episode 3's, snd/).

### Episode 4, version 2: the leadership chapter (19 Dec 2026)

MTG on version 1: "That's a powerful video ... let's also just teach them some few leadership skills ... attend as many Zoom calls, presentations with
your team ... invite your team ... live events ... do not go alone ... support each other ... attend the trainings ... always on time ... lead by an
example ... go live on TikTok, explain about Parity Arbitrage ... Some will join you, some will not ... some will join you and build with you ... 10
strong leaders ... sick and tired of being sick and tired ... hungry for the next level ... touch on all those sensitive and personal challenges ... in a
motivational way ... Puppy ... congruent with the script ... exactly when he says it ... If it has to be 5 minutes long, so be it ... We are not deleting
or removing or changing what's already good."

Version 1 is kept whole (its take, pictures and reactions); the chapter goes between the proverb and the honest line. 4:39 (his cut), 4:37
(neutral), 4:40 (his page). `LEAD` and `SEQ` in script.py; the chapter is a second Leo request (`voice-take2.wav`, `voice-raw2.json`, brought to
the first take's level in mix.py). Scenes O0 to O10, drawn in code: "What does it take to lead?" (a title and a big speech struck through, small
things every day); a habit strip (Show up, Go together, Support, Example, Go live); a video call whose tiles fill as you invite your team; event seats
filling around yours; the little things ticked; your footsteps, then theirs in the same steps; a phone going live with the questions people ask;
60 people sorting into won't, do nothing, do something and build with you, the 10 gold ones stepping forward as your 10 strong partners; who
they are (sick and tired of being sick and tired, hungry for the next level, their family's financial story; the salary that runs out with 12 days
of the month left; their children; their parents; a dream carried 10, 20 years); 100 people struck through for "you need 10", the network turning
as it runs with you; a road from where you are to where you want to be ("Here it is.").

**Papi, on the words (MTG's rule from this round, for every episode):** each reaction answers the exact words it sits on; he dances only when the
words call for it. Changed from version 1: the sunglasses dance on "builders" is now Papi in a hard hat, serious, pointing at a building under
construction (`build`, also on "builders build"); the wiggle on "strangers" is a wave hello (`wave`, the first 2.3 s of `bye`, at the side);
the night is a yawn that snaps wide awake (`yawn`), and his watch moved to "Always be on time". New: straightening his blazer ("what does it
take to lead?", `lapels`), waving at his laptop on a call (`zoomcall`), "come with me" (`beckon`), thumbs at himself then sleeves rolled up
("lead by example", `example`, in his card), filming himself live (`golive`, card), a shrug ("some won't"), a thumbs up ("build with you"),
flexing ("strong partners"), hand on heart for the hard lines (`heart`: its clip cuts to a close up of his hand at 2.1 s, so stage.js plays the first part
back and forth, `LOOPR`), jogging ("running with you"), pointing ahead ("here it is", `pointup`, at the side).
Credits: 11 key frames (11), 11 clips (about 83), 4 background masks (shrug, yawn and example changed colour; flex left a haze; the leader clip
came with black side bars and was cropped before its magenta key), one Leo request: 105 credits (818 before, 713 after).

## Episode 5: This Is Not Crypto Trading, for the socials (`ep05/`, 19 Dec 2026)

MTG: "Let's cook the next explainer video for the socials, which means the CTA must be a full mtgtribe.com/parity URL because it doesn't go to
Parity, but drives traffic to the mtgtribe.com/parity page." So his cut says and shows mtgtribe.com/parity (the address pill in the header, the gold
button, "Go to MTG tribe dot com slash Parity. It's all explained, step by step. Learn first, then decide."). The page's own section 02 The Difference
in pictures (`VS_NO`, `VS_YES`, the FAQ "Is Parity crypto trading?"), so it is congruent with the page it sends people to.

2:48 (mtg, every platform: no pay-plan words), 2:46 (neutral: "Ask the person who shared this video to show you, step by step"), 9:16. A page cut
(`site`, "Keep scrolling ... tap any gold Join button") is in the same Leo take: **live in 02 The Difference since 19 Dec 2026** (see "On his page" below).

| Leo (narrator) / Papi | Picture |
|---|---|
| Papi: "Wait... isn't this just crypto trading?" / Short answer, Papi: no. ... you can't unsee it. | IS PARITY JUST CRYPTO TRADING? with the crystal ball VS the measuring tape and Papi peeking (frame 0 is the preview); his card; the "?" goes as a red NO. lands |
| Picture two tools ... One guesses. One measures. Guess which one Parity uses. | the ball (GUESSES) and the tape running out (MEASURES), "Which one does Parity use?" |
| Crypto trading is the crystal ball. Will the price go up, or down? You buy, and hope ... | a price line wobbling inside a big crystal ball, UP? and DOWN?; Papi squints into his own crystal ball |
| one bad headline, and your position is underwater | a red BREAKING banner, the line plunges, the water rises inside the ball, UNDERWATER |
| glued to the screen. Charts at breakfast. News at midnight. Hype in every group chat. | three tiles (coffee and a chart, the moon, the group chat); Papi bites his nails at his phone |
| emotions take the wheel. Fear sells low. Greed buys high. | the fear and greed dial, SELLS LOW, BUYS HIGH; Papi's facepalm (card) |
| put the crystal ball down, and pick up the measuring tape | the ball sinks, greyed, struck out; the tape snaps out |
| will the new bridge open this year? Two sides, YES, or NO ... settles at one dollar | the question card, an unfinished bridge with a "?" in its gap, YES or NO |
| Platform A sells YES for 44c. Platform B sells NO for 53c. Together: 97c, for one dollar at the end. / a three cent gap. Nobody guessed. It was measured. | two boards, 44c + 53c = 97c, the bar to $1.00 with the gap glowing, the tape's blade over it, 3c GAP; Papi reads his tape measure, a firm nod |
| Bridge opens or not, one side settles at a dollar. Maths, not opinion. | OPENS: YES and DOESN'T: NO, both settle at $1.00, $1.00 EITHER WAY, MATHS, NOT OPINION.; Papi winks, thumbs up |
| gaps like that can close in milliseconds. By the time you unlock your phone, it's gone. | the stopwatch racing in thousandths, the 3c gap bar shrinking to CLOSED, a phone unlocking too late, GONE.; Papi checks his watch |
| technology that watches prices around the clock, while you live your life | the 24/7 dial (sun and moon going round, a sweep, Parity's mark); Papi in his hammock |
| every gap goes through a checklist, like a pilot before take off. Trading costs? Checked. ... One box fails? No go. | the runway and the plane, the pre-flight clipboard ticked on each "Checked", one box turns red, NO GO; Papi the pilot ticks his clipboard, then wags his finger |
| side by side | the page's own two columns (Crypto Trading x4, Prediction Market Arbitrage x4) |
| Or, as Parity puts it: we're not trying to predict the future ... | Parity's quote, its words lighting up as they are said |
| Nothing is guaranteed, and every method has its risks. But now you know: this isn't crypto trading. | THIS ISN'T CRYPTO TRADING.; Papi claps and pumps his fist (card) |
| Papi: "So which one were you using? The crystal ball, or the tape?" / Tell us in the comments, and send this to a friend ... | the two answers as a poll, the comments and share chips |
| the call to action | the end card: "Not crypto trading. See the full picture.", the gold button with three fingers and Papi's LEFT hand pointing at it, "Learn first, then decide.", the risk line, held to the last frame |

**TikTok-safe, every word:** no earning, income, profit or returns, no betting words, no platform names (Platform A and B), no recruiting or pay-plan
words. **Fresh pictures:** the crystal ball and the measuring tape, the sinking chart, breakfast, midnight and the group chat, the fear and greed dial,
the new bridge, 44c + 53c = 97c and its 3c gap, the stopwatch and the phone, the 24/7 dial, the pilot's checklist.
**Papi:** two talking lines (his card; the clips spoke them, one `convert_speech` turned both into "Papi (Parity mascot)"), eight new silent clips
(crystal ball, glued to his phone, facepalm, tape measure, hammock, pilot with clipboard, finger wag; plus the two talking clips) and four reused
(nod, watch, execute, leftpoint). The pilot's first take zoomed into the clipboard (no face): made again with "wide full body ... no zoom"; the pilot,
hammock and finger wag clips changed their background and were cut out with HeyGen masks. One key frame ("oh no", hands on his head) was refused by the
image filter: not needed, the headline scene carries that moment on its own.
Credits: 96 (664 before, 568 after): 11 key frames, 11 clips, 3 masks, one Leo request, one voice conversion.
Build: `ep05/gen_tl.py WORK VARIANT`, `ep05/mix.py WORK VARIANT`, `ep05/render.js` (WORK `pe05`: voice-raw.json, voice-take.wav, papi/, clips.json, pf/
with the new clips cut out by `ep02/papikey.py` and links to episodes 3 and 4's, snd/ with `s_zip.mp3` and `s_splash.mp3` added).

### Episode 5 on his page (19 Dec 2026, MTG: "make a version with the CTA of a video that goes to my website, just the CTA part ... Put it live")

2:45, `VAR site`, no new credits. Papi's closing question stays ("So which one were you using? The crystal ball, or the tape?": a thought to take along,
the poll on screen), the comments line goes, then Leo's page ending from the same take. The end card: "Not crypto trading. See the full picture.", "Keep
scrolling: it's all explained right here.", and while Leo says "it's all explained, step by step, right here on this page" the page's own sections
(01 How Parity Finds The Gap to 07 Quick Answers, 02 in gold) scroll past in a panel with a bouncing arrow; then the gold Join Parity Now button with the
fingers and Papi's left hand, "Register and create your account", "Learn first, then decide.", the risk line. Files `parity/media/is-parity-arbitrage-crypto-trading-9x16.mp4`
(720p) and `-1080p.mp4`, poster frame 0. On the page: the card at the top of #diff, the FAQ "Is Parity crypto trading?" and its own page
/parity/videos/is-parity-arbitrage-crypto-trading/ (`VIDEOS['diff']` in build.py, `SLUG`, `ORDER`, `PAGES`, `ART` in watch.py, covers by `tools/parity/covers.py watch diff hub`).

## Episode 6: Your First Week With Parity, for the socials (`ep06/`, 20 Dec 2026)

MTG: "Cook the next Parity explainer for the socials." The page's 04 Start In 3 Simple Steps, The Terms, Up Front and 05 Timing Is Everything as one
week, in the order a new member lives it: the invitation, a second lock (2FA), funds, the proof of payment, then posted, trades, results, the 7 PM cutoff,
compounding, withdrawals and the 90-day hold. Every fact is the page's own (`TERMS`, `TIMING`, `PROOF_*`, `MIN`, `RISE` in `parity/_build/build.py`):
free account, USDT or USDC on ERC20 or BEP20 with no deposit fee, $1,000 to start (expected to rise to $5,000 to $10,000), Parity's Funds form with
its exact labels, posted, trades the day after, results the day after that, 7 PM Panama time, withdrawals in up to 48 hours with a 1% fee, a 90-day
hold with an extra 5% early. Never a rate, a return or an income line.

2:52 (mtg: "Go to MTG tribe dot com slash Parity. Every step is there, with videos to help. Learn first, then decide."), 2:51
(neutral: "Ask the person who shared this video for your invitation. They'll walk you through every step."), 9:16. A page cut (`site`, "Every step is
right here on this page ... tap any gold Join button") is in the same Leo take, not rendered yet. **Not for TikTok** (the rule of 20 Dec 2026).

| Leo (narrator) / Papi | Picture |
|---|---|
| Papi: "Okay, I'm in! So... what happens next?" / Great question, Papi. Let's walk through your first week with Parity, step by step. No surprises. | PARITY, DAY BY DAY, YOUR FIRST WEEK, the seven stops of the week (Invitation to Results) and Papi peeking (frame 0 is the preview); his card; the week fills up on "week", "Step by step. No surprises." |
| Step one: your invitation ... personal invitation only. Tap the link ... It's free: no joining fee, no monthly fee. | the YOU'RE INVITED card with its wax seal, BY INVITATION ONLY, "Tap their link, create your account", FREE, the two fee lines; Papi opens his invitation |
| Step two: a second lock. Turn on two-factor authentication, with Google Authenticator. Parity needs it before any withdrawal. | a door with its key lock, then a 2FA code pad mounted beside it, the code typed digit by digit, glowing green; Papi types his code on his phone |
| Step three: add funds. ... tap Funds, and send USDT or USDC ... E R C 20, or B E P 20. No deposit fee. ... one thousand dollars ... five and ten thousand. | the Funds tab tapped (the unknown tabs are grey bars), the two coins turning, "1 USDT is worth about $1", ERC20, BEP20, No deposit fee, $1,000 TO START, the rise pill |
| Then, the step people forget: your proof of payment. ... amount ... transaction hash ... Submit payment for verification. Keep that receipt, and never pay twice ... | Parity's Funds form (Amount sent / to send, Transaction hash, Submit payment for verification) filled in as it is said, the button pressed and green, the two notes; Papi reads his long receipt |
| Papi: "Wait... so when does my deposit start trading?" | WHEN DOES IT START TRADING?; his card |
| Think of it like a parcel: dispatched, in transit, delivered. Parity has three stages too: posted, trades, and results. | a parcel tracker lighting stop by stop, Parity's three words appearing under the courier's; Papi the courier delivers his parcel |
| Your deposit is posted ... trades the day after ... results ... the day after that. | DAY 1, DAY 2, DAY 3 cards lighting as they are said, "3 stages, one day apart" |
| a daily cutoff: seven PM, Panama time. Before seven ... same day. After seven, usually the next day. | THE DAILY CUTOFF, "Like a courier's same-day cutoff", the clock running to 7, 7 PM · PANAMA TIME, the green and amber lanes; Papi checks his watch |
| Sent on Monday afternoon? Posted Monday. Trading Tuesday. Results on Wednesday. | a Mon to Thu strip, the chips landing on each day |
| any profits that are posted are added back automatically, to trade the next day. | a loop closing round ADDED BACK AUTOMATICALLY, "To trade the next day" |
| Withdrawals ... up to forty eight hours, with a one percent fee. | TAKING FUNDS OUT, the hourglass running, UP TO 48 HOURS, 1% withdrawal fee |
| Each deposit has a ninety day hold ... earlier ... an extra five percent. After ninety days, no early charge. | A 90 DAY HOLD: 90 cells filling gold, turning amber on "earlier", then all 90 green, the lock opens, the two lanes; Papi crosses off the days at his easel |
| Clear rules, up front. | the stamp; Papi winks, thumbs up |
| So, your first week: invitation, second lock, funds, proof. Then posted, trades, results. Seven stops, and no surprises. | a metro line, each station lighting on its word, NO SURPRISES |
| Nothing is guaranteed, and results go up and down. But now you know exactly how it works. | the line drawn up and down, NOW YOU KNOW, EXACTLY HOW IT WORKS.; Papi claps and pumps his fist (card) |
| the call to action | the end card: "Ready for day one?", the gold button with three fingers and Papi's LEFT hand pointing at it, the lines under it, the risk line, held to the last frame |

Leo skipped "Taking funds out?" in the take (HeyGen gave those three words 0.3 s): `DROPHEAD` in gen_tl.py starts that paragraph at "Withdrawals", and
the title TAKING FUNDS OUT carries the question. The take splits "two-factor" in two: the loader joins split words.
**Fresh pictures:** the seven stops, the invitation and its seal, the door and the second lock, the two coins, the form, the parcel tracker, the
three day cards, the 7 PM clock, the Monday strip, the loop, the hourglass, the 90 cells, the metro line.
**Papi:** two talking lines (one `convert_speech` for both), five new silent clips (envelope, phone code, receipt, parcel, calendar at his easel;
the envelope and phone code clips changed their background and were cut out with HeyGen masks; the envelope cuts to a close up after 3.4 s, so it
loops 2.5 to 3.3 s), four reused (watch, nod, execute, leftpoint).
Credits: 69 (568 before, 499 after): 7 key frames, 7 clips, 2 masks, one Leo request, one voice conversion.
Build: `ep06/gen_tl.py WORK VARIANT`, `ep06/mix.py WORK VARIANT`, `ep06/render.js` (WORK `pe06`).

### Episode 6 for his page (20 Dec 2026, MTG: "create the version that goes onto my website with the normal call to action as the other videos that are already on the page ... the only thing that needs to change ... is the call to action")

`VAR site`, no new credits, the same picture to the call to action. No address pill. The end card: "Ready for day one?", "Every step is right here on this
page.", and while Leo says it the page's own sections (01 to 07, 04 Start In 3 Simple Steps and 05 Timing Is Everything in gold) scroll past with a
bouncing arrow; then the gold Join Parity Now button with the fingers and Papi's left hand, "Register and create your account", "Learn first, then decide.",
the risk line. Leo: "Ready for day one? Every step is right here on this page, with videos to help. When you're ready, tap any gold Join button to register
and create your account." **Live in 04 Get Started since 20 Dec 2026** (MTG: "Put it live on my Parity page"): 2:52 (172.5 s), files
`parity/media/how-to-start-parity-arbitrage-first-week-9x16.mp4` (720p) and `-1080p.mp4`, poster frame 0; the card at the top of #start, the FAQ "When will my
deposit show, and when does it start trading?" and its own page /parity/videos/how-to-start-parity-arbitrage/ (`VIDEOS['week']` in build.py, `SLUG`,
`ORDER`, `PAGES`, `ART` in watch.py, covers by `tools/parity/covers.py watch week hub`).

## Promo 1: Spot The Difference (`promo01/`, 22 Dec 2026, MTG: "Cook a short, punchy, educational, sales, promo video")

76 s, 9:16 (and 4:5, 1080 x 1350, for his WhatsApp status), for the socials, never TikTok: his cut, ending on mtgtribe.com/parity. Leo narrates (one
request, his three calls to action in the same take: his, neutral, page), Papi has three lines in his own voice. Not on any page.

The whole idea is a game: two living cinemas with the same queue and the same question on the marquee (will this movie break the record?), and only the
price is different. 3, 2, 1, Papi finds it, and that difference is the gap Parity looks for: YES 46c on Platform A, NO 52c on Platform B, together 98c; the
record breaks (fireworks) or it does not (an usher, a cat): one side settles at $1.00. "Two cents? That's it?" Then a wall of thousands of questions, day and
night, where gaps light up and snap shut (Papi jumps, claps, opens his hands: nothing), Find, Check, Act fast, the reel of the page's own videos, the golden
ticket (pre-launch, by personal invitation, $1,000 to start today), an owl with a book (learn first, then decide), "Okay, I'm in!", the end card.

- **Used pictures, never again:** spot the difference, the cinema premiere and its marquee, the usher and his cat, the wall of question tiles, the crossed out
  dice, the film reel, the ADMIT ONE ticket, the owl, 46c + 52c = 98c. Never write "98c in, $1.00 back": it reads like a promised return.
- **Never speed Leo up, never tag every line `[excited]`** (MTG, 22 Dec 2026, on the first take: "It's no longer the same Leo that I know. It just sounds
  awkward. Fix that."). That take had HeyGen's `speed` 1.08, a further 1.15 stretch, almost only `[excited]` and pauses cut to 0.2 s, to fit 60 seconds: his
  pitch rose to 128 Hz against 107 to 113 in episodes 5 and 6. The second take: no `speed`, no stretch, `[deep voice]`, `[warm]` and `[serious]`, his natural
  pauses (trimmed only above 0.46 s): 109 Hz. If a video runs long, cut words, never his speed. Measure the take's median pitch against ep05 and ep06 first.
- Each paragraph is cut where the sound truly stops (140 ms of silence), which can be up to 0.9 s after HeyGen's end time.
- Build: `promo01/gen_tl.py WORK mtg`, `mix.py WORK mtg`, `render.js mtg range FROM TO OUT` (`WIDE=1` for the 4:5 cut), `posting/thumbs.py WORK`. WORK is `pp01`
  (private copy in R2 `prenet-media/parity-explainers/promo01/`): `clips/` (cinema, record, norecord, found, twocents, catch), `pf/`, `fr/`, the takes.
- Posting pack: `promo01/posting/` (Pinterest, Facebook, Telegram, Instagram, YouTube, X, WhatsApp status text).

Credits: 58 (431 before, 373 after: 57 for the first version, 1 for the second Leo take). The second take is in `take2/` in the private copy.
