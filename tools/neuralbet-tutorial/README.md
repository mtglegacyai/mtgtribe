# How To Deposit And Withdraw On Neural Bet, the tutorial in MTG's voice (27 Dec 2026)

MTG, on Neural Bet's own tutorial (3:58): "create a proper, proper, step by step tutorial video based on this one ... much better and much
clearer ... use a clear voice, a male voice." So: 4:08, 9:16, 30 fps, MTG Master Voice V3 (one request, 1 HeyGen credit; the greeting and the
ending are banked lines from `tools/parity-proof`), in the look of mtgtribe.com/neuralbet.

- **What it teaches:** a train (the address is the station, the network is the line), then Deposit in 9 steps (open the dashboard, turn
  Auto-deposit grey, Receive, copy, paste and compare, same network, small test, follow it, lend it from $100), it is a loan, paying by card in
  one line ($200, 3%, 30 days), Withdraw in 5 steps (ask, amount from $5 and approval, it lands, copy the exchange address, send it home), 3 habits, recap, his
  signature ending and mtgtribe.com/neuralbet.
- **Every fact comes from `neuralbet/_build/neural.py`.** No earnings, no rates, no join or referral words, no logo. When a number changes
  there, change `script.py` and record the changed lines again.
- **The phone is drawn in code** (`SCREENS` in `stage/nb.js`) after the app as its own walkthrough shows it, each screen marked "Sample Screen"; every address, hash,
  QR code and balance is invented. When the app changes, change the screen there: the voice stays.

## Files

| File | What it does |
|---|---|
| `script.py` | the words; `python3 script.py OUT.txt` writes the text for the voice request |
| `timeline.py`, `make_data.py`, `place_voice.py` | times of every paragraph and word, the stage's data, the voice placed on them |
| `stage/stage.html`, `stage/nb.js` | the film: scenes, phone screens, taps (`TAPS`), rings (`RINGS`), notes, captions, sounds, all placed on spoken words |
| `render.js`, `mix.py` | frames and sound (from `tools/parity-deposit`; mix.py needs numpy and scipy) |
| `covers.js` | the tall cover on the pages and in the pop-up phone (the middle clear for the play button), and the wide one for the search data |

## Build it again (B = a work folder with new.wav, proof.wav, new_voice.json, theme.mp3)

```bash
python3 timeline.py real $B/tl.json $B/new_voice.json && python3 make_data.py $B/tl.json stage/data.js && python3 place_voice.py $B/tl.json $B/new.wav $B/proof.wav $B/voice.wav
```

```bash
for p in 0:1867 1867:3734 3734:5601 5601:7466; do FRAMES=$p node render.js stage $B/frames 1 & done; wait
```

```bash
python3 mix.py $B/tl.json $B/frames/sfx.json $B/theme.mp3 $B/mix.wav $B/voice.wav && ffmpeg -y -i $B/mix.wav -af "aresample=192000,alimiter=limit=0.776:attack=1:release=40:level=disabled,aresample=48000" $B/mix_lim.wav
```

Then x264: 1080p at crf 20, 720p at crf 26 (13.9 MB), the light cut 480p, 24 fps, mono, about 200 kbps with its sound 3.2 dB lower (the mono mix peaks higher).
A quick look first: `node render.js stage OUT 4 41.3,51,83.6` (stills) or `node render.js stage OUT 4 0.5 248 1` (one every second).

The voice take (V3) is HeyGen library item 830c561b-2cf3-42e3-a2e3-17c5527aba43.

The voice (`new.flac`), its word times (`new_voice.json`) and the 1080p film are also kept privately on R2: `prenet-media/neuralbet-tutorial/`.

**27 Dec 2026, later the same day:** the end card says "WhatsApp MTG: +27 72 171 4626" in place of the group's address (MTG: "I want them to connect with me directly"). Only the last seconds were
rendered again (frames 7250 to 7465, from the last keyframe before the end card) and joined to the untouched rest without encoding it again, so voice, music and picture before it are byte for byte the same.
