"""Screen frames for the walkthrough: for every output frame, the right moment of MTG's recording, privacy blurs applied, cropped
to the camera rectangle and scaled to the stage's screen (VW x VH). Also writes rects.json (the camera per frame, for the gold boxes).
   python3 screen.py BUILD          (reads BUILD/src.mp4, BUILD/timeline.json, BUILD/capture.png; writes BUILD/stage/sc/fNNNNN.jpg)"""
import json, os, subprocess, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from shots import SHOTS, BLUR, PAGE, FULL
B = sys.argv[1]; FPS = 30; VW, VH = 1744, 796; SW, SH = 1272, 648
ASP = (PAGE[3] - PAGE[1]) / (PAGE[2] - PAGE[0])
TL = json.load(open(os.path.join(B, 'timeline.json')))
NF = int(round(TL['T'] * FPS)); out = os.path.join(B, 'stage', 'sc'); os.makedirs(out, exist_ok=True)
cap = cv2.imread(os.path.join(B, 'capture.png'))

def decode(a, b):
    a0 = max(0, a - 0.2); d = max(0.4, b - a + 0.4)
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{a0:.3f}', '-t', f'{d:.3f}', '-i', os.path.join(B, 'src.mp4'),
                        '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True, check=True).stdout
    fr = np.frombuffer(r, np.uint8).reshape(-1, SH, SW, 3)
    return a0, fr

def blur(img, t):
    img = img.copy()
    for a, b, (x0, y0, x1, y1), *kind in BLUR:
        if a <= t <= b:
            r = img[y0:y1, x0:x1]
            if kind and (r.max(axis=2) > 170).mean() < 0.15: continue
            s = cv2.resize(r, (max(1, (x1 - x0) // 14), max(1, (y1 - y0) // 14)), interpolation=cv2.INTER_AREA)
            r = cv2.resize(s, (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR)
            img[y0:y1, x0:x1] = cv2.GaussianBlur(r, (0, 0), 9)
    return img

def clamp(r):
    cx, cy, w = r; w = min(w, PAGE[2] - PAGE[0]); h = w * ASP
    x = min(max(cx - w / 2, PAGE[0]), PAGE[2] - w); y = min(max(cy - h / 2, PAGE[1]), PAGE[3] - h)
    return x, y, w, h

def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)

def view(img, r):
    x, y, w, h = r
    M = np.float32([[VW / w, 0, -x * VW / w], [0, VH / h, -y * VH / h]])
    o = cv2.warpAffine(img, M, (VW, VH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    if w < 1100:                                    # zoomed in: a light sharpen so small text stays crisp
        g = cv2.GaussianBlur(o, (0, 0), 1.2); o = cv2.addWeighted(o, 1.35, g, -0.35, 0)
    return o

# every paragraph's window, then every segment's window inside it (split by source length, at least 35% each)
plan = []
for p in TL['paras']:
    title, segs, _ = SHOTS[p['id']]
    if not segs: continue
    t0, t1 = p['s0'], p['s1']; L = [max(0.6, (s[1] - s[0]) if isinstance(s[0], (int, float)) else 1) for s in segs]
    tot = sum(L); acc = t0
    for s, l in zip(segs, L):
        d = (t1 - t0) * l / tot; plan.append((acc, acc + d, s)); acc += d
cache = {}
def src_frame(s, u):
    a, b, r0, r1 = s
    if a == 'capture': return cap, clamp(FULL), 0
    key = (a, b)
    if key not in cache:
        cache.clear(); cache[key] = decode(a, b)
    a0, fr = cache[key]; t = a + (b - a) * u
    i = min(len(fr) - 1, max(0, int(round((t - a0) * 25))))
    rr = [r0[k] + (r1[k] - r0[k]) * ease(u / 0.55) for k in range(3)]
    return blur(fr[i], t), clamp(rr), t

rects = [None] * NF; XF = 0.3
for k, (t0, t1, s) in enumerate(plan):
    f0, f1 = int(round(t0 * FPS)), int(round(t1 * FPS))
    if k == len(plan) - 1: f1 = NF
    for f in range(f0, f1):
        t = f / FPS; u = (t - t0) / max(1e-6, t1 - t0)
        img, r, st = src_frame(s, u); o = view(img, r)
        rects[f] = [round(v, 2) for v in r] + [round(st, 3)]
        cv2.imwrite(os.path.join(out, f'f{f:05d}.jpg'), o, [cv2.IMWRITE_JPEG_QUALITY, 92])
# crossfades: blend the first XF seconds of each new shot with the last frame of the one before
for k in range(1, len(plan)):
    f0 = int(round(plan[k][0] * FPS)); prev = cv2.imread(os.path.join(out, f'f{f0 - 1:05d}.jpg'))
    if prev is None: continue
    n = int(XF * FPS)
    for j in range(n):
        p = os.path.join(out, f'f{f0 + j:05d}.jpg'); cur = cv2.imread(p)
        if cur is None: break
        a = ease((j + 1) / (n + 1)); cv2.imwrite(p, cv2.addWeighted(prev, 1 - a, cur, a, 0), [cv2.IMWRITE_JPEG_QUALITY, 92])
last = next(r for r in reversed(rects) if r)
for f in range(NF):
    if rects[f] is None:
        rects[f] = last
        if not os.path.exists(os.path.join(out, f'f{f:05d}.jpg')):
            os.link(os.path.join(out, f'f{f-1:05d}.jpg'), os.path.join(out, f'f{f:05d}.jpg'))
json.dump(rects, open(os.path.join(B, 'rects.json'), 'w'))
print('frames', NF)
