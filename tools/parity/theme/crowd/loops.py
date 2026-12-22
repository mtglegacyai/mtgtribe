"""The crowd background's three silent loops, from the game video's own clean shots (no words on them). python3 loops.py SHOTS OUT
   SHOTS holds b.mp4 (Papi and the fans hold their breath), a.mp4 (the ball in the air), c.mp4 (it drops in), f.mp4 (everybody erupts).
   phone: one tall picture. left and right: the two sides of a wide screen, cut so the ball drops on the right as Papi jumps on the left."""
import subprocess, sys, os
import cv2, numpy as np
S, O = sys.argv[1], sys.argv[2]
os.makedirs(O, exist_ok=True)
X = .5                                                                    # every join, the loop's own too, is a half second fade
FANS = 'crop=600:1050:480:330'                                              # Papi's friend and the fans in front of her
PAPI = 'crop=660:1155:0:190'                                                # Papi himself, with room for his jump
# (shot, source start, source length, seconds on screen, crop, backwards)
CUTS = {
  'phone': [('b', .6, 2.5, 3.2, '', 0), ('c', .75, 2.35, 2.9, '', 0), ('f', 0, 5.1, 6.4, '', 0)],
  'left':  [('b', .3, 3.2, 4.2, PAPI, 0), ('f', 0, 5.1, 6.4, PAPI, 0), ('f', 2.3, 2.8, 3.4, PAPI, 1)],
  'right': [('a', 2.2, 2.75, 3.3, '', 0), ('c', .3, 3.2, 4.1, '', 0), ('f', .75, 4.35, 6.6, FANS, 0)],
}
W, H = 720, 1260
GRADE = ("eq=saturation=1.04:contrast=1.03:gamma=.96,colorbalance=rs=-.05:bs=.07:rm=-.02:bm=.03")   # a touch of Parity's navy in the shadows

# the camera flashes in the celebration (single white frames): right in a film, tiring in a loop. Each keeps its own sharp picture and takes the
# light of the frames beside it, tone by tone, in tiles (a flash lights the front rows more than the stands)
FLASH = {'f': [26, 33, 38, 60, 76, 90, 110, 120]}

def curve(src, ref):
    cs = np.cumsum(np.bincount(src.ravel(), minlength=256)) / src.size; cr = np.cumsum(np.bincount(ref.ravel(), minlength=256)) / ref.size
    return np.interp(cs, cr, np.arange(256)).astype(np.float32)

def unflash(im, p, q, gx=4, gy=7):
    h, w = im.shape[:2]; out = np.zeros(im.shape, np.float32); wt = np.zeros((h, w, 1), np.float32); th, tw = h/gy, w/gx
    for j in range(gy):
        for i in range(gx):
            y0, y1, x0, x1 = int(max(0, (j-.75)*th)), int(min(h, (j+1.75)*th)), int(max(0, (i-.75)*tw)), int(min(w, (i+1.75)*tw))
            t = np.stack([curve(im[y0:y1, x0:x1, c], np.concatenate([p[y0:y1, x0:x1, c], q[y0:y1, x0:x1, c]])) [im[y0:y1, x0:x1, c]] for c in range(3)], -1)
            g = np.outer(np.exp(-((np.arange(y0, y1)-(j+.5)*th)/(.6*th))**2), np.exp(-((np.arange(x0, x1)-(i+.5)*tw)/(.6*tw))**2)).astype(np.float32)[..., None]
            out[y0:y1, x0:x1] += t*g; wt[y0:y1, x0:x1] += g
    return np.clip(out/wt, 0, 255).astype(np.uint8)

def shot(c):
    v = cv2.VideoCapture(f'{S}/{c}.mp4'); fr = []
    while True:
        ok, im = v.read()
        if not ok: break
        fr.append(im)
    for n in FLASH.get(c, []): fr[n] = unflash(fr[n], fr[n-1], fr[n+1])
    return fr

