"""The neutral proof of payment voice (MTG, 18 Dec 2026): cuts MTG's one V3 take (voice.wav, voice.json) to script.NEUTRAL_PLAN, with no new
credits. Every cut sits in the quietest 20 ms between two words, with 8 ms fades; parts of one paragraph are joined by 0.3 s of silence,
paragraphs by 0.75 s. Writes voice_n.wav and voice_n.json (the same shape as HeyGen's word times), then the usual pipeline runs with NEUTRAL=1.

  python3 neutral.py BUILD_DIR"""
import json, os, subprocess, sys, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import script
B = sys.argv[1]; SR = 48000
W = json.load(open(os.path.join(B, 'voice.json')))['words']
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(B, 'voice.wav'), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                 capture_output=True, check=True).stdout, np.float32).copy()
# the original paragraphs' word ranges in the take
start, rng = 0, {}
for k, t in script.PARAS_FULL:
    n = len(script.spoken(t).split()); rng[k] = (start, start + n); start += n
assert start == len(W), (start, len(W))


def quietest(a, b):
    i0, i1, w = int(a * SR), int(b * SR), int(0.02 * SR)
    if i1 - i0 <= w: return (a + b) / 2
    e = np.convolve(x[i0:i1] ** 2, np.ones(w), 'valid'); return (i0 + int(np.argmin(e)) + w // 2) / SR


def cut_before(i):   # the cut point before word i (in the gap after word i-1)
    if i == 0: return max(0.0, W[0][1] - 0.12)
    return quietest(min(W[i - 1][2] + 0.04, W[i][1] - 0.03), W[i][1] - 0.01)


def cut_after(i):    # the cut point after word i
    if i + 1 >= len(W): return min(len(x) / SR, W[i][2] + 0.35)
    return quietest(W[i][2] + 0.04, max(W[i][2] + 0.06, W[i + 1][1] - 0.02))


F = int(0.008 * SR); out = []; words = []; t = 0.0
def add_silence(sec):
    global t
    out.append(np.zeros(int(sec * SR), np.float32)); t += sec
for pi, (nk, text, src, parts) in enumerate(script.NEUTRAL_PLAN):
    a, b = rng[src]; parts = parts or [(0, b - a)]
    if pi: add_silence(0.75)
    for qi, (f, e) in enumerate(parts):
        if qi: add_silence(0.30)
        i0, i1 = a + f, a + e - 1
        c0, c1 = cut_before(i0), cut_after(i1)
        seg = x[int(c0 * SR):int(c1 * SR)].copy(); seg[:F] *= np.linspace(0, 1, F); seg[-F:] *= np.linspace(1, 0, F)
        for j in range(i0, i1 + 1): words.append([W[j][0], round(t + W[j][1] - c0, 3), round(t + W[j][2] - c0, 3)])
        out.append(seg); t += len(seg) / SR
y = np.concatenate(out)
with wave.open(os.path.join(B, 'voice_n.wav'), 'wb') as wv:
    wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
json.dump({'words': words}, open(os.path.join(B, 'voice_n.json'), 'w'))
# the words must be exactly the neutral script's spoken words
want = [w for _, t2, _, _ in script.NEUTRAL_PLAN for w in script.spoken(t2).split()]
norm = lambda s: ''.join(ch for ch in s.lower() if ch.isalnum())
assert [norm(w) for w in want] == [norm(w[0]) for w in words], 'the cut voice does not match the neutral script'
print('voice_n.wav', round(len(y) / SR, 2), 's,', len(words), 'words,', len(script.NEUTRAL_PLAN), 'paragraphs')
