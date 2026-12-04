"""Places MTG's one V3 take on the site tour's timeline (MTG, 4 Dec 2026, the first build with the real voice).

  python3 place_voice.py TIMELINE.json VOICE.wav OUT.wav

timeline.py real moves each paragraph later by LEAD plus the pauses the screen needs (HOLD), so the voice cannot simply start at 0:
it would run ahead of the screen by up to 15 s. This cuts the take only between two paragraphs, at the quietest 20 ms in the gap
(HeyGen's word times end a little early, so the search starts 60 ms after the last word), with 8 ms fades at every cut, and puts each
paragraph at its own time. Nothing inside a paragraph is moved, so his pace and breathing stay exactly as recorded."""
import json, subprocess, sys, wave
import numpy as np

TL, SRC, OUT = sys.argv[1:4]
SR = 48000
tl = json.load(open(TL)); paras = tl['paras']
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', SRC, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                 capture_output=True, check=True).stdout, np.float32).copy()


def quietest(a, b):
    """the middle of the quietest 20 ms between source seconds a and b"""
    i0, i1, w = int(a * SR), int(b * SR), int(0.02 * SR)
    if i1 - i0 <= w:
        return (a + b) / 2
    e = np.convolve(x[i0:i1] ** 2, np.ones(w), 'valid')
    return (i0 + int(np.argmin(e)) + w // 2) / SR


cuts = [0.0]
for p, q in zip(paras, paras[1:]):
    end, start = p['words'][-1]['src'][1], q['words'][0]['src'][0]
    cuts.append(quietest(min(end + 0.06, start - 0.03), start - 0.02))
cuts.append(len(x) / SR)

N = int(round(tl['total'] * SR)); out = np.zeros(N, np.float32); F = int(0.008 * SR)
for k, p in enumerate(paras):
    a, b = int(cuts[k] * SR), int(cuts[k + 1] * SR)
    seg = x[a:b].copy()
    if k > 0: seg[:F] *= np.linspace(0, 1, F)
    if k < len(paras) - 1: seg[-F:] *= np.linspace(1, 0, F)
    at = int(round((cuts[k] + p['shift']) * SR))
    n = max(0, min(len(seg), N - at)); out[at:at + n] += seg[:n]
    print(f"{p['id']:9s} src {cuts[k]:7.2f}-{cuts[k + 1]:7.2f}  placed at {cuts[k] + p['shift']:7.2f}  (+{p['shift']:.2f} s)")

with wave.open(OUT, 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
print(OUT, round(N / SR, 2), 's')
