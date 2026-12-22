# PRENET posts: the sound effects, one for everything that appears on screen (MTG, 3 Dec 2026: "each and every thing that pops up
# ... must not just appear silently ... the number ... a very nice, very attention grabbing sound effect. It mustn't irritate the
# ears"). Soft and musical, all in F major like the soft rain bed: bubble pops, glass bells, ticks and checks, airy whooshes, a
# counting flutter that climbs with the counter and a "ding-DING" with sparkles when the number lands. No cash register: PRENET
# posts never suggest money. Each post lists its moments in pN/sfx.json: [time, kind, options], read by mix.py.
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
rng = np.random.default_rng(23)
NOTE = {'F4': 349.23, 'G4': 392.0, 'A4': 440.0, 'C5': 523.25, 'D5': 587.33, 'F5': 698.46, 'G5': 783.99, 'A5': 880.0, 'C6': 1046.5,
        'D6': 1174.66, 'F6': 1396.91, 'G6': 1567.98, 'A6': 1760.0, 'C7': 2093.0, 'D7': 2349.32, 'F7': 2793.83}
PENT = ['F5', 'G5', 'A5', 'C6', 'D6', 'F6', 'G6', 'A6', 'C7', 'D7', 'F7']
def hz(n): return NOTE[n] if isinstance(n, str) else float(n)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def ts(sec): return np.arange(int(sec * SR)) / SR
def st(x, pan=0.0):   # equal-power pan
    a = (np.clip(pan, -1, 1) + 1) * np.pi / 4; return np.stack([x * np.cos(a), x * np.sin(a)], 1) * 1.414
def mixs(*xs):   # add sounds of different lengths
    out = np.zeros(max(len(x) for x in xs))
    for x in xs: out[:len(x)] += x
    return out
def peak(x, db): return x / (np.abs(x).max() + 1e-9) * 10 ** (db / 20)

# --- the voices
def bell(f, dur=1.6, decay=1.0):   # glass bell: a clear note with a little shimmer, soft attack so it never clicks
    t = ts(dur); f = hz(f); x = 0
    for k, a, d in ((1, 1, 1.6), (2.0, .32, 3.0), (3.0, .12, 5.0), (4.07, .06, 7.5), (5.43, .03, 10)):
        x = x + a * np.sin(2 * np.pi * f * k * t + k) * np.exp(-t * d / decay)
    return x * np.clip(t / .003, 0, 1)
def bubble(f=520, dur=.14):   # a soft water-drop pop: the pitch slides up, rounded, no hiss
    t = ts(dur); f = hz(f); fr = f * (.55 + .45 * np.clip(t / .03, 0, 1) ** .6)
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 34) * np.clip(t / .002, 0, 1)
def plip(f, dur=.35):   # marimba-like pluck for the queue filling up
    t = ts(dur); f = hz(f)
    return (np.sin(2 * np.pi * f * t) + .25 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 45)) * np.exp(-t * 14) * np.clip(t / .0015, 0, 1)
def tock(f=1100, dur=.06):   # a small wooden tap
    t = ts(dur); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 1.52 * t)) * np.exp(-t * 90)
def click(dur=.012):
    t = ts(dur); return bp(rng.standard_normal(len(t)), 1800, 6000) * np.exp(-t * 600)
def whoosh(dur=.5, up=True, lo=280, hi=5200, bands=18):   # airy, the colour glides smoothly up (or down)
    t = ts(dur); n = len(t); x = np.zeros(n); u = t / dur; c = u if up else 1 - u
    lf = np.log(lo) + (np.log(hi) - np.log(lo)) * (.15 + .7 * c)
    for f in np.geomspace(lo, hi, bands):
        w = np.exp(-((np.log(f) - lf) / .45) ** 2); x += bp(rng.standard_normal(n), f / 1.25, min(f * 1.25, 20000)) * w
    return lp(x, 7000) * np.sin(np.pi * u) ** 2.2
def sparkle(dur=.8, n=12, lo=5, hi=10, start=0.0):   # tiny high bells scattered, getting softer
    out = np.zeros((int((dur + 1.2) * SR), 2))
    for k in range(n):
        at = start + dur * (k / n) ** 1.3 + rng.uniform(0, .03); i = int(at * SR)
        g = bell(PENT[rng.integers(lo, hi + 1)], .9, 1.6) * (1 - .7 * k / n) * rng.uniform(.6, 1)
        out[i:i + len(g)] += st(g, rng.uniform(-.8, .8))[:len(out) - i]
    return out
def thump(f0=70, f1=46, dur=.5):   # a soft low bloom, felt more than heard
    t = ts(dur); fr = f1 + (f0 - f1) * np.exp(-t * 18)
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 7) * np.clip(t / .006, 0, 1)
def glide(f0, f1, dur):   # a soft rising "fwiip" for a filling bar
    t = ts(dur); u = t / dur; fr = f0 + (f1 - f0) * (1 - (1 - u) ** 2)
    x = np.sin(2 * np.pi * np.cumsum(fr) / SR) + .3 * np.sin(4 * np.pi * np.cumsum(fr) / SR)
    return x * np.sin(np.pi * np.clip(u * 1.1, 0, 1)) ** 1.5 * (1 + .15 * np.sin(2 * np.pi * 9 * t))

class Track:
    def __init__(self, T): self.x = np.zeros((int(T * SR) + SR * 3, 2)); self.T = T
    def put(self, at, y, db, pan=0.0):
        y = st(y, pan) if y.ndim == 1 else y
        y = y / (np.abs(y).max() + 1e-9) * 10 ** (db / 20); i = int(at * SR)
        if i < 0: y = y[-i:]; i = 0
        self.x[i:i + len(y)] += y[:len(self.x) - i]

