# PRENET promo 3: "What Does Prelaunch Actually Mean?" (18 Dec 2026)

MTG: "Let's [cook] another educational promo video right now." Built on promo 1 (`../ep07`): same header, gold circle, captions, addresses,
mix; Avatar 6 Turbo (the default engine, look 31b9, 1:1, 1080p, no motion prompt: the lip sync MTG called perfect; measured on b/p/m closures
71 ms early, Promo 1 36 ms early, the same range). The picture: a concert, the gates open hours before the music; the early ones get the front
rows. PRENET's own numbers from its poster of 18 Dec 2026: 140,000+ members in 27 days, 233 countries and territories, still in prelaunch.

**Three sizes** (stage `?L=`): `v` 1080 x 1920 (TikTok, Reels, Shorts), **`f` 1080 x 1350 (WhatsApp status, feed: MTG, 18 Dec 2026, the 9:16
"doesn't display in full on my WhatsApp status")**, `h` 1920 x 1080 (YouTube). The `f` layout: circle 460 px at the top, captions under it,
the graphics box scaled 0.98 below (`.f` rules in stage.html, `L === 'f'` in its layout code and in render.js).

Build: one V3 request (`script.py`), the avatar from the same audio URL, `bash frames.sh avatar.mp4 $B/stage/av`, `python3 gen_tl.py
$B/voice.json $B/stage <frames>`, `python3 mix.py $B`, then `BUILD=$B node render.js v|f|h range A B $B/<dir>` and x264 CRF 18 with mix.wav.
