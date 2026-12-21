"""Parity's own 2FA screens for the phone in MTG's 2FA tutorial, from Parity's 53 second video (the one this tutorial replaces).

  python3 screens.py SOURCE.mp4 OUT_DIR [t1,t2,...]

Crops the phone screen (680 x 1460 at x 200, y 380 of the 1080 x 1920 source), masks what must not show, scales it to the stage's
screen (624 x 1340) and writes OUT_DIR/fNNNN.jpg, one per source frame (30 fps, NNNN = frame number). With times, only those frames
(for checks). MASKS (source seconds, crop pixels) hide Parity's demo account: the name, the email address, the dashboard balance,
the QR code, the setup key and the eight backup codes (MTG's rule: hide all personal and sensitive data in every frame; a balance
must never look like MTG's). The six-digit code stays visible: it is the step being taught, and it expires in thirty seconds."""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageFilter

CROP = (200, 380, 680, 1460)          # x, y, w, h in the source
OUT_W, OUT_H = 624, 1340
FPS = 30
# (from s, to s, (x0, y0, x1, y1) in crop pixels, blur radius)
SIDE = lambda y0, y1: [(0, y0, 38, y1), (642, y0, 680, y1)]
MASKS = [
    (9.30, 11.30, (90, 462, 600, 528), 9),                     # the email address on Log in to Parity
    (10.90, 49.85, (528, 100, 652, 162), 9),                   # the account name in Parity's top bar
    (14.90, 17.45, (0, 172, 680, 502), 12),                    # ... above Confirm your email
    (19.38, 22.50, (0, 172, 680, 368), 12), (25.85, 30.20, (0, 172, 680, 368), 12),      # ... above the QR code window
    (34.55, 36.98, (0, 172, 680, 488), 12),                    # ... above the six-digit code window
    (36.65, 43.00, (0, 172, 680, 340), 12),                    # ... above the backup codes window
    (17.30, 19.75, (128, 198, 214, 242), 8), (17.30, 19.75, (48, 462, 196, 512), 8),   # "To Alex", "Hello Alex," in the email
    (19.38, 22.50, (196, 680, 484, 970), 9), (25.85, 30.20, (196, 680, 484, 970), 9),  # the QR code
    (19.38, 22.50, (40, 1046, 640, 1114), 9), (25.85, 30.20, (40, 1046, 640, 1114), 9),  # the setup key
    (25.42, 26.25, (140, 440, 540, 850), 10),                  # the QR code in the camera
    (31.95, 33.92, (146, 280, 430, 342), 9), (31.95, 33.92, (36, 392, 470, 458), 9),   # Account (email) and Your key
    (33.84, 34.95, (44, 306, 270, 352), 8),                    # the email address in Google Authenticator
    (36.65, 43.00, (58, 626, 624, 994), 10),                   # the eight backup codes
]
# Parity's dashboard (a demo name and balance) shows for under a second between Log in and the 2FA pop-up: those frames are replaced
# by a crossfade from the last Log in frame to the first full pop-up frame, so the balance never appears (source frame numbers)
TRANS = [(326, 354)]
for a, b, _, _ in MASKS:
    assert a < b
SIDES = [(a, b, r, rad) for a, b, (x0, y0, x1, y1), rad in MASKS if x0 == 0 and x1 == 680 and y1 < 600
         for r in SIDE(y1, 1300 if y1 < 400 else 1300)]


def frames(src):
    x, y, w, h = CROP
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'crop={w}:{h}:{x}:{y}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         stdout=subprocess.PIPE)
    n = w * h * 3; k = 0
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield k, Image.frombuffer('RGB', (w, h), b, 'raw', 'RGB', 0, 1); k += 1


def mask(im, t):
    for a, b, (x0, y0, x1, y1), rad in MASKS + SIDES:
        if a <= t <= b:
            reg = im.crop((x0, y0, x1, y1))
            # blur twice and soften the contrast a little, so text cannot be read back from the blur
            reg = reg.filter(ImageFilter.GaussianBlur(rad)).filter(ImageFilter.GaussianBlur(rad))
            im.paste(reg, (x0, y0))
    return im


if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    only = set(round(float(t) * FPS) for t in sys.argv[3].split(',')) if len(sys.argv) > 3 else None
    os.makedirs(out, exist_ok=True); done = 0
    for k, im in frames(src):
        if only is not None and k not in only: continue
        im = mask(im.copy(), k / FPS).resize((OUT_W, OUT_H), Image.LANCZOS)
        im.save(os.path.join(out, f'f{k:04d}.jpg'), quality=88); done += 1
    for ka, kb in TRANS:
        pa, pb = (os.path.join(out, f'f{k:04d}.jpg') for k in (ka, kb))
        if not (os.path.exists(pa) and os.path.exists(pb)): continue
        A, B = Image.open(pa).convert('RGB'), Image.open(pb).convert('RGB')
        for k in range(ka + 1, kb):
            q = (k - ka) / (kb - ka); q = q * q * (3 - 2 * q)
            Image.blend(A, B, q).save(os.path.join(out, f'f{k:04d}.jpg'), quality=88)
    print('wrote', done, 'frames to', out)
