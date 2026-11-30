# v2 card frames, QA round: Scott's 4:5 card on the new edit.
#  - reuses the Real-ESRGAN frames already made (v2/card), re-framed where a segment's zoom changes; new frames only where needed
#  - the source video starts at 0.0333 s: frame k shows time (k+1)/30, so the right frame for time s is round(s*30)-1
#    (the first v2 card ran one frame early against the sound)
#  - more natural skin (70% model, 30% plain upscale instead of 85/15), no bright halo round his head (the model's overshoot is held
#    to the local range of the plain upscale), a neutral wall (no blue cast), less magenta skin
#  - no frozen frames: no repeat at segment ends, and the doubled or nearly doubled frames of the source (found automatically: v3/dups.json)
#    are replaced by an in-between frame made by optical flow (QA round 2: the old list pointed one frame late)
#  - every jump cut changes the zoom (1.05 / 1.12 / 1.19), so a cut never looks like a stutter
# usage: python3 v3/card3.py plan | run [n0 n1]
import sys, os, json, math, numpy as np, cv2
FPS = 30; W, H = 940, 1175; SW, SH = 360, 640; K0 = 1          # source frame k has pts (k + K0)/30
E = json.load(open('edl.json')); SEGS = E['segs']; SP = E['speed']; T = E['T']; N = int(round(T * FPS))
OE = json.load(open('v3/bak/edl.json')); OSEG = OE['segs']; OCR = json.load(open('v2/crops.json')); OCOV = json.load(open('v2/card_covered.json'))
F = json.load(open('v2/faces.json')); TL = json.load(open('tl.json'))
def seg_of(segs, t): return max(i for i, s in enumerate(segs) if s[0] <= t + 1e-6)
# ---- the library of frames already upscaled: source frame -> (file, old segment)
LIB = {}
ocov = set()
for a, b in OCOV: ocov.update(range(math.ceil(a * FPS), math.floor(b * FPS) + 1))
for n in range(int(round(OE['T'] * FPS))):
    if n in ocov: continue
    t = n / FPS; si = seg_of(OSEG, t); o0, a, b, k = OSEG[si]; s = min(b - 0.5 / FPS, a + (t - o0) * SP); idx = int(round(s * FPS))
    LIB.setdefault(idx, (f'v2/card/c{n:05d}.jpg', si))
# ---- framing per new segment
def faces_in(a, b): return [r for r in F if a - 0.26 <= r[0] <= b + 0.26 and r[1] is not None]
def rect_for(z, a, b, inside=None):
    fs = faces_in(a, b); cs_ = [r[2] - 0.07 * r[4] for r in fs]; cx = float(np.median([r[1] + r[3] / 2 for r in fs]))
    h = 450 / z; w = 360 / z
    crown = min(cs_)
    x0 = min(max(cx - w / 2, 0), SW - w)
    y0 = min(float(np.median(cs_)) - 0.15 * h, crown - 0.035 * h)      # head room about 15%, a brief lean-up never past the top
    y0 = max(0.0, min(y0, SH - h))
    if inside:                                                   # stay inside the frames already upscaled
        X, Y, Wd, Ht = inside; x0 = min(max(x0, X), X + Wd - w); y0 = min(max(y0, Y), Y + Ht - h)
    return [x0, y0, w, h]
def old_seg(a, b):
    best = max(range(len(OSEG)), key=lambda i: min(b, OSEG[i][2]) - max(a, OSEG[i][1])); return best
PLAN = []
for j, (o0, a, b, k) in enumerate(SEGS):
    oi = old_seg(a, b); zo = 1.05 if oi % 2 == 0 else 1.12
    PLAN.append(dict(j=j, oi=oi, z=zo, zo=zo, rect=list(OCR[oi]), len=((SEGS[j + 1][0] if j + 1 < len(SEGS) else T) - o0)))
def room_of(r, a, b):
    fs = faces_in(a, b); x0, y0, w, h = r; v = [(q[2] - 0.07 * q[4] - y0) / h for q in fs]; return float(np.median(v)), float(min(v))
