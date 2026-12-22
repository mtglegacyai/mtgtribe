# AV sync estimate: mouth-region motion (frame differences) against the voice's energy changes, cross-correlated over lags.
# usage: python3 v3/qa3/avsync.py src            (the WhatsApp source, face boxes from v2/faces.json)
#        python3 v3/qa3/avsync.py final          (the finished file's main part, mouth found per frame in the card with YuNet)
import sys, json, subprocess, numpy as np, cv2
from scipy.signal import butter, sosfiltfilt
mode = sys.argv[1]; FPS = 30
def audio(path, t0, dur):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t0), '-t', str(dur), '-i', path, '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'],
                                     capture_output=True).stdout, np.float32).astype(float)
    x = sosfiltfilt(butter(4, [150, 4000], 'band', fs=16000, output='sos'), x)
    n = len(x) // (16000 // FPS); e = np.log(np.sqrt((x[:n * (16000 // FPS)].reshape(n, -1) ** 2).mean(1)) + 1e-4); return e
def frames(path, t0, dur, crop):
    x0, y0, w, h = crop
    o = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t0), '-t', str(dur), '-i', path, '-vf', f'crop={w}:{h}:{x0}:{y0},format=gray', '-f', 'rawvideo', '-'],
                       capture_output=True).stdout
    return np.frombuffer(o, np.uint8).reshape(-1, h, w).astype(np.float32)
def lagcorr(m, a, L=8):
    m = (m - m.mean()) / (m.std() + 1e-9); a = (a - a.mean()) / (a.std() + 1e-9); n = min(len(m), len(a)); out = {}
    for k in range(-L, L + 1):                                  # k > 0: sound later than picture
        if k >= 0: out[k] = float(np.dot(m[:n - k], a[k:n]) / (n - k))
        else: out[k] = float(np.dot(m[-k:n], a[:n + k]) / (n + k))
    return out
res = []
if mode == 'src':
    F = [r for r in json.load(open('v2/faces.json')) if r[1] is not None]
    for t0 in range(30, 640, 40):
        fs = [r for r in F if t0 <= r[0] <= t0 + 20]
        if len(fs) < 5: continue
        x, y, w, h = [float(np.median([r[i] for r in fs])) for i in (1, 2, 3, 4)]
        crop = [int(x + 0.2 * w), int(y + 0.62 * h), int(0.6 * w) // 2 * 2, int(0.4 * h) // 2 * 2]
        fr = frames('src/in.mp4', t0, 20, crop); m = np.abs(np.diff(fr, axis=0)).mean((1, 2)); m = np.concatenate([[m[0]], m])
        a = np.abs(np.diff(audio('src/in.mp4', t0, 20), prepend=0)); res.append(lagcorr(m, a))
else:
    TL = json.load(open('tl.json')); C = json.load(open('v2/layout.json'))['card']
    FD = cv2.FaceDetectorYN.create('/tmp/yunet.onnx', '', (470, 588)) if False else None
    det = cv2.FaceDetectorYN_create(sys.argv[2], '', (470, 588)) if len(sys.argv) > 2 else None
    free = lambda a, b: not any(g['t0'] - 0.5 < b and a < g['t1'] + 0.5 for g in TL['gr'])
    for t0 in np.arange(20, TL['T'] - 25, 12.0):
        if not free(t0, t0 + 10): continue
        fr = frames('v2/MoveMint-Explained-Full-Video-MTG-v2.mp4', t0, 10, [C['x'], C['y'], C['w'], C['h']])
        # mouth box from the median face in this window (fixed framing within a segment; a cut moves it, so use a robust box)
        mid = cv2.cvtColor(cv2.resize(fr[len(fr) // 2], (470, 588)).astype(np.uint8), cv2.COLOR_GRAY2BGR)
        if det is None: continue
        _, faces = det.detect(mid)
        if faces is None: continue
        x, y, w, h = (faces[0][:4] * 2).astype(int)
        sub = fr[:, y + int(0.62 * h):y + h, x + int(0.2 * w):x + int(0.8 * w)]
        m = np.abs(np.diff(sub, axis=0)).mean((1, 2)); m = np.concatenate([[m[0]], m])
        a = np.abs(np.diff(audio('v2/MoveMint-Explained-Full-Video-MTG-v2.mp4', t0, 10), prepend=0)); res.append(lagcorr(m, a))
tot = {k: float(np.mean([r[k] for r in res])) for k in res[0]}
best = max(tot, key=tot.get); per = [max(r, key=r.get) for r in res]
print(mode, 'windows', len(res), '| best lag (frames, + = sound after picture):', best, '| per window:', per)
print(' '.join(f'{k:+d}:{v:.3f}' for k, v in tot.items()))
