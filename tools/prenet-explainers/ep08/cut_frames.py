"""Promo 2: the V3 take had a stray "A" sound in the pause after "lives" (32.88 to 33.15 s). voice.wav drops 32.72 to 33.32 s
(0.6 s of the pause), so the avatar frames drop the same 18 frames (30 fps) and the 4 frames around the join are blended.
  python3 cut_frames.py stage/av      (after frames.sh; renumbers the frames in place, prints the new count)"""
import os, sys
from PIL import Image
D = sys.argv[1]; A, B = round(32.72 * 30), round(33.32 * 30)
fs = sorted(f for f in os.listdir(D) if f.startswith('f') and f.endswith('.jpg'))
keep = [f for i, f in enumerate(fs) if not (A <= i < B)]
tmp = [os.path.join(D, 'k' + f) for f in keep]
for f, t in zip(keep, tmp): os.rename(os.path.join(D, f), t)
for f in fs:
    p = os.path.join(D, f)
    if os.path.exists(p): os.remove(p)
for i, t in enumerate(tmp): os.rename(t, os.path.join(D, f'f{i:05d}.jpg'))
p = Image.open(os.path.join(D, f'f{A - 3:05d}.jpg')).copy(); q = Image.open(os.path.join(D, f'f{A + 2:05d}.jpg')).copy()
for k, i in enumerate(range(A - 2, A + 2)): Image.blend(p, q, (k + 1) / 5).save(os.path.join(D, f'f{i:05d}.jpg'), quality=95)
print(len(keep))
