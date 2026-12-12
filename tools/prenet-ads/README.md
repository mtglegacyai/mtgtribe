# PRENET ads (MTG, 9 Dec 2026)

MTG: "a 15 to 30 seconds long video ... optimized for conversions when it is run as an ad ... the strongest hook ... drives traffic to
mtgtribe.com/prenet ... at least 1,000 people registered directly under me by 31st of January 2027 ... make sure that Facebook is going to approve it."
Small budget (MTG: "I don't have a lot to spend on ads"): test 2 or 3 ads at $2 to $3 a day for 3 to 4 days, keep the cheapest per lead, scale it
about 20% every 2 or 3 days. Every ad links to mtgtribe.com/prenet with utm_source=meta and its own utm_content, so the Leads Sheet shows the winner.

## Rules for every ad
- The shorts engine (tools/prenet-shorts), re-laid for Meta: every key element inside the Reels safe zone (y 270 to 1250 on 1080 x 1920) and the
  Feed's 4:5 crop (y 285 to 1635). The address under the safe zone from the first frame, in the 4:5 crop.
- Meta-safe: no income or money words, no pay-plan names, nothing about the viewer's personal situation (finances, job, health), no fake
  urgency (only true facts: thousands join every day). script.py stops on the banned words.
- **No 60-second limit (MTG, 12 Dec 2026: "don't cut anything. The video is perfect as it. Remove the 60 seconds limit, my videos can be as
  long as 3 minutes if need be.")** An approved video runs as an ad in full, never shortened. Up to 3 minutes. Over 60 seconds the full
  51-second theme plays under the ending (the shorts' mix.py); 60 seconds or less only its last line (ad01's mix.py). Two files: 9:16 and a 4:5
  version that keeps the whole 9:16 picture (scaled into 1350 px, blurred sides), never a crop that hides the header or the graphics.

## Ads
1. **ad01 "You're Still Early"** (9 Dec 2026, 29 s): hook "You're still early. But not for long.", 115,000+ claimed a free place, thousands
   more every day, community first and projects later (like AI tools), everyone who joins after you lines up behind you, free and 20 seconds,
   claim your free place at mtgtribe.com/prenet. One V3 request and one avatar render.
2. **Ad 2 = PRENET Short 3 "Late Again?" in full** (12 Dec 2026, 1:34, approved by MTG): `PRENET-Short-3-Late-Again-4x5.mp4` and the 9:16,
   utm_content=late_again. Run it next to Ad 1 at the same small budget; the Leads Sheet shows which brings leads for less.
