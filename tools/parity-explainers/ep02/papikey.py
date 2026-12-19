"""Papi's clips, cut out: python3 papikey.py CLIP.mp4 OUTDIR [MASK.mp4] [--size N]  ->  OUTDIR/0000.webp ... (RGBA, every frame, 24 fps)

The clips are HeyGen Video 1 from key frames on flat magenta (#FF00FF). Two ways to the alpha:
  * magenta clips: the key is "how magenta is this pixel", m = min(R, B) - G. Magenta sits near 220, Papi below 40 (teal skin, navy hair,
    yellow face, black suit, pink tongue: nothing of his is magenta). Alpha falls smoothly from 150 to 70.
  * clips where the model changed the background (green, red, black, teal; or a zoom): HeyGen's background removal mask (MASK.mp4, grey).
Then the soft edge is cleaned: the background colour behind the edge is estimated from the frame itself (a blurred plate of the pixels the
alpha calls background) and taken out of every half-transparent pixel (F = (I - (1 - a) * B) / a), so no magenta, green or red rim is left."""
import os, subprocess, sys
import numpy as np, cv2
from PIL import Image
av = [x for x in sys.argv[1:] if x not in ('--largest', '--nored')]
if '--size' in av: k = av.index('--size'); av = av[:k] + av[k + 2:]
args = av
src, out = args[0], args[1]
mask = args[2] if len(args) > 2 else None
SIZE = int(sys.argv[sys.argv.index('--size') + 1]) if '--size' in sys.argv else 1080
os.makedirs(out, exist_ok=True)
W = H = 1080
def frames(path, pix, ch):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', pix, '-'], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H * ch)
        if len(b) < W * H * ch: return
        yield np.frombuffer(b, np.uint8).reshape(H, W, ch) if ch > 1 else np.frombuffer(b, np.uint8).reshape(H, W)
ms = frames(mask, 'gray', 1) if mask else None
i = 0
for fr in frames(src, 'rgb24', 3):
    f = fr.astype(np.float32)
    if ms is not None:
        mk = next(ms, None)
        if mk is None: break
        a = mk.astype(np.float32) / 255.0
        a = np.clip((a - 0.04) / 0.92, 0, 1)
    else:
        m = np.minimum(f[..., 0], f[..., 2]) - f[..., 1]
        a = np.clip((150.0 - m) / 80.0, 0, 1)
    if '--nored' in sys.argv:                # a red prop the model drew (confetti) touching his hand: Papi has nothing red outside his mouth
        R_, G_, B_ = f[..., 0], f[..., 1], f[..., 2]
        red = (R_ > 170) & (G_ < 140) & (B_ < 130) & (R_ - G_ > 70)
        a = a * (1 - cv2.dilate(red.astype(np.uint8), np.ones((5, 5), np.uint8)))
    if '--largest' in sys.argv:              # keep Papi only: the largest shape in the alpha (a stray prop the model drew is dropped)
        n_, lab, st, _ = cv2.connectedComponentsWithStats((a > 0.3).astype(np.uint8), 8)
        if n_ > 2:
            big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
            keep = cv2.dilate((lab == big).astype(np.uint8), np.ones((9, 9), np.uint8))
            a = a * keep
    # the background behind the edge: a blurred plate of the clear background pixels
    bgw = (a < 0.02).astype(np.float32)
    k = 61
    num = cv2.blur(f * bgw[..., None], (k, k)); den = cv2.blur(bgw, (k, k))[..., None]
    plate = num / np.maximum(den, 1e-3)
    far = den[..., 0] < 1e-3
    if far.any(): plate[far] = np.median(f[a < 0.02], axis=0) if (a < 0.02).any() else plate[far]
    edge = (a > 0.02) & (a < 0.98)
    ae = np.maximum(a, 0.25)[..., None]
    un = np.clip((f - (1 - ae) * plate) / ae, 0, 255)
    f[edge] = un[edge]
    rgba = np.dstack([f, a * 255]).astype(np.uint8)
    im = Image.fromarray(rgba, 'RGBA')
    if SIZE != W: im = im.resize((SIZE, SIZE), Image.LANCZOS)
    im.save(os.path.join(out, f'{i:04d}.webp'), quality=88, method=4)
    i += 1
print(os.path.basename(src), i, 'frames', 'mask' if mask else 'magenta key')
