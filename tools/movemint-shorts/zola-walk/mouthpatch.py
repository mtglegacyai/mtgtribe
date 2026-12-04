# Keep the sharp walking take, take only the mouth and chin from HeyGen's precision lip sync (same frames, same place):
# a soft oval around the mouth from YuNet's mouth corners (smoothed over frames), the patch sharpened back to the face's
# detail and matched in colour, blended in. Usage: mouthpatch.py orig_frames lipsync_frames out_frames
import sys, os, glob, numpy as np, cv2
A, B, O = sys.argv[1:4]; os.makedirs(O, exist_ok=True)
M = '/tmp/claude-0/-home-user/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/models/yunet.onnx'
pa = sorted(glob.glob(f'{A}/*.jpg')); pb = sorted(glob.glob(f'{B}/*.jpg')); n = min(len(pa), len(pb))
det = cv2.FaceDetectorYN.create(M, '', (1080, 1920), 0.6); geo = []
for i in range(n):
    _, fs = det.detect(cv2.imread(pa[i])); r = fs[0]
    geo.append([(r[10] + r[12]) / 2, (r[11] + r[13]) / 2, np.hypot(r[12] - r[10], r[13] - r[11]), r[3]])
geo = np.array(geo)
k = np.hanning(7)[1:-1]; k /= k.sum()
geo = np.stack([np.convolve(np.pad(geo[:, j], 2, mode='edge'), k, 'valid') for j in range(4)], 1)
yy, xx = np.mgrid[0:1920, 0:1080].astype(np.float32)
for i in range(n):
    a = cv2.imread(pa[i]).astype(np.float32); b = cv2.imread(pb[i]).astype(np.float32)
    cx, cy, mw, fh = geo[i]
    rx, ry, oy = mw * 1.05, fh * 0.36, fh * 0.12          # oval: mouth, lips' surroundings and the chin
    d = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - (cy + oy)) / ry) ** 2)
    m = np.clip((1.0 - d) / 0.35, 0, 1); m = m * m * (3 - 2 * m)
    x0, x1 = int(max(0, cx - rx * 1.2)), int(min(1080, cx + rx * 1.2)); y0, y1 = int(max(0, cy + oy - ry * 1.2)), int(min(1920, cy + oy + ry * 1.2))
    pb_ = b[y0:y1, x0:x1]; pa_ = a[y0:y1, x0:x1]
    bl = cv2.GaussianBlur(pb_, (0, 0), 1.4); pb_ = np.clip(pb_ + 0.9 * (pb_ - bl), 0, 255)       # bring back fine detail
    w = m[y0:y1, x0:x1][..., None]
    for c in range(3):                                   # colour match on the oval's edge ring
        ring = (w[..., 0] > 0.05) & (w[..., 0] < 0.5)
        if ring.sum() > 50: pb_[..., c] += pa_[..., c][ring].mean() - pb_[..., c][ring].mean()
    a[y0:y1, x0:x1] = pa_ * (1 - w) + pb_ * w
    cv2.imwrite(f'{O}/f{i + 1:05d}.jpg', np.clip(a, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95])
print('frames', n)