# zoom per segment (only ever zooming in from the stored framing, so the upscaled frames can be reused): neighbours always differ by
# at least 5% (a cut never looks like a stutter), head room near 12 to 19% of the card (the closing part sat looser), never a cut crown
CAND = []
for p in PLAN:
    o0, a, b, k = SEGS[p['j']]; cs = []
    for m in (1.0, 1.065, 1.13):
        z = round(p['zo'] * m, 3); r = list(OCR[p['oi']]) if m == 1.0 else rect_for(z, a, b, inside=OCR[p['oi']]); med, mn = room_of(r, a, b)
        wl = min(1.0, p['len'] / 5); c = 0.6 * (m != 1.0) + (m == 1.13) * 0.4
        c += wl * (max(0, med - 0.19) * 100 + max(0, 0.10 - med) * 200) + (50 if mn < 0.03 else 0)
        cs.append((z, r, c, med, mn))
    CAND.append(cs)
best = [[(c[2], None) for c in CAND[0]]]
for j in range(1, len(CAND)):
    row = []
    for ci, c in enumerate(CAND[j]):
        opts = [(best[j - 1][pi][0] + c[2] + (100 if max(c[0], pc[0]) / min(c[0], pc[0]) < 1.05 else 0), pi) for pi, pc in enumerate(CAND[j - 1])]
        row.append(min(opts))
    best.append(row)
ci = min(range(3), key=lambda i: best[-1][i][0]); pick = [0] * len(CAND)
for j in range(len(CAND) - 1, -1, -1): pick[j] = ci; ci = best[j][ci][1] if j else ci
for p, cs, ci in zip(PLAN, CAND, pick): p['z'], p['rect'], p['room'], p['room_min'] = cs[ci][0], cs[ci][1], round(cs[ci][3], 3), round(cs[ci][4], 3)
# ---- covered by a graphic (never seen): full cover from t0+0.26 to t1-0.20
cov = set()
for g in TL['gr']: cov.update(range(math.ceil((g['t0'] + 0.30) * FPS), math.floor((g['t1'] - 0.24) * FPS) + 1))
def src_k(n):
    t = n / FPS; j = seg_of(SEGS, t); o0, a, b, k = SEGS[j]; s = a + (t - o0) * SP; return j, int(round(s * FPS)) - K0
def contained(r, R): return r[0] >= R[0] - 0.5 and r[1] >= R[1] - 0.5 and r[0] + r[2] <= R[0] + R[2] + 0.5 and r[1] + r[3] <= R[1] + R[3] + 0.5
JOBS = []
for n in range(N):
    j, kk = src_k(n)
    if n in cov: JOBS.append((n, j, kk, 'cov')); continue
    L = LIB.get(kk); r = PLAN[j]['rect']
    JOBS.append((n, j, kk, 'lib' if L and contained(r, OCR[L[1]]) else 'new'))
# ---- doubled source frames (the WhatsApp file repeats a frame now and then)
DUP = json.load(open('v3/dups.json')) if os.path.exists('v3/dups.json') else []
if sys.argv[1] == 'plan':
    for p in PLAN: print(f"seg {p['j']:2d} old {p['oi']:2d} z {p['zo']}->{p['z']} len {p['len']:6.2f}s head room med {p['room']:.3f} min {p['room_min']:.3f}")
    from collections import Counter
    print(Counter(x[3] for x in JOBS), 'of', N)
    newr = [x for x in JOBS if x[3] == 'new']; print('new frames by segment', Counter(x[1] for x in newr))
    sys.exit()
# ---------------------------------------------------------------- render
import torch
sys.path.insert(0, '../clips/sr'); from srvgg import load
torch.set_num_threads(int(os.environ.get('THREADS', '3')))
MODEL = None
GA = np.array([0.972, 1.0, 1.012], np.float32); GB = np.array([1.005, 0.982, 0.975], np.float32)   # old grade; new grade: a clean, faintly warm white wall, skin as warm as the original (QA round 2)
def ungrade_old(v):
    v = (v - 0.504) / 1.04 + 0.5; g = v.mean(2, keepdims=True); v = g + (v - g) / 0.94; return v / GA
def grade_new(v):
    v = v * GB; g = v.mean(2, keepdims=True); v = g + (v - g) * 0.94; return (v - 0.5) * 1.04 + 0.504