def piece(job):
    """one shot at its slower speed, 30 pictures a second. Between two real frames the new one is moved along the picture's own motion; where that
    motion is too fast to follow (Papi's jump and landing) the nearest real frame stands instead, so no face ever smears."""
    name, i, c, s, n, d, crop, rev = job; cv2.setNumThreads(1); fr = shot(c); out = f'{O}/{name}-{i}.mp4'
    if crop:
        cw, ch, cx, cy = map(int, crop.split('=')[1].split(':')); fr = [f[cy:cy+ch, cx:cx+cw] for f in fr]
    h, w = fr[0].shape[:2]; k = max(W/w, H/h); nw, nh = round(w*k), round(h*k); x, y = (nw-W)//2, (nh-H)//2
    a0, a1 = int(s*24), min(len(fr)-1, int((s+n)*24)+1); R = {j: cv2.resize(fr[j], (nw, nh), interpolation=cv2.INTER_LANCZOS4)[y:y+H, x:x+W] for j in range(a0, a1+1)}
    gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST); gap = {}
    wp = lambda im, f, k: cv2.remap(im, gx + k*f[..., 0], gy + k*f[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '12', '-threads', '1',
                          '-preset', 'veryfast', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    N = round(d*30); real = 0
    for t in range(N):
        u = t/(N-1); u = s*24 + (1-u if rev else u)*n*24; u = min(u, a1); j = min(int(u), a1-1); f = u-j
        if j not in gap:
            A, B = (cv2.cvtColor(R[z], cv2.COLOR_BGR2GRAY) for z in (j, j+1)); ab, ba = dis.calc(A, B, None), dis.calc(B, A, None)
            e = np.abs(wp(R[j], ba, .5).astype(np.int16) - wp(R[j+1], ab, .5)).max(-1); e = cv2.blur(np.minimum(e, 90).astype(np.float32), (41, 41))
            gap[j] = (ab, ba, float(np.percentile(e, 98)))
            for z in [z for z in gap if abs(z-j) > 2]: del gap[z]
        ab, ba, e = gap[j]
        if f < .06 or f > .94 or e > 70: im = R[j + (f >= .5)]; real += 1
        else: im = cv2.addWeighted(wp(R[j], ba, f), 1-f, wp(R[j+1], ab, 1-f), f, 0)
        p.stdin.write(im.tobytes())
    p.stdin.close(); assert p.wait() == 0
    return name, i, out, d, f'{name}-{i} {c}: {real} of {N} real frames'

def join(name, parts):
    # the last join is the loop: the first shot is laid once more at the end, then the loop is cut from the middle of the first fade to the same moment later
    files = [o for o, _ in parts] + [parts[0][0]]; ds = [d for _, d in parts] + [parts[0][1]]
    fc = ''.join(f'[{i}:v]settb=AVTB,fps=30[v{i}];' for i in range(len(files))); cur, t = 'v0', ds[0]
    for i in range(1, len(files)):
        fc += f'[{cur}][v{i}]xfade=transition=fade:duration={X}:offset={t-X:.4f}[x{i}];'; cur = f'x{i}'; t += ds[i] - X
    loop = sum(ds[:-1]) - X * (len(files) - 1); a = 1.0
    fc += f'[{cur}]trim={a}:{a+loop:.4f},setpts=PTS-STARTPTS,{GRADE}[out]'
    cmd = ['ffmpeg', '-v', 'error', '-y']
    for f in files: cmd += ['-i', f]
    subprocess.run(cmd + ['-filter_complex', fc, '-map', '[out]', '-an', '-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', f'{O}/{name}.mp4'], check=True)
    print(name, round(loop, 2), 's')

if __name__ == '__main__':
    from multiprocessing import Pool
    want = sys.argv[3:] or list(CUTS); jobs = [(n, i, *c) for n in want for i, c in enumerate(CUTS[n])]; got = {}
    with Pool(4) as pool:
        for name, i, out, d, note in pool.imap_unordered(piece, jobs, chunksize=1): got[name, i] = (out, d); print(note, flush=True)
    for n in want: join(n, [got[n, i] for i in range(len(CUTS[n]))])
