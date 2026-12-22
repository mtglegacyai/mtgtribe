# Hide MTG's own strings (his link, mtgtribe.com, his usernames, his name) in the recording frames the neutral edit shows.
# Boxes come from OCR (ocr_hits.json, every second used frame). Each box is carried to the frames around it by template
# matching (the page only scrolls up and down), so nothing flickers back between OCR frames. Output: clips/R in place
# (the original frames are kept in clips/R_orig).
import json, os, re, sys, shutil
import numpy as np, cv2
from multiprocessing import Pool
B = os.path.dirname(os.path.abspath(__file__))
R, RO = os.path.join(B, 'clips', 'R'), os.path.join(B, 'clips', 'R_orig')
H = json.load(open(os.path.join(B, 'ocr_hits.json')))
EXTRA = json.load(open(os.path.join(B, 'blur_extra.json'))) if os.path.exists(os.path.join(B, 'blur_extra.json')) else []
RX = re.compile(r'mtg|musa|giant|tribe|withm|thegi', re.I)
PAD = 6
def boxes_at(k):
    out = []
    for h in H.get(str(k), []):
        if not RX.search(h['w']) or h['w_'] < 8 or h['h'] < 6: continue
        out.append((h['x'] - PAD, h['y'] - PAD, h['x'] + h['w_'] + PAD, h['y'] + h['h'] + PAD))
    return merge(out)
def merge(bs):
    bs = [list(b) for b in bs]; changed = True
    while changed:
        changed = False
        for i in range(len(bs)):
            for j in range(i + 1, len(bs)):
                a, b = bs[i], bs[j]
                if a[0] <= b[2] + 4 and b[0] <= a[2] + 4 and a[1] <= b[3] + 2 and b[1] <= a[3] + 2:
                    bs[i] = [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]; bs.pop(j); changed = True; break
            if changed: break
    return [tuple(b) for b in bs]
def gray(k): return cv2.imread(os.path.join(RO, f'{k:05d}.jpg'), cv2.IMREAD_GRAYSCALE)
def track(src_k, box, dst_k, g_dst):
    """Find box (from frame src_k) in frame dst_k: same x, search 220 px up and down."""
    g = gray(src_k); x0, y0, x1, y1 = [int(v) for v in box]
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(g.shape[1], x1), min(g.shape[0], y1)
    if x1 - x0 < 10 or y1 - y0 < 8: return None
    tpl = g[y0:y1, x0:x1]
    s0, s1 = max(0, y0 - 220), min(g.shape[0], y1 + 220)
    reg = g_dst[s0:s1, x0:x1]
    if reg.shape[0] < tpl.shape[0]: return None
    m = cv2.matchTemplate(reg, tpl, cv2.TM_CCOEFF_NORMED); _, v, _, loc = cv2.minMaxLoc(m)
    if v < 0.62: return None
    dy = s0 + loc[1] - y0
    return (x0, y0 + dy, x1, y1 + dy)
def hide(im, b):
    x0, y0, x1, y1 = [int(round(v)) for v in b]; x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(im.shape[1], x1), min(im.shape[0], y1)
    if x1 - x0 < 4 or y1 - y0 < 4: return
    roi = im[y0:y1, x0:x1]
    small = cv2.resize(roi, (max(1, (x1 - x0) // 9), max(1, (y1 - y0) // 9)), interpolation=cv2.INTER_AREA)
    mos = cv2.resize(small, (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR)
    mos = cv2.GaussianBlur(mos, (0, 0), 5)
    mask = np.zeros((y1 - y0, x1 - x0), np.float32); r = min(10, (y1 - y0) // 2)
    cv2.rectangle(mask, (r, 0), (x1 - x0 - r, y1 - y0), 1, -1); cv2.rectangle(mask, (0, r), (x1 - x0, y1 - y0 - r), 1, -1)
    for cx, cy in ((r, r), (x1 - x0 - r, r), (r, y1 - y0 - r), (x1 - x0 - r, y1 - y0 - r)): cv2.circle(mask, (cx, cy), r, 1, -1)
    mask = cv2.GaussianBlur(mask, (0, 0), 1.5)[..., None]
    im[y0:y1, x0:x1] = (roi * (1 - mask) + mos * mask).astype(np.uint8)
OCRK = sorted(int(k) for k in H)
def work(k):
    im = cv2.imread(os.path.join(RO, f'{k:05d}.jpg')); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    near = [j for j in OCRK if abs(j - k) <= 12]          # OCR frames within 0.8 s
    bs = list(boxes_at(k)) if str(k) in H else []
    for j in near:
        if j == k: continue
        for b in boxes_at(j):
            tb = track(j, b, k, g)
            if tb: bs.append(tb)
    for e in EXTRA:                                        # typing fields and the tab title: anchored on stable page content
        if not (e['k0'] <= k <= e['k1']): continue
        if e.get('qr'):                                    # a QR code would open MTG's link if scanned from the video
            ok, pts = cv2.QRCodeDetector().detect(cv2.resize(im, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC))
            if ok:
                p = pts.reshape(-1, 2) / 2; bs.append((p[:, 0].min() - 10, p[:, 1].min() - 10, p[:, 0].max() + 10, p[:, 1].max() + 10))
            continue
        if not e.get('anchor'):                            # fixed boxes for a few frames
            bs.extend(tuple(b) for b in e['boxes']); continue
        g0 = gray(e['ref']); ax0, ay0, ax1, ay1 = e['anchor']; tpl = g0[ay0:ay1, ax0:ax1]
        rng = 6 if e.get('fixed') else 260
        s0, s1 = max(0, ay0 - rng), min(g.shape[0], ay1 + rng)
        m = cv2.matchTemplate(g[s0:s1, ax0:ax1], tpl, cv2.TM_CCOEFF_NORMED); _, v, _, loc = cv2.minMaxLoc(m)
        if v < (0.7 if e.get('fixed') else 0.6): continue
        dy = s0 + loc[1] - ay0
        if e.get('bright'):                                # only when this bright patch is really there (e.g. a white QR square)
            bx0, by0, bx1, by1, mn = e['bright']
            if g[max(0, by0 + dy):max(0, by1 + dy), bx0:bx1].mean() < mn: continue
        for b in e['boxes']: bs.append((b[0], b[1] + dy, b[2], b[3] + dy))
    bs = merge(bs)
    for b in bs: hide(im, b)
    cv2.imwrite(os.path.join(R, f'{k:05d}.jpg'), im, [cv2.IMWRITE_JPEG_QUALITY, 95])
    return k, len(bs)
if __name__ == '__main__':
    if not os.path.isdir(RO): shutil.copytree(R, RO)
    from used_frames import used_frames
    used = used_frames(B)
    ks = sorted(set(k + d for k in used for d in (-1, 0, 1)) & set(range(len(os.listdir(RO)) - 1)))
    with Pool(4) as p: res = p.map(work, ks, chunksize=10)
    print('frames written', len(res), 'with boxes', sum(1 for k, n in res if n))
