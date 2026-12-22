# gestures.py pose.npz words.json [offset_s] : every hand lift in a take, and the word it lands on (MTG, 4 Dec 2026: "better hands")
# pose.npz from motion.py (25 fps). A lift is a wrist that rises clearly above its own resting height (median over the take).
# For each lift: start, peak, end, how high (in torso lengths), and the word spoken at its peak. A lift that peaks in a pause or
# on a small word (a, the, of, to, and, or, it's) fails, so does any wrist speed above 6x its median (a snap).
import sys, json, numpy as np
P = np.load(sys.argv[1])['P']; W = json.load(open(sys.argv[2])); off = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
W = [[w, a - off, b - off] for w, a, b in W]
FPS = 25; SMALL = {'a', 'the', 'of', 'to', 'and', 'or', "it's", 'in', 'at', 'as', 'but', 'from'}
torso = np.nanmedian(np.abs((P[:, 23, 1] + P[:, 24, 1]) / 2 - (P[:, 11, 1] + P[:, 12, 1]) / 2))
def word_at(t):
    for w, a, b in W:
        if a - 0.12 <= t <= b + 0.12: return w
    return None
bad = 0
for name, k in (('left', 15), ('right', 16)):
    y = P[:, k, 1].copy(); v = P[:, k, 2]
    y[v < 0.5] = np.nan
    rest = np.nanmedian(y); h = (rest - y) / torso            # height above rest, torso lengths (image y grows down)
    sp = np.abs(np.diff(np.nan_to_num(y, nan=rest))) / torso * FPS; med = np.median(sp) + 1e-6
    snaps = np.where(sp > 6 * med * 3)[0]
    up = np.nan_to_num(h) > 0.18; i = 0
    while i < len(up):
        if not up[i]: i += 1; continue
        j = i
        while j < len(up) and up[j]: j += 1
        if j - i >= 4:
            pk = i + int(np.nanargmax(h[i:j])); t = pk / FPS; w = word_at(t)
            ok = w is not None and w.lower().strip(".,?:'") not in SMALL
            bad += not ok
            print(f'{name:5s} lift {i/FPS:5.2f}-{j/FPS:5.2f}s peak {t:5.2f}s height {h[pk]:.2f} on {w!r:14s} {"ok" if ok else "FAIL"}')
        i = j
    if len(snaps): print(f'{name:5s} fast moves at', ', '.join(f'{s/FPS:.2f}s' for s in snaps[:8]))
print('FAILS', bad)
