# Gentle virtual camera: keep MTG's face the same size and place (the overlays expect his head around y 500 to 800),
# smoothed over about 1.6 s so his steps and sway stay visible. Usage: reframe.py in.mp4 outdir [target_face_px] [face_cy]
import sys, os, cv2, numpy as np
src, out = sys.argv[1], sys.argv[2]; TF = float(sys.argv[3]) if len(sys.argv) > 3 else 230; FCY = float(sys.argv[4]) if len(sys.argv) > 4 else 640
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
idx = [i for i, d in enumerate(det) if d]
arr = np.array([det[i] for i in idx], float)
full = np.stack([np.interp(np.arange(n), idx, arr[:, k]) for k in range(3)], 1)
# reject outliers (a size jump of more than 25 % from the running median)
med = np.array([np.median(full[max(0, i - 12):i + 13, 2]) for i in range(n)])
bad = np.abs(full[:, 2] / med - 1) > 0.25
good = np.where(~bad)[0]
full = np.stack([np.interp(np.arange(n), good, full[good, k]) for k in range(3)], 1)
def smooth(x, sec):
    k = max(1, int(sec * fps)) | 1; pad = np.pad(x, (k // 2, k // 2), mode='edge'); w = np.hanning(k + 2)[1:-1]; w /= w.sum()
    return np.convolve(pad, w, 'valid')
cx = smooth(full[:, 0], 1.6); cy = smooth(full[:, 1], 1.0); fh = smooth(full[:, 2], 2.4)
s = np.clip(TF / fh, 1.0, 1.55)
for i, f in enumerate(frames):
    cw, ch = W / s[i], H / s[i]
    x0 = np.clip(cx[i] - cw / 2, 0, W - cw)
    y0 = np.clip(cy[i] - FCY / s[i], 0, H - ch)
    M = np.array([[s[i], 0, -x0 * s[i]], [0, s[i], -y0 * s[i]]])
    o = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)
    cv2.imwrite(os.path.join(out, f'f{i + 1:05d}.jpg'), o, [cv2.IMWRITE_JPEG_QUALITY, 95])
print('frames', n, 'fps', fps, 'detected', len(idx), 'outliers', int(bad.sum()), 'zoom', round(s.min(), 2), round(s.max(), 2),
      'face px', round(fh.min()), round(fh.max()))
