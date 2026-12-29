"""When is each word spoken? A transcription of the recording says so (faster-whisper, small.en); a word it writes differently (48¢) sits between its neighbours by its share. python align.py OUT_DIR/PAGE"""
import json, re, sys, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
f = sys.argv[1]; x, sr = sf.read(f + '.wav'); n = int(len(x) * 16000 / sr); y = np.interp(np.arange(n) * sr / 16000, np.arange(len(x)), x).astype(np.float32)
s, _ = WhisperModel('small.en', device='cpu', compute_type='int8').transcribe(y, word_timestamps=True, condition_on_previous_text=False, initial_prompt='Neural Bet, Polymarket and Kalshi.')
W = [(float(w.start), w.word.strip()) for q in s for w in q.words]; nz = lambda w: re.sub(r'[^a-z0-9]', '', w.lower()); J = json.load(open(f + '.json')); moved = 0
loud = lambda t: np.sqrt(np.mean(x[int(t * sr):int(t * sr) + 480] ** 2)) > .006
for c in J['cues'] + [c for v in J.get('x', {}).values() for c in v]:
    C = [w for w in W if c['a'] - .5 < w[0] < c['b']]; ws = c['w']; old = [t for t, _ in ws]; fix = {0: c['a']}; i = 0
    for k, (t, w) in enumerate(ws):
        for j in range(i, len(C)):
            if nz(C[j][1]) == nz(w) and abs(C[j][0] - t) < 1.1:
                a = max(C[j][0], c['a'])
                while a < c['b'] - .1 and not loud(a): a += .01
                if k: fix[k] = a
                i = j + 1; break
    K = sorted(fix); new = []
    for k, t in enumerate(old):
        a = max(q for q in K if q <= k); b = min([q for q in K if q > k] or [None], key=lambda q: q or 0) if [q for q in K if q > k] else None
        if b is None: new.append(fix[a] + (t - old[a]) * min(1, (c['b'] - fix[a]) / max(.01, c['b'] - old[a])))
        else: new.append(fix[a] + (t - old[a]) * (fix[b] - fix[a]) / max(.01, old[b] - old[a]))
    for k in range(1, len(new)):                                                                    # after a comma or a colon, and at YES and NO, the word starts where the breath before it ends
        if ws[k - 1][1][-1] in ',:.' or ws[k][1] in ('YES', 'NO'):
            q = np.arange(max(new[k] - .32, new[k - 1] + .1), min(new[k] + .22, c['b'] - .1), .01); e = np.array([20 * np.log10(np.sqrt(np.mean(x[int(v * sr):int(v * sr) + int(.02 * sr)] ** 2)) + 1e-5) for v in q])
            if len(e) > 8 and e.max() - e.min() > 12: j = int(np.argmin(e)); up = [i for i in range(j, len(e)) if e[i] > e[j] + 10]; new[k] = q[up[0]] if up else new[k]
    for k in range(1, len(new)): new[k] = max(new[k], new[k - 1] + .06)
    moved = max(moved, max(abs(a - b) for a, b in zip(old, new))); c['w'] = [[round(t, 2), w] for t, (_, w) in zip(new, ws)]
json.dump(J, open(f + '.json', 'w'), ensure_ascii=False); print('aligned; largest correction', round(moved, 2), 's')