KER = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
def finish(sr, lz):                                             # sr: the model's picture, lz: the plain upscale (both RGB 0..1)
    lo = cv2.erode(lz, KER) - 0.004; hi = cv2.dilate(lz, KER) + 0.004
    sr = np.minimum(np.maximum(sr, lo), hi)                     # no overshoot past the local range: no halo
    return grade_new(0.70 * sr + 0.30 * lz)
cap = cv2.VideoCapture('src/in.mp4'); cur_i = -1; cur = None
def frame(idx):
    global cur_i, cur
    idx = max(0, min(idx, 19798))
    if idx < cur_i or idx > cur_i + 300: cap.set(cv2.CAP_PROP_POS_FRAMES, idx); cur_i = idx - 1
    while cur_i < idx:
        ok, f = cap.read(); cur_i += 1
        if ok: cur = f
    return cur
def crop_src(img, r):
    x0, y0, w, h = r; M = np.float32([[1, 0, -x0], [0, 1, -y0]])
    raw = cv2.warpAffine(img, M, (int(round(w)), int(round(h))), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return cv2.cvtColor(raw, cv2.COLOR_BGR2RGB).astype(np.float32) / 255
def make(kk, j):                                                # the finished card picture for source frame kk in segment j's framing
    global MODEL
    r = PLAN[j]['rect']; rgb = crop_src(frame(kk), r); lz = cv2.resize(rgb, (W, H), interpolation=cv2.INTER_LANCZOS4)
    L = LIB.get(kk)
    if L and contained(r, OCR[L[1]]):
        st = cv2.cvtColor(cv2.imread(L[0]), cv2.COLOR_BGR2RGB).astype(np.float32) / 255; R = OCR[L[1]]
        if max(abs(R[i] - r[i]) for i in range(4)) > 0.05:      # re-frame inside the stored picture
            sx, sy = W / R[2], H / R[3]
            M = np.float32([[r[2] / R[2], 0, (r[0] - R[0]) * sx], [0, r[3] / R[3], (r[1] - R[1]) * sy]])
            st = cv2.warpAffine(st, M, (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
        sr = (ungrade_old(st) - 0.15 * lz) / 0.85
    else:
        import torch
        if MODEL is None: MODEL = load(0.7, '../clips/sr').to(memory_format=torch.channels_last)
        x = torch.from_numpy(rgb).permute(2, 0, 1)[None].to(memory_format=torch.channels_last)
        with torch.inference_mode(), torch.autocast('cpu', dtype=torch.bfloat16): y = MODEL(x).float().clamp(0, 1)[0].permute(1, 2, 0).numpy()
        sr = cv2.resize(y, (W, H), interpolation=cv2.INTER_AREA)
    return finish(sr, lz)
FLOW = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def between(a, b):                                              # half-way frame of two pictures (RGB 0..1) by optical flow
    ga = cv2.cvtColor((np.clip(a, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY); gb = cv2.cvtColor((np.clip(b, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)
    F = FLOW.calc(ga, gb, None); h, w = ga.shape; gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    wa = cv2.remap(a.astype(np.float32), gx - 0.5 * F[..., 0], gy - 0.5 * F[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    wb = cv2.remap(b.astype(np.float32), gx + 0.5 * F[..., 0], gy + 0.5 * F[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return 0.5 * wa + 0.5 * wb
def save(path, v): cv2.imwrite(path, cv2.cvtColor((np.clip(v, 0, 1) * 255 + 0.5).astype(np.uint8), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 95])
os.makedirs('v3/card', exist_ok=True)
n0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0; n1 = int(sys.argv[3]) if len(sys.argv) > 3 else N
dset = set(DUP); done = 0
for n, j, kk, kind in JOBS[n0:n1]:
    out = f'v3/card/c{n:05d}.jpg'
    if os.path.exists(out) or kind == 'cov': continue
    if kk in dset and kk - 1 >= 0:                              # a (nearly) repeated source frame: the moment between its neighbours,
        v = between(make(kk - 1, j), make(kk + 1, j))               # moved half way along the motion (no ghosting on a fast hand)
    else: v = make(kk, j)
    save(out, v); done += 1
    if done % 300 == 0: print(n, '/', N, flush=True)
print('CARDDONE', n0, n1, flush=True)
