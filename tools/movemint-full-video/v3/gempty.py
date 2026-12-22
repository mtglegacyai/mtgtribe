# usage: python3 v3/gempty.py <scene> [video or -] [threshold %, default 0.35]   how full the card is, frame by frame, for one graphic (default v2/g/out/<scene>.mp4).
# The video starts at t0-0.3 (as r.js frames / build_v2.sh gfx make it). Prints every run of 4+ frames where the card holds almost
# nothing but its background between t0+0.15 and t1 (the dissolve reaches 60% at about t0+0.15), and the detail curve per 0.25 s.
import sys, json, subprocess, numpy as np, cv2
sc = sys.argv[1]; path = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] != '-' else f'v2/g/out/{sc}.mp4'
TL = json.load(open('tl.json')); g = [x for x in TL['gr'] if x['id'] == sc][0]
W, H = 940, 1175
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-vf', 'scale=470:588', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
det = []
while True:
    b = p.stdout.read(470 * 588)
    if len(b) < 470 * 588: break
    f = np.frombuffer(b, np.uint8).astype(np.float32)
    f = f.reshape(588, 470); bl = cv2.GaussianBlur(f, (0, 0), 12)
    det.append(float((np.abs(f - bl) > 10).mean() * 100))
det = np.array(det); t = g['t0'] - 0.3 + np.arange(len(det)) / 30
thr = float(sys.argv[3]) if len(sys.argv) > 3 else 0.35
low = (det < thr) & (t >= g['t0'] + 0.15) & (t <= g['t1'])
runs, i = [], 0
while i < len(low):
    if low[i]:
        j = i
        while j < len(low) and low[j]: j += 1
        if j - i >= 4: runs.append((round(float(t[i]), 2), round(float(t[j - 1]), 2), j - i))
        i = j
    else: i += 1
print(f'{sc}: t0 {g["t0"]} t1 {g["t1"]} frames {len(det)}; detail % min {det.min():.2f} median {np.median(det):.2f}')
print('  EMPTY runs (start, end, frames):', runs if runs else 'none')
print('  curve:', ' '.join(f'{t[k]:.2f}:{det[k]:.1f}' for k in range(0, len(det), 8)))
