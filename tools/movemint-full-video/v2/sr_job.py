# v2 card frames: every output frame of Scott's talk, cropped to 4:5 (no white wall), sharpened 4x (Real-ESRGAN general x4v3, bf16),
# blended with a little of the plain upscale for natural skin, lightly graded. Writes v2/card/c%05d.jpg (940x1175), one per output frame.
import sys, os, json, numpy as np, torch, cv2
from PIL import Image
sys.path.insert(0, '../clips/sr'); from srvgg import load
torch.set_num_threads(int(os.environ.get('THREADS', '3')))
E = json.load(open('edl.json')); SEGS = E['segs']; SP = E['speed']; T = E['T']
F = json.load(open('v2/faces.json')); W, H = 940, 1175
def crops():
    out = []
    for i, (o0, a, b, k) in enumerate(SEGS):
        fs = [r for r in F if a - 0.01 <= r[0] <= b + 0.01 and r[1] is not None]
        crown = min(r[2] - 0.07 * r[4] for r in fs); cx = float(np.median([r[1] + r[3] / 2 for r in fs]))
        z = 1.05 if i % 2 == 0 else 1.12; h = 450 / z; w = 360 / z          # a slight base zoom puts his eyes near the upper third
        x0 = min(max(cx - w / 2, 0), 360 - w)
        y0 = 640 - 450 / 1.05 + (450 / 1.05 - h) * 0.4
        y0 = min(y0, crown - 0.06 * h); y0 = max(0.0, min(y0, 640 - h))
        out.append((x0, y0, w, h))
    return out
CR = crops(); json.dump(CR, open('v2/crops.json', 'w'))
m = load(0.7, '../clips/sr').to(memory_format=torch.channels_last)
cap = cv2.VideoCapture('src/in.mp4'); FPS = 30.0; cur_i = -1; cur = None
def frame(idx):
    global cur_i, cur
    if idx < cur_i: cap.set(cv2.CAP_PROP_POS_FRAMES, idx); cur_i = idx - 1
    while cur_i < idx:
        ok, f = cap.read(); cur_i += 1
        if ok: cur = f
    return cur
os.makedirs('v2/card', exist_ok=True)
N = int(round(T * FPS)); last = None
for n in range(N):
    out = f'v2/card/c{n:05d}.jpg'
    t = n / FPS; si = max(i for i, s in enumerate(SEGS) if s[0] <= t + 1e-6)
    o0, a, b, k = SEGS[si]; s = min(b - 0.5 / FPS, a + (t - o0) * SP); idx = int(round(s * FPS))
    key = (idx, si)
    if os.path.exists(out): continue
    if key == last and os.path.exists(f'v2/card/c{n - 1:05d}.jpg'):
        os.link(f'v2/card/c{n - 1:05d}.jpg', out); continue
    x0, y0, w, h = CR[si]; img = frame(idx)
    # exact crop with sub-pixel offset: warp to a 4x grid before the model, so every segment feeds the model the same thing
    M = np.float32([[1, 0, -x0], [0, 1, -y0]]); iw, ih = int(round(w)), int(round(h))
    raw = cv2.warpAffine(img, M, (iw, ih), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    rgb = cv2.cvtColor(raw, cv2.COLOR_BGR2RGB).astype(np.float32) / 255
    x = torch.from_numpy(rgb).permute(2, 0, 1)[None].to(memory_format=torch.channels_last)
    with torch.inference_mode(), torch.autocast('cpu', dtype=torch.bfloat16): y = m(x).float().clamp(0, 1)[0].permute(1, 2, 0).numpy()
    sr = cv2.resize(y, (W, H), interpolation=cv2.INTER_AREA)
    lz = cv2.resize(rgb, (W, H), interpolation=cv2.INTER_LANCZOS4)
    v = 0.85 * sr + 0.15 * lz
    v = v * np.array([0.972, 1.0, 1.012], np.float32)                       # calm the pink skin a little
    g = v.mean(2, keepdims=True); v = g + (v - g) * 0.94                    # a touch less saturation
    v = (v - 0.5) * 1.04 + 0.5 + 0.004                                      # a touch more contrast
    cv2.imwrite(out, cv2.cvtColor((np.clip(v, 0, 1) * 255 + 0.5).astype(np.uint8), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 95])
    last = key
    if n % 300 == 0: print(n, '/', N, flush=True)
print('SRDONE', N, flush=True)
