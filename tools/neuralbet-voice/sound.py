"""The soft sounds of the Neural Bet guide, made in code (MTG, 27 Dec 2026: "just an interesting sound ... related to this little robot here and this thing going around here ... these numbers that are changing, like
coins ... the volume must be soft"). No samples, no HeyGen, nothing to license.   python sound.py hero OUT.wav   |   python sound.py page VOICE.wav PAGE.json OUT.wav
Every sound sits on something that moves: small coins on every changing price, a chirp when the robot looks, the dial's slow tick, a warm chord on each line of the sum."""
import sys, json, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
SR = 44100; rng = np.random.default_rng(7); T = lambda d: np.arange(int(d * SR)) / SR
N = dict(D3=146.83, A3=220, D4=293.66, E4=329.63, Fs4=369.99, A4=440, B4=493.88, D5=587.33, E5=659.26, Fs5=739.99, A5=880, B5=987.77, D6=1174.66, E6=1318.51, Fs6=1479.98, A6=1760, B6=1975.53, D7=2349.32, E7=2637.02)
bp = lambda x, a, b, o=2: sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x); lp = lambda x, f, o=2: sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x); hp = lambda x, f, o=2: sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def ease(x, a=.002, b=.02): n, m = int(a * SR), int(b * SR); x = x.copy(); x[:n] *= np.sin(np.linspace(0, np.pi / 2, n)) ** 2; x[-m:] *= np.linspace(1, 0, m); return x
def coin(f, d=.9, v=1): t = T(d); return v * ease(sum(a * np.sin(2 * np.pi * f * r * t + p) * np.exp(-t / (d * k)) for r, a, k, p in ((1, 1, .26, 0), (1.004, .5, .22, 1), (2.76, .34, .11, .4), (5.40, .12, .05, 2)) if f * r < 17000))
def bell(f, d=1.6, v=1): t = T(d); return v * ease(sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / (d * k)) for r, a, k in ((1, 1, .3), (2, .28, .18), (3.01, .1, .1), (4.2, .05, .06))), .006, .05)
def pop(f=392, v=1): t = T(.22); return v * ease(np.sin(2 * np.pi * (f * t + f * .5 * .02 * (1 - np.exp(-t / .02)))) * np.exp(-t / .05) + .25 * np.sin(2 * np.pi * f * 2 * t) * np.exp(-t / .025), .003)
def chirp(a, b, d=.13, v=1): t = T(d); f = a + (b - a) * (1 - np.exp(-t / (d * .4))); ph = 2 * np.pi * np.cumsum(f) / SR; return v * ease(lp(np.sin(ph + .5 * np.sin(2 * ph)) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .7, 3200), .006, .03)
def slide(a, b, d=.7, v=1): t = T(d); f = a * (b / a) ** (t / d); ph = 2 * np.pi * np.cumsum(f) / SR; return v * ease((np.sin(ph) + .2 * np.sin(2 * ph)) * np.sin(np.pi * t / d) ** 1.4, .02, .05)
def whoosh(d=.7, lo=500, hi=2400, v=1):
    t = T(d); x = rng.standard_normal(len(t)); u = t / d; low, high = bp(x, lo * .7, lo * 1.8), bp(x, hi * .6, hi * 1.3); return v * ease((low * (1 - u) + high * u * .8) * np.sin(np.pi * u) ** 2.2, .02, .05)
def tick(f=2400, v=1): x = rng.standard_normal(int(.03 * SR)); return v * ease(bp(x, f * .8, f * 1.25) * np.exp(-T(.03)[:len(x)] / .005), .001, .008)
_ir = None
def room(x, wet=.22, d=1.5):
    global _ir
    if _ir is None: t = T(d); _ir = [lp(rng.standard_normal(len(t)), 4200) * np.exp(-t / (d * .22)) * np.minimum(1, t / .012) for _ in (0, 1)]; _ir = [i / np.sqrt(np.sum(i ** 2)) for i in _ir]
    return np.stack([x[:, c] + wet * fftconvolve(x[:, c], _ir[c])[:len(x)] for c in (0, 1)], 1)
