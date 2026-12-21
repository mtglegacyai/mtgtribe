"""Places MTG's two V3 takes on the deposit tutorial's timeline (from tools/parity-proof/place_voice.py).

  python3 place_voice.py TIMELINE.json NEW.wav PROOF.wav OUT.wav

NEW.wav: the new lines (one request). PROOF.wav: the banked proof of payment take (HeyGen library "Speech 2026-12-15 16-52.wav").
Each take is cut only between two of its own paragraphs, at the quietest 20 ms in the gap (HeyGen's word times end a little early,
so the search starts 60 ms after the last word), with 8 ms fades at every cut; each paragraph goes to its own time. Nothing inside a
paragraph is moved, so his pace and breathing stay exactly as recorded."""
import json, os, subprocess, sys, wave
import numpy as np
from timeline import proof_tl

TL, NEWW, PROOFW, OUT = sys.argv[1:5]
SR = 48000
tl = json.load(open(TL)); paras = tl['paras']


def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                        capture_output=True, check=True).stdout, np.float32).copy()


X = {'new': load(NEWW), 'proof': load(PROOFW), 'more': load(os.path.join(os.path.dirname(os.path.abspath(NEWW)), 'more.wav'))}   # more.wav beside NEW.wav (21 Dec 2026)


def quietest(x, a, b):
    i0, i1, w = int(a * SR), int(b * SR), int(0.02 * SR)
    if i1 - i0 <= w:
        return (a + b) / 2
    e = np.convolve(x[i0:i1] ** 2, np.ones(w), 'valid')
    return (i0 + int(np.argmin(e)) + w // 2) / SR


# every paragraph of each take, in take order, with its first and last word's take times
spans = {'new': [(p['id'], p['words'][0]['src'][0], p['words'][-1]['src'][1]) for p in paras if p['take'] == 'new'],
         'more': [(p['id'], p['words'][0]['src'][0], p['words'][-1]['src'][1]) for p in paras if p['take'] == 'more'],
         'proof': [(p['id'], p['words'][0]['src'][0], p['words'][-1]['src'][1]) for p in proof_tl()['paras']]}
cut = {}
for take, sp in spans.items():
    x = X[take]; c = [0.0]
    for (_, _, end), (_, start, _) in zip(sp, sp[1:]):
        c.append(quietest(x, min(end + 0.06, start - 0.03), start - 0.02))
    c.append(len(x) / SR)
    for k, (pid, _, _) in enumerate(sp):
        cut[(take, pid)] = (c[k], c[k + 1], k == 0, k == len(sp) - 1)

N = int(round(tl['total'] * SR)); out = np.zeros(N, np.float32); F = int(0.008 * SR)
for p in paras:
    a, b, first, last = cut[(p['take'], p['id'])]
    seg = X[p['take']][int(a * SR):int(b * SR)].copy()
    if not first: seg[:F] *= np.linspace(0, 1, F)
    if not last: seg[-F:] *= np.linspace(1, 0, F)
    at = int(round((a + p['shift']) * SR))
    if at < 0: seg = seg[-at:]; at = 0
    n = max(0, min(len(seg), N - at)); out[at:at + n] += seg[:n]
    print(f"{p['id']:9s} {p['take']:5s} take {a:7.2f}-{b:7.2f}  placed at {a + p['shift']:7.2f}")

with wave.open(OUT, 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
print(OUT, round(N / SR, 2), 's')
