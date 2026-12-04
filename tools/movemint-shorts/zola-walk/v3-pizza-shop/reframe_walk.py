# Walk-friendly virtual camera: unlike reframe.py it does NOT lock the face. Zoom follows the face size only over
# SZ seconds (slow drift), framing follows the head over SX/SY seconds, so steps, bob, sway and hands stay visible.
# Usage: reframe_walk.py in.mp4 outdir target_face_px face_cy [SZ SX SY zmin zmax]
# Re-cut take: set CUTS to the cut times from kit/edl.json, so each piece is smoothed on its own.
import sys, os, cv2, numpy as np
src, out = sys.argv[1], sys.argv[2]; TF = float(sys.argv[3]); FCY = float(sys.argv[4])
SZ, SX, SY, ZMIN, ZMAX = [float(v) for v in (sys.argv[5:10] + ['6', '3', '2.5', '1.0', '1.4'][len(sys.argv[5:10]):])]
os.makedirs(out, exist_ok=True)
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS); frames = []
YN = cv2.FaceDetectorYN_create('/tmp/claude-0/-home-user/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/models/yunet.onnx', '', (540, 960), 0.7)
det = []
while True:
    ok, f = cap.read()
    if not ok: break
    frames.append(f)
    small = cv2.resize(f, (540, 960)); YN.setInputSize((540, 960)); _, fs = YN.detect(small)
    if fs is not None and len(fs):
        x, y, w, h = max(fs, key=lambda r: r[2] * r[3])[:4]; det.append((2 * (x + w / 2), 2 * (y + h / 2), 2 * h))
    else: det.append(None)
n = len(frames); H, W = frames[0].shape[:2]
idx = [i for i, d in enumerate(det) if d]; arr = np.array([det[i] for i in idx], float)
full = np.stack([np.interp(np.arange(n), idx, arr[:, k]) for k in range(3)], 1)
med = np.array([np.median(full[max(0, i - 12):i + 13, 2]) for i in range(n)])
good = np.where(np.abs(full[:, 2] / med - 1) <= 0.25)[0]
full = np.stack([np.interp(np.arange(n), good, full[good, k]) for k in range(3)], 1)
# CUTS="t1,t2,..." (seconds): the take was re-cut there, so the camera smooths each piece on its own and jumps with the cut
CUTS = [round(float(c) * fps) for c in os.environ.get('CUTS', '').split(',') if c.strip()]
def smooth1(x, sec):
    k = max(1, int(sec * fps)) | 1; pad = np.pad(x, (k // 2, k // 2), mode='edge'); w = np.hanning(k + 2)[1:-1]; w /= w.sum()
    return np.convolve(pad, w, 'valid')
def smooth(x, sec):
    b = [0] + [c for c in CUTS if 0 < c < len(x)] + [len(x)]
    return np.concatenate([smooth1(x[b[j]:b[j + 1]], sec) for j in range(len(b) - 1)])
cx = smooth(full[:, 0], SX); cy = smooth(full[:, 1], SY); fh = smooth(full[:, 2], SZ)
s = np.clip(TF / fh, ZMIN, ZMAX)
for i, f in enumerate(frames):
    cw, ch = W / s[i], H / s[i]
    x0 = np.clip(cx[i] - cw / 2, 0, W - cw); y0 = np.clip(cy[i] - FCY / s[i], 0, H - ch)
    M = np.array([[s[i], 0, -x0 * s[i]], [0, s[i], -y0 * s[i]]])
    o = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)
    cv2.imwrite(os.path.join(out, f'f{i + 1:05d}.jpg'), o, [cv2.IMWRITE_JPEG_QUALITY, 95])
raw = full[:, 2]
print('frames', n, 'fps', fps, 'detected', len(idx), 'zoom', round(s.min(), 2), round(s.max(), 2), 'face px raw', round(raw.min()), round(raw.max()),
      'head x range', round(full[:, 0].min()), round(full[:, 0].max()), 'head y range', round(full[:, 1].min()), round(full[:, 1].max()))
