# Lip sync check v2: mouth crops (aligned on YuNet's mouth corners, 48x40), first principal component = how open the
# mouth is; its frame-to-frame motion vs the voice's loudness envelope, cross-correlated. Peak at 0 +-1 frame = in sync.
import sys, subprocess, numpy as np, cv2
src, wav = sys.argv[1], sys.argv[2]
M = '/tmp/claude-0/-home-user/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/models/yunet.onnx'
cap = cv2.VideoCapture(src); fps = cap.get(5); det = None; crops = []; ok_ = []
while True:
    ok, f = cap.read()
    if not ok: break
    if det is None: det = cv2.FaceDetectorYN.create(M, '', (f.shape[1], f.shape[0]), 0.6)
    _, fs = det.detect(f)
    if fs is None: crops.append(None); continue
    r = fs[0]; (x1, y1), (x2, y2) = r[10:12], r[12:14]; cx, cy = (x1 + x2) / 2, (y1 + y2) / 2; mw = np.hypot(x2 - x1, y2 - y1)
    ang = np.degrees(np.arctan2(y2 - y1, x2 - x1)); S = 48 / (mw * 1.5)
    A = cv2.getRotationMatrix2D((float(cx), float(cy)), float(ang), float(S)); A[0, 2] += 24 - cx; A[1, 2] += 16 - cy
    g = cv2.cvtColor(cv2.warpAffine(f, A, (48, 40), flags=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32)
    crops.append((g - g.mean()) / (g.std() + 1e-6))
n = len(crops); good = [c for c in crops if c is not None]; mean = np.mean(good, 0)
X = np.array([(c if c is not None else mean).ravel() for c in crops]); X -= X.mean(0)
U, s, Vt = np.linalg.svd(X, full_matrices=False); pcs = U[:, :3] * s[:3]
pcm = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', wav, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
hop = int(16000 / fps); env = np.log(np.array([np.sqrt(np.mean(pcm[i * hop:(i + 1) * hop] ** 2)) for i in range(n)]) + 1e-4)
def z(x): x = x - np.convolve(x, np.ones(15) / 15, 'same'); return (x - x.mean()) / (x.std() + 1e-9)
def xc(a, b, L=8): return {l: float(np.mean(a[max(0, l):len(a) + min(0, l)] * b[max(0, -l):len(b) + min(0, -l)])) for l in range(-L, L + 1)}
b = z(env)
# pick the component that tracks the voice best (|r| at any lag), fix its sign
best = None
for k in range(3):
    a = z(pcs[:, k]); c = xc(a, b); l = max(c, key=lambda q: abs(c[q]))
    if best is None or abs(c[l]) > abs(best[2]): best = (k, l, c[l], np.sign(c[l]))
k, l, r, sg = best; a = z(pcs[:, k]) * sg; c = xc(a, b)
print(f'frames {n}, missed faces {n - len(good)} | component {k}: best lag {l:+d} frames (+ = mouth after voice), r={abs(r):.2f}, r at 0 = {c[0]:.2f}, r at +-1 = {c[-1]:.2f}/{c[1]:.2f}')
print('lag curve', ' '.join(f'{q:+d}:{c[q]:.2f}' for q in range(-6, 7)))
for s0 in range(0, n - 50, 125):
    cc = xc(a[s0:s0 + 125], b[s0:s0 + 125], 6); bl = max(cc, key=cc.get)
    print(f'{s0 / fps:5.1f}s  lag {bl:+d}  r={cc[bl]:.2f}  r0={cc[0]:.2f}')
