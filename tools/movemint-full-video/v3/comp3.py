# v2 compositor: builds every frame of the main part (before the signature ending) and pipes it to ffmpeg, which burns the captions
# (libass) and adds the mix. Layers: background frame, the 4:5 card (Scott, or a graphic with a soft zoom dissolve), the gold rim,
# the chapter title (rises in, the old one lifts away), the link pill with a light sweep, the pointing hand.
# QA round 2 (30 Nov 2026): frame-exact seeks, smoothstep dissolves, and at the very end the card, rim, brand line and credit leave with
# the other overlays, so the ending fades in over a bare background (no text over Scott's face).
# QA round (30 Nov 2026): one graphic can hand straight over to the next (burn to wallet), the pill keeps its whole glow, the title,
# pill, hand and credit lift away in the last half second so only the card crossfades into the ending, colours encoded and tagged BT.709.
# QA round 3 (1 Dec 2026): a graphic fades in from Scott in two stages, so an icon never lands on his face: first Scott softens into
# the graphic's own empty background (its first frame), then the graphic's first element comes in over that background.
# usage: python3 v3/comp3.py [t_from t_to out.mp4]   (a part, for previews; default the whole main part to v3/main.mp4)
import json, subprocess, sys, os, numpy as np, cv2
FV = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(FV)
L = json.load(open('v2/layout.json')); C = L['card']; CX, CY, CWd, CHt = C['x'], C['y'], C['w'], C['h']
TL = json.load(open('tl.json')); T = TL['T']; G = TL['gr']; TT = TL['titles']; HE = TL['hookEnd']; FPS = 30
a0 = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0; a1 = float(sys.argv[2]) if len(sys.argv) > 2 else T
OUT = sys.argv[3] if len(sys.argv) > 3 else 'v3/main.mp4'; AUDIO = os.environ.get('AUDIO', 'v3/main_mix.wav')
def rgba(p): im = cv2.imread(p, cv2.IMREAD_UNCHANGED); return cv2.cvtColor(im, cv2.COLOR_BGRA2RGBA).astype(np.float32) / 255
cl = lambda x, a=0.0, b=1.0: min(b, max(a, x))
eo = lambda x: 1 - (1 - cl(x)) ** 3
eio = lambda x: (4 * cl(x) ** 3) if cl(x) < .5 else 1 - (-2 * cl(x) + 2) ** 3 / 2
sst = lambda x: cl(x) * cl(x) * (3 - 2 * cl(x))                                # smoothstep: a gentler, more even blend (QA round 2)
BG = cv2.imread('v2/ov/frame.png', cv2.IMREAD_COLOR)[:, :, ::-1].copy()          # RGB uint8
BG2 = cv2.imread('v3/frame_clean.png', cv2.IMREAD_COLOR)[:, :, ::-1].copy()     # the set with nothing on it (no brand line, credit or glow)
PAD = 40                                                                          # pill.png has 40 px of room above and below for its glow
OUT0, OUT1 = T - 0.60, T - 0.35                                                   # everything (card, rim, titles, pill, brand, credit) leaves together,
                                                                                  # so the ending crossfades in over a bare background (QA round 2)
RIM = rgba('v2/ov/rim.png'); ry0, ry1 = CY - 30, CY + CHt + 30; RIM = RIM[ry0:ry1]
HOLE = rgba('v2/ov/hole.png')[CY:CY + CHt, CX:CX + CWd, 3:4]                      # rounded card mask (anti-aliased)
TY = L['title']['y']; TIT = [rgba(f'v2/ov/t{i:02d}.png') for i in range(len(TT))]; HOOK = rgba('v2/ov/hook.png')
PY = L['pill']['y']; PILL = rgba('v2/ov/pill.png'); PM = rgba('v2/ov/pmask.png')[:, :, 3]; HAND = rgba('v2/ov/hand.png')
PJ = json.load(open('v2/ov/pill.json'))
yy, xx = np.mgrid[0:PILL.shape[0], 0:PILL.shape[1]].astype(np.float32)
def over(dst, src, x, y, alpha=1.0):                                               # straight-alpha RGBA over RGB uint8, in place
    h, w = src.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(dst.shape[1], x + w), min(dst.shape[0], y + h)
    if x1 <= x0 or y1 <= y0 or alpha <= 0.002: return
    s = src[y0 - y:y1 - y, x0 - x:x1 - x]; a = s[:, :, 3:4] * alpha; d = dst[y0:y1, x0:x1].astype(np.float32)
    dst[y0:y1, x0:x1] = (d * (1 - a) + s[:, :, :3] * 255 * a + 0.5).astype(np.uint8)
class Seq:                                                                          # reads frames of a video in order
    def __init__(s, path, w, h, start_frame=0):
        s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{max(0.0, (start_frame - 0.5) / FPS):.6f}', '-i', path, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, bufsize=10 ** 8)   # half a frame early: never skips the first frame
        s.w, s.h, s.n, s.last = w, h, 0, None
    def read(s):
        b = s.p.stdout.read(s.w * s.h * 3)
        if len(b) == s.w * s.h * 3: s.last = np.frombuffer(b, np.uint8).reshape(s.h, s.w, 3)
        return s.last
    def close(s): s.p.stdout.close(); s.p.kill()
def zoom(img, z, blur=0.0):                                                         # centred zoom (z>1 enlarges), optional soft blur
    if abs(z - 1) > 1e-3:
        h, w = img.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h * 0.45), 0, z); img = cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if blur > 0.3: img = cv2.GaussianBlur(img, (0, 0), blur)
    return img