# --- the moments (each kind is a small recipe built from the voices above)
def counter(tr, t0, t1, amount_db=-20):
    """The counter rolling up: a counting flutter (like a machine counting notes) that starts fast and slows as the number settles,
    each tick a little higher, with a soft rising tone underneath that leads into the landing."""
    d = t1 - t0; t = t0
    while t < t1 - .02:
        x = (t - t0) / d; rate = 7 + 38 * (1 - x) ** 2            # matches the counter: fast first, then slowing
        f = 1700 + 1100 * x; k = tock(f, .03) * .5; k[:384] += click(.008) * .6
        tr.put(t, k, amount_db + 3 * x + rng.uniform(-1.5, 1.5), rng.uniform(-.25, .25)); t += 1 / rate
    tt = ts(d); u = tt / d; fr = 330 + 550 * (1 - (1 - u) ** 2)
    tone = (np.sin(2 * np.pi * np.cumsum(fr) / SR) + .4 * np.sin(2 * np.pi * 1.5 * np.cumsum(fr) / SR)) * u ** 1.6 * np.clip((d - tt) / .06, 0, 1)
    tr.put(t0, tone, amount_db - 2)
def land(tr, at):
    """The number lands: ding-DING (C6 then F6), sparkles falling around it, a soft low bloom underneath."""
    tr.put(at, mixs(bell('C6', 1.8, 1.0), .5 * bell('F5', 1.8, .9)), -7, -.15)
    tr.put(at + .09, mixs(bell('F6', 2.2, .85), .35 * bell('A6', 2, 1.2)), -6, .15)
    tr.put(at + .05, sparkle(.75, 14, 5, 10), -15)
    tr.put(at, thump(64, 43, .9), -12)
def chord(tr, at, notes, db, gap=.055, sparkles=True):
    for k, n in enumerate(notes): tr.put(at + k * gap, bell(n, 1.6), db - k * .5, -.4 + .8 * k / max(len(notes) - 1, 1))
    if sparkles: tr.put(at + .1, sparkle(.5, 8, 6, 10), db - 9)
def text(tr, at, note, db=-15):   # a line of text arrives: a bubble pop and its own bell note
    tr.put(at, bubble(480), db, 0); tr.put(at + .015, bell(note, 1.2, 1.3), db - 2, .1)
def check(tr, at, note, db=-12):   # a ticked bullet: tap, pop and a two-note "pling"
    tr.put(at, tock(1500, .04), db - 4); tr.put(at, click(.01), db - 12); tr.put(at, bubble(560), db - 2)
    tr.put(at + .02, bell(note, 1.3, 1.2), db); tr.put(at + .09, bell(hz(note) * 1.5, 1.2, 1.4), db - 4, .25)

def render(T, events):
    tr = Track(T); n = 0
    for e in events:
        at, kind, o = e[0], e[1], (e[2] if len(e) > 2 else {})
        if kind == 'whoosh': tr.put(at - o.get('lead', .18), whoosh(o.get('dur', .5), o.get('up', True)), o.get('db', -19))
        elif kind == 'counter': counter(tr, at, o['end'])
        elif kind == 'land': land(tr, at)
        elif kind == 'text': text(tr, at, o.get('note', 'C6'), o.get('db', -15))
        elif kind == 'pop': tr.put(at, bubble(o.get('f', 480)), o.get('db', -15), o.get('pan', 0))
        elif kind == 'check': check(tr, at, o['note'], o.get('db', -12))
        elif kind == 'chord': chord(tr, at, o['notes'], o.get('db', -10), o.get('gap', .055), o.get('sparkles', True))
        elif kind == 'boom': tr.put(at, thump(72, 46, .6), o.get('db', -11)); chord(tr, at + .02, ['F5', 'A5', 'C6'], o.get('db', -11) + 1, .0)
        elif kind == 'shimmer': tr.put(at, sparkle(o.get('dur', .8), o.get('n', 10), 4, 9), o.get('db', -17))
        elif kind == 'queue':   # one plip per person joining the line, climbing the scale, panned where they stand
            for k, (tq, pan) in enumerate(o['times']):
                tr.put(tq, plip(PENT[min(k // 4, 10)] if k < 44 else 'F7'), o.get('db', -21) - 3 * (1 - min(1, (tq - at) / .8)), pan)
        elif kind == 'glide': tr.put(at, glide(o.get('f0', 440), o.get('f1', 880), o.get('dur', .9)), o.get('db', -22), o.get('pan', 0))
        elif kind == 'tap': tr.put(at, click(.012), o.get('db', -12) - 4); tr.put(at, tock(950, .07), o.get('db', -12)); tr.put(at + .01, bubble(620), o.get('db', -12) - 2)
        elif kind == 'thump': tr.put(at, thump(o.get('f0', 80), o.get('f1', 50), .4), o.get('db', -16))
        else: raise SystemExit('unknown sound ' + kind)
        n += 1
    # a short, soft room so the sounds sit together with the rain
    x = tr.x; ir_n = int(1.1 * SR); it = np.arange(ir_n) / SR; out = np.zeros_like(x)
    for ch in range(2):
        ir = lp(rng.standard_normal(ir_n), 6000) * np.exp(-it / .22); ir /= np.sqrt((ir ** 2).sum())
        out[:, ch] = x[:, ch] * .86 + fftconvolve(x[:, ch], ir)[:len(x)] * .3
    return lp(out.T, 11000).T[:int(T * SR)], n