def put(X, s, at, pan=0): i = int(at * SR); n = min(len(s), len(X) - i); g = (np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)); X[i:i + n, 0] += s[:n] * g[0]; X[i:i + n, 1] += s[:n] * g[1]
db = lambda v: 10 ** (v / 20)
def hero(out, L=14.8):
    """One turn of the home scene (13 seconds and its rest of 1.8), as a circle: its last sound rings into its first."""
    X = np.zeros((int((L + 4) * SR), 2)); P = [N[k] for k in ('D6', 'Fs6', 'A6', 'B6', 'E6', 'D7')]
    for i in range(1, 13): put(X, coin(P[(i * 2 + i // 3) % 6], .45, .15), i / 5, -.55)                       # the price on the left changes five times a second, the one on the right four
    for i in range(1, 11): put(X, coin(P[(i * 5 + 1) % 6] * .5, .5, .15), i / 4, .55)
    put(X, bell(N['A4'], 1.4, .34), 1, -.5); put(X, bell(N['D5'], 1.4, .34), 2, .5)                             # each ticket steps forward
    for t, a, b, p in ((.92, 430, 560, -.3), (1.32, 560, 470, -.4), (2.1, 470, 640, .3), (2.42, 640, 540, .4), (3.0, 500, 620, 0)): put(X, chirp(a, b, .12, .20), t, p)        # the robot looks left, right, at you
    for i, k in enumerate(('D5', 'A5')): put(X, bell(N[k], 1.8, .30), 2.85 + i * .09, 0)                       # 48 + 49 = 97
    for i, k in enumerate(('E6', 'B6')): put(X, coin(N[k], 1.5, .30), 5.65 + i * .11, .1)                      # one of them pays: a coin lands
    for i, k in enumerate(('D6', 'Fs6', 'A6')): put(X, coin(N[k], 1.3, .27), 8.25 + i * .13, -.25 + i * .25)     # the gap: three coins
    put(X, chirp(520, 780, .13, .22), 8.45, 0); put(X, chirp(700, 1040, .16, .22), 8.62, 0); put(X, bell(N['Fs5'], 1.8, .28), 8.85, 0)
    for i in range(int(L * 2)): put(X, tick(2300 if i % 2 else 1700, .24 if i % 2 else .20), i * .5 + .05, .25 * np.sin(i * .42))      # the dial, two soft ticks a second
    X = room(X); n = int(L * SR); Y = X[:n].copy(); r = X[n:2 * n]; Y[:len(r)] += r                              # what still rings after the turn is folded back to its start
    t = np.arange(n) / SR; w = lambda k, d: np.sin(2 * np.pi * k * t / L + d)                                   # a warm chord that breathes; whole turns only, so the circle closes
    for f, a, k, p in ((N['D4'], 1, 1, 0), (N['A4'], .7, 2, 1), (N['Fs4'], .55, 1, 2), (N['E5'], .28, 3, .5), (N['A3'], .8, 1, 4)):
        q = round(f * L); v = (np.sin(2 * np.pi * q / L * t) + .4 * np.sin(2 * np.pi * (q + 3) / L * t)) * (.6 + .4 * w(k, p)) * a * .10; Y[:, 0] += v * (1 + .25 * w(1, p)); Y[:, 1] += v * (1 - .25 * w(1, p))
    Y = np.concatenate([Y, Y[:int(.7 * SR)]])                                                                    # and the turn's first moment once more: the page fades one turn into the next there
    Y /= np.abs(Y).max(); sf.write(out, Y * db(-13), SR); print('hero', len(Y) / SR, 's')
# page 1: (line, the word it lands on, sound); the same words place the picture's moves in stage.js
CUES = {'what': [
    (0, 'Neural', lambda: chirp(480, 720, .15, .7)), (1, None, lambda: whoosh(.8, v=.5)), (1, 'Telegram', lambda: pop(494)), (2, 'YES', lambda: pop(587)), (2, 'NO', lambda: pop(440)), (2, 'one', lambda: pop(523)), (3, '$1.00', lambda: bell(N['A5'], 1.4, .7)),
    (4, 'lend', lambda: coins(4, .22)), (4, 'half', lambda: pop(392)), (4, 'yours', lambda: bell(N['D6'], 1.2, .6)), (5, 'Will', lambda: pop(494)), (5, '15', lambda: ticks(4)),
    (6, None, lambda: whoosh(.8, v=.5)), (7, '48', lambda: coin(N['D6'], .6, .5)), (8, '$1.00', lambda: coins(2, .1, ('E6', 'B6'))), (8, 'rises', lambda: slide(392, 784, .7, .3)), (9, 'falls', lambda: slide(587, 330, .7, .3)),
    (10, None, lambda: whoosh(.8, v=.5)), (11, '49', lambda: coin(N['E6'], .6, .5)), (12, '$1.00', lambda: coins(2, .1, ('E6', 'B6'))), (12, 'falls', lambda: slide(587, 330, .7, .3)),
    (14, '48', lambda: bell(N['D5'], 1.2, .6)), (14, '49', lambda: bell(N['Fs5'], 1.2, .6)), (14, '=', lambda: bell(N['A5'], 1.4, .6)), (15, 'both', lambda: pop(494)), (15, 'exchanges', lambda: pop(587)), (15, '$1.00', lambda: coins(2, .1, ('E6', 'B6'))),
    (16, '3', lambda: coins(3, .12, ('D6', 'Fs6', 'A6'))), (16, 'fees', lambda: pop(440)), (17, 'gain', lambda: bell(N['D6'], 1.6, .7)), (18, 'you', lambda: pop(587)), (18, 'share', lambda: pop(440)), (19, 'don', lambda: chirp(520, 760, .14, .6)),
    (20, None, lambda: coins(4, .22)), (20, 'digital', lambda: coins(4, .22)), (20, 'company', lambda: coins(4, .22)), (20, '$100', lambda: pop(523)), (21, 'yours', lambda: bell(N['D6'], 1.4, .7)), (22, 'amount', lambda: coins(3, .16, ('A5', 'D6', 'Fs6'))),
    (23, 'independent', lambda: pop(523)), (23, 'not', lambda: pop(392)), (24, 'prices', lambda: pop(494)), (25, None, lambda: chirp(520, 820, .15, .6)), (25, 'works', lambda: bell(N['A5'], 1.8, .6))]}
def coins(n, gap, k=('D6', 'Fs6', 'A6', 'E6')):
    X = np.zeros(int((n * gap + 1.2) * SR))
    for i in range(n): c = coin(N[k[i % len(k)]], 1, .55); a = int(i * gap * SR); X[a:a + len(c)] += c
    return X
def ticks(n): X = np.zeros(int((n * .16 + .1) * SR)); [put1(X, tick(2100 + 200 * (i % 2), 1.2), i * .16) for i in range(n)]; return X
def put1(X, s, at): i = int(at * SR); X[i:i + len(s)] += s
def page(voice, words, out, name='what'):
    """Her voice, evened out and a touch warmer, with the quiet sounds under it (they stay well below her)."""
    v, r = sf.read(voice); n = int(len(v) * SR / r); from_ = np.fft.rfft(v); m = n // 2 + 1; F = np.zeros(m, complex); k = min(m, len(from_)); F[:k] = from_[:k]; v = np.fft.irfft(F, n) * n / len(v)
    v = hp(v, 70); v = v + .22 * bp(v, 140, 320, 1) - .18 * bp(v, 5800, 9000, 1)
    e = np.sqrt(np.maximum(lp(v ** 2, 9, 1), 1e-9)); th = db(-21); g = np.where(e > th, (e / th) ** -.42, 1); v = v * lp(g, 12, 1); v *= db(-3.2) / np.abs(v).max()
    J = json.load(open(words)); X = np.zeros((len(v), 2)); at = lambda c, w: J['cues'][c]['a'] if w is None else next(t for t, q in J['cues'][c]['w'] if re.sub(r'^[^\w$=+]+', '', q).startswith(w))
    for i, (c, w, f) in enumerate(CUES[name]): put(X, f(), at(c, w), .0)
    X = room(X, .25)[:, 0]; X *= db(-21) / np.percentile(np.abs(X), 99.95); y = v + X; y /= max(1, np.abs(y).max() / db(-1.2)); sf.write(out, y, SR); print('page', round(len(y) / SR, 2), 's; voice peak', round(20 * np.log10(np.abs(v).max()), 1), 'sounds peak', round(20 * np.log10(np.abs(X).max()), 1))
if __name__ == '__main__': hero(sys.argv[2]) if sys.argv[1] == 'hero' else page(*sys.argv[2:])