TIN, TOUT = 0.48, 0.42                                                              # graphic in / out dissolve lengths (s)
def gweight(t, g):
    if t < g['t0'] - 0.22 or t > g['t1'] + 0.22: return 0.0
    if t < g['t0'] + TIN - 0.22: return sst((t - (g['t0'] - 0.22)) / TIN)
    if t > g['t1'] - TOUT + 0.22: return 1 - sst((t - (g['t1'] - TOUT + 0.22)) / TOUT)
    return 1.0
BG0 = {}
def bg0(gid):                                                                       # the graphic's empty background (its first frame)
    if gid not in BG0:
        b = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'v2/g/out/{gid}.mp4', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
        BG0[gid] = np.frombuffer(b, np.uint8).reshape(CHt, CWd, 3)
    return BG0[gid]
def title_layers(t):                                                                # (image, alpha, dy) for the title zone
    starts = [0.0] + [s for s, d in TT]; imgs = [HOOK] + TIT
    k = max(i for i, s in enumerate(starts) if s <= t + 1e-6); dt = t - starts[k]
    if k > 0 and dt < 0.6:                                                          # the old title lifts away first, then the new one rises in
        out = []
        if dt < 0.2: out.append((imgs[k - 1], 1 - eio(dt / 0.2), -26 * eio(dt / 0.2)))
        q = (dt - 0.16) / 0.42
        if q > 0: out.append((imgs[k], eo(q) ** 1.3, 38 * (1 - eo(q))))
        return out
    return [(imgs[k], 1.0, 0.0)]
def main():
    f0, f1 = int(round(a0 * FPS)), int(round(a1 * FPS))
    talk = Seq(os.environ.get('CARD', 'v3/card_talk.mp4'), CWd, CHt, f0); gs = {}
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-',
                            '-ss', f'{a0:.4f}', '-t', f'{a1 - a0:.4f}', '-i', AUDIO,
                            '-vf', f"setpts=PTS+{a0:.4f}/TB,subtitles=v2/captions.ass:fontsdir=fonts,setpts=PTS-STARTPTS,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
                            '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', os.environ.get('PRESET', 'slow'), '-crf', os.environ.get('CRF', '16'),
                            '-tune', 'film', '-r', str(FPS), '-g', '60', '-keyint_min', '30', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
    for n in range(f0, f1):
        t = n / FPS; tk = talk.read(); ow = 1 - sst((t - OUT0) / (OUT1 - OUT0))      # 1, then 0 in the last 0.25 s
        fr = BG.copy() if ow >= 0.999 else (BG * ow + BG2 * (1 - ow) + 0.5).astype(np.uint8)
        card = tk; wsum = 0; scott = True                                           # is what the card shows so far Scott alone?
        for g in G:
            w = gweight(t, g)
            if w <= 0:
                if g['id'] in gs and t > g['t1'] + 0.3: gs.pop(g['id']).close()
                continue
            if g['id'] not in gs:
                start = int(round((t - (g['t0'] - 0.3)) * FPS)); gs[g['id']] = Seq(f"v2/g/out/{g['id']}.mp4", CWd, CHt, max(0, start))
            gi = gs[g['id']].read()
            if w >= 0.999: card = gi
            elif scott and t < g['t0'] + TIN - 0.22:                                # Scott -> graphic (the whole fade-in): Scott softens into the empty background, then the graphic comes in
                tz = zoom(card, 1 + 0.035 * w, 5 * w); gz = zoom(gi, 1 + 0.03 * (1 - w), 4 * (1 - w)); bz = zoom(bg0(g['id']), 1 + 0.03 * (1 - w), 4 * (1 - w))
                q1, q2 = sst(w / 0.5), sst((w - 0.42) / 0.58)                          # Scott is under 5% before the first icon starts
                base = tz.astype(np.float32) * (1 - q1) + bz.astype(np.float32) * q1
                card = (base * (1 - q2) + gz.astype(np.float32) * q2 + 0.5).astype(np.uint8)
            else:                                                                   # soft zoom dissolve: what was there eases forward and softens, the graphic settles in
                tz = zoom(card, 1 + 0.035 * w, 5 * w); gz = zoom(gi, 1 + 0.03 * (1 - w), 4 * (1 - w))   # what was there: Scott, or the graphic before
                card = (tz.astype(np.float32) * (1 - w) + gz.astype(np.float32) * w + 0.5).astype(np.uint8)
            scott = False
        reg = fr[CY:CY + CHt, CX:CX + CWd]
        fr[CY:CY + CHt, CX:CX + CWd] = (reg * (1 - HOLE * ow) + card * HOLE * ow + 0.5).astype(np.uint8)
        over(fr, RIM, 0, ry0, ow)
        for img, a, dy in title_layers(t): over(fr, img, 0, int(round(TY + dy - 26 * (1 - ow))), a * ow)
        # pill with a light sweep every 6 s (0.9 s long), then the bouncing hand
        p = PILL.copy(); ph = (t % 6.0) / 0.9
        if ph < 1:
            pos = PJ['left'] - 120 + (PJ['right'] - PJ['left'] + 240) * eio(ph)
            band = np.exp(-(((xx + 0.45 * (yy - 86 - PAD)) - pos) / 46) ** 2) * PM * 0.42
            p[:, :, :3] = p[:, :, :3] * (1 - band[..., None]) + band[..., None]
        over(fr, p, 0, PY - PAD, ow)
        hx = int(round(PJ['left'] - 112 + 16 * (0.5 - 0.5 * np.cos(2 * np.pi * t / 0.8)))); hy = int(round((PJ['top'] + PJ['bottom']) / 2 - 50))
        over(fr, HAND, hx, hy, ow)
        enc.stdin.write(fr.tobytes())
        if n % 900 == 0: print('frame', n, f'{t:.1f}s', flush=True)
    enc.stdin.close(); enc.wait(); talk.close(); [s.close() for s in gs.values()]
    print('wrote', OUT)
if __name__ == '__main__': main()
