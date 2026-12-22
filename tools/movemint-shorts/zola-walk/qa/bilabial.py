# Exact lip sync check on M, B and P sounds: the lips must be fully closed at the start of these words.
# For each such word, find the frame where the mouth is most closed near the word's start (by its audio time),
# and report the difference. Usage: bilabial.py frames_dir_or_video words.json [voice_offset_s]
import sys, os, json, glob, numpy as np, cv2
src, wj = sys.argv[1], sys.argv[2]; OFF = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0; FPS = 25
M = '/tmp/claude-0/-home-user/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/models/yunet.onnx'
def frames():
    if os.path.isdir(src):
        for p in sorted(glob.glob(os.path.join(src, '*.jpg'))): yield cv2.imread(p)
    else:
        cap = cv2.VideoCapture(src)
        while True:
            ok, f = cap.read()
            if not ok: return
            yield f
det = None; op = []
for f in frames():
    if det is None: det = cv2.FaceDetectorYN.create(M, '', (f.shape[1], f.shape[0]), 0.6)
    _, fs = det.detect(f)
    if fs is None: op.append(np.nan); continue
    r = fs[0]; (x1, y1), (x2, y2) = r[10:12], r[12:14]; cx, cy = (x1 + x2) / 2, (y1 + y2) / 2; mw = np.hypot(x2 - x1, y2 - y1)
    ang = np.degrees(np.arctan2(y2 - y1, x2 - x1)); S = 96 / (mw * 1.3)
    A = cv2.getRotationMatrix2D((float(cx), float(cy)), float(ang), float(S)); A[0, 2] += 48 - cx; A[1, 2] += 40 - cy
    g = cv2.cvtColor(cv2.warpAffine(f, A, (96, 80), flags=cv2.INTER_CUBIC), cv2.COLOR_BGR2GRAY).astype(np.float32)
    band = g[:, 34:62]                                    # the middle of the mouth
    ref = np.median(g[:8]) if False else np.percentile(g, 70)
    op.append(float((band < ref * 0.55).sum()) / band.shape[1])   # rows of dark gap between the lips
op = np.array(op); op = np.where(np.isnan(op), np.nanmedian(op), op)
words = json.load(open(wj))
res = []
for w in words:
    t = w[0].lower().strip('.,?!')
    if not t or t[0] not in 'mbp' or t in ('mtg',): continue
    t0 = w[1] + OFF; c = t0 * FPS
    lo, hi = int(c - 7), int(c + 4)                        # -280 ms .. +160 ms
    if lo < 1 or hi >= len(op): continue
    seg = op[lo:hi + 1]; k = int(np.argmin(seg)); fmin = lo + k
    # sub-frame: parabola through the minimum
    if 0 < k < len(seg) - 1:
        a, b, cc = seg[k - 1], seg[k], seg[k + 1]; den = a - 2 * b + cc; fmin = fmin + (0.5 * (a - cc) / den if den > 1e-6 else 0)
    depth = float(np.median(op[max(0, lo - 10):hi + 10]) - seg.min())
    res.append((w[0], round(t0, 2), round((fmin / FPS - t0) * 1000), round(depth, 1)))
for r in res: print(f'{r[0]:>12} {r[1]:6.2f}s  closed at {r[2]:+5d} ms  depth {r[3]}')
d = np.array([r[2] for r in res if r[3] > 1.0])
print('words', len(res), 'clear closures', len(d), '| median', int(np.median(d)), 'ms, mean', int(d.mean()), 'ms (negative = lips close before the sound starts)')
