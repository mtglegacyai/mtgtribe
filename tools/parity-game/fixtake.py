"""Fix words the voice take itself swallowed: python3 tools/parity-game/fixtake.py WORK
MTG, 18 Dec 2026: "every word ... must be pronounced in full ... to the last letter". In the v2 take, "contracts settle" has one short
"s" (0.14 s) for both words, so it is heard as "contract settle". Here that "s" is lengthened into the double "s" a person says between
the two words: a piece of the same "s" is copied in, with smooth crossfades. No new voice request, no credits.

Keeps the untouched take as WORK/voice-take.wav and voice-take.json (made once), writes WORK/voice.wav and voice.json with the patch,
every word timing after a patch shifted by its length. Run before timeline.py and mix.py. Check with a transcription afterwards."""
import json, os, shutil, sys
import numpy as np, soundfile as sf

W = os.path.abspath(sys.argv[1])
PATCHES = [  # (where to insert, in take seconds; the piece to copy from; its length): inside the "s" of "contracts settle"
    (59.03, 58.985, 0.10),
]
if os.path.exists(os.path.join(W, 'patches.json')):   # another take (Leo's, 18 Dec 2026) names its own places: [[at, from, length], ...]
    PATCHES = [tuple(p) for p in json.load(open(os.path.join(W, 'patches.json')))]
FADE = 0.015

wav, js = os.path.join(W, 'voice.wav'), os.path.join(W, 'voice.json')
owav, ojs = os.path.join(W, 'voice-take.wav'), os.path.join(W, 'voice-take.json')
if not os.path.exists(owav): shutil.copy(wav, owav); shutil.copy(js, ojs)
x, sr = sf.read(owav, always_2d=True)
words = json.load(open(ojs))

for at, frm, ln in sorted(PATCHES, reverse=True):          # last patch first, so earlier positions stay valid
    i, a, n, f = int(at * sr), int(frm * sr), int(ln * sr), int(FADE * sr)
    piece = x[a:a + n + f].copy()
    up = np.sqrt(np.linspace(0, 1, f))[:, None]; down = up[::-1]
    head, tail = x[:i + f].copy(), x[i:].copy()
    head[-f:] = head[-f:] * down + piece[:f] * up           # into the copied piece ...
    mid = piece[f:n]
    tail[:f] = piece[n:n + f] * down + tail[:f] * up        # ... and out of it, both on equal-power curves
    x = np.concatenate([head, mid, tail])
    for w in words['original_words']:
        if w['start_time'] >= at: w['start_time'] = round(w['start_time'] + n / sr, 3)    # the take is n samples longer from here
        if w['end_time'] >= at: w['end_time'] = round(w['end_time'] + n / sr, 3)

sf.write(wav, x, sr, subtype='PCM_16')
json.dump(words, open(js, 'w'))
print('patched', len(PATCHES), 'place(s); take', round(len(x) / sr, 3), 's')
