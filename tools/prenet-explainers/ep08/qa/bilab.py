import sys, json, subprocess, re, numpy as np
wav, stt, lips = sys.argv[1], sys.argv[2], sys.argv[3]
x = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',wav,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout, np.float32)
h = 80; n = len(x)//h; env = 20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-6)   # 200 Hz
env = np.convolve(env, np.ones(3)/3, 'same')
L = json.load(open(lips)); lt = np.array([a for a, b in L]); lg = np.array([b if b is not None else np.nan for a, b in L], float)
W = []
for line in open(stt):
    p = line.split()
    if len(p) >= 3: W.append((float(p[0]), float(p[1]), p[2]))
lags = []
for i, (a, b, w) in enumerate(W):
    ww = re.sub(r'[^a-z]', '', w.lower())
    if not ww or ww[0] not in 'bpm' or ww.startswith('mtg'): continue
    # acoustic closure: the quietest point just before the word's burst
    i0, i1 = int((a - 0.12) * 200), int((a + 0.06) * 200)
    if i0 < 0 or i1 >= len(env): continue
    ka = i0 + int(np.argmin(env[i0:i1])); ta = ka / 200
    depth = np.max(env[ka:ka + 30]) - env[ka]
    if depth < 8: continue                      # no clear closure in the audio
    # visual closure: the smallest lip gap near it (25 fps, parabola refined)
    m = (lt > ta - 0.3) & (lt < ta + 0.3) & ~np.isnan(lg)
    idx = np.where(m)[0]
    if len(idx) < 5: continue
    k = idx[np.argmin(lg[idx])]
    if 0 < k < len(lg) - 1 and not np.isnan(lg[k-1]) and not np.isnan(lg[k+1]):
        y0, y1, y2 = lg[k-1], lg[k], lg[k+1]; den = y0 - 2*y1 + y2; off = 0.5*(y0 - y2)/den if den > 1e-9 else 0
    else: off = 0
    tv = lt[k] + off * (lt[1] - lt[0])
    lags.append(tv - ta)
lags = np.array(lags)
print(f'{len(lags)} b/p/m closures | lips close {np.median(lags)*1000:+.0f} ms vs the sound (median), IQR {np.percentile(lags,25)*1000:+.0f} to {np.percentile(lags,75)*1000:+.0f} ms')
