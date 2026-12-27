"""Records a page's lines with Kokoro (open voice model, Apache 2.0, free, runs here, no HeyGen): python record.py PAGE MODEL_DIR OUT_DIR [voice] [speed]
Each line is made on its own, its silence cut off, and laid down with its pause, so the start and the end of every line are known to the millisecond."""
import sys, json, re, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from script import LINES, EXTRA, SAID
page, M, O = sys.argv[1:4]; voice = sys.argv[4] if len(sys.argv) > 4 else 'af_heart'; speed = float(sys.argv[5]) if len(sys.argv) > 5 else .94
K = Kokoro(M + '/kokoro.onnx', M + '/voices.bin'); SR = 24000; LEAD = .35
def phon(t):
    out = ''; last = 0
    for m in re.finditer(r'\[([^\]]+)\]\(/([^/]+)/\)', t): out += (K.tokenizer.phonemize(t[last:m.start()], 'en-us') + ' ' if t[last:m.start()].strip() else '') + m[2]; last = m.end()
    return (out + t[last:]) if out else K.tokenizer.phonemize(t, 'en-us')
def trim(x):
    w = 240; e = np.array([np.sqrt(np.mean(x[i:i + w] ** 2)) for i in range(0, len(x) - w, w)]); on = np.where(e > .0035)[0]; a = max(0, on[0] * w - 480); b = min(len(x), (on[-1] + 1) * w + 1900); y = x[a:b].copy()
    n = 240; y[:n] *= np.linspace(0, 1, n); m = 1400; y[-m:] *= np.linspace(1, 0, m) ** 1.5; return y
parts = [np.zeros(int(LEAD * SR), np.float32)]; t = LEAD
def lay(lines):
    """Records the lines one after the other and says when each starts and ends."""
    global t; cues = []
    for say, show, gap in lines:
        x, sr = K.create(phon(say), voice=voice, speed=speed, lang='en-us', is_phonemes=True); assert sr == SR; x = trim(x)
        cues.append(dict(a=round(t, 3), b=round(t + len(x) / SR, 3), show=show)); parts.extend([x, np.zeros(int(gap * SR), np.float32)]); t += len(x) / SR + gap
    return cues
cues = lay(LINES[page]); D = round(t, 3); X2 = {k: lay(v) for k, v in EXTRA.get(page, {}).items()}
# when each word of the subtitle is spoken: its share of the line, by the number of sounds in it (checked against a transcription: within a fifth of a second)
for c in cues + [c for v in X2.values() for c in v]:
    ws = c['show'].split(' '); n = lambda w: len(re.sub(r'[ˈˌː ,.:?!]', '', K.tokenizer.phonemize(SAID.get(w.strip(',.:?!'), w), 'en-us'))) + .6 + (2.6 if w[-1] in ',:.' and w is not ws[-1] else 0)
    L = [n(w) for w in ws]; t0, k = c['a'], (c['b'] - c['a'] - .06) / sum(L); c['w'] = []
    for w, l in zip(ws, L): c['w'].append([round(t0, 2), w]); t0 += l * k
X = np.concatenate(parts); sf.write(f'{O}/{page}.wav', X, SR); json.dump(dict(d=D, cues=cues, x=X2), open(f'{O}/{page}.json', 'w'), indent=0, ensure_ascii=False)
print(page, voice, speed, 'narration', D, 's, with the extra lines', round(len(X) / SR, 1), 's')
