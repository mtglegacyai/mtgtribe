# Parity explainers in Leo's voice (MTG, 19 Dec 2026)

MTG: "the first parity explainer video, just an educational video that explains, just the basics about prediction market. What is prediction
market? How does it work? Examples of prediction market, companies, systems, platforms ... and then tie it all back to parity with a strong
call to action for people to learn more on mtgtribe.com/parity ... compelling ... very educational ... a compelling call to action without
being pushy or salesy ... the same Leo voice ... do not use my theme music. Do not use my voice."

So every Parity explainer: HeyGen **Leo deep (MTG mascot lion)** `4ec6a65bf38040b680767204ad759374` (no pitch shift, delivery tags, word
timestamps), never MTG Master Voice V3, never his theme song, name, signature, photo or socials in the voice. Music from HeyGen's catalog.
Two cuts from one take: **mtg** (his address, mtgtribe.com/parity, said and on the button, a small address pill in the header; for every
platform, TikTok included) and **neutral** (builders' copies: "Ask the person who shared this video to show you, step by step").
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
