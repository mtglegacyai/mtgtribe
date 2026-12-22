# A soft, clean, melodic bed for MTG's MoveMint video (v2). Original composition, synthesised here (no samples, no credits needed).
# D major, 76 BPM, no drums: a warm electric piano playing gentle broken chords, a soft music-box melody that breathes in phrases,
# an airy pad, a round low bass, a long smooth reverb and a little stereo width. The mixer ducks it under Scott's voice.
# QA round (30 Nov 2026): sections now grow into each other over two bars (no steps in level), the shimmer never plays two notes a
# semitone apart, the piano and music box are rounder and darker (less energy where Scott's voice lives), and a tighter level rider.
import sys, json, wave, numpy as np
from scipy.signal import butter, sosfilt, oaconvolve
SR = 48000; BPM = 76.0; BEAT = 60 / BPM; BAR = 4 * BEAT
T = float(sys.argv[1]) if len(sys.argv) > 1 else 510.0; OUT = sys.argv[2] if len(sys.argv) > 2 else 'bed.wav'
N = int(T * SR) + SR * 4
rng = np.random.default_rng(7)
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
L = {k: np.zeros(N, np.float32) for k in ('ep', 'bell', 'pad', 'bass', 'glass')}
R = {k: np.zeros(N, np.float32) for k in ('ep', 'bell', 'pad', 'bass', 'glass')}
def add(bus, start, sig, pan=0.0):
    i = int(start * SR)
    if i >= N or i + len(sig) <= 0: return
    if i < 0: sig = sig[-i:]; i = 0
    j = min(N, i + len(sig)); s = sig[: j - i]
    gl, gr = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    L[bus][i:j] += s * gl; R[bus][i:j] += s * gr
def env_adsr(n, a, d, s, rel_at, rel):
    t = np.arange(n) / SR; e = np.where(t < a, (t / a) ** 1.5, s + (1 - s) * np.exp(-(t - a) / d))
    e *= np.clip(1 - (t - rel_at) / rel, 0, 1) ** 2 if rel > 0 else 1
    return e.astype(np.float32)
# ---- voices
def epiano(m, dur, vel):                 # FM electric piano: soft mallet, bell that fades, warm body
    f = hz(m); n = int((dur + 1.6) * SR); t = np.arange(n) / SR
    idx = 1.1 * np.exp(-t / 0.22) + 0.18
    body = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * t))
    body += 0.18 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / 0.5)
    body += 0.05 * np.sin(2 * np.pi * 7.0 * f * t) * np.exp(-t / 0.07) + 0.025 * np.sin(2 * np.pi * 4.0 * f * t) * np.exp(-t / 0.25)
    e = np.minimum(1, t / 0.012) * np.exp(-t / (1.9 if m < 60 else 1.4)) * np.clip(1 - (t - dur) / 1.2, 0, 1) ** 2
    return (body * e * vel * 0.22).astype(np.float32)
def bell(m, dur, vel):                   # music box / celesta: pure, round, soft attack
    f = hz(m); n = int((dur + 2.2) * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / 0.6) + 0.09 * np.sin(2 * np.pi * 3.01 * f * t) * np.exp(-t / 0.3) + 0.045 * np.sin(2 * np.pi * 4.07 * f * t) * np.exp(-t / 0.12) + 0.02 * np.sin(2 * np.pi * 5.43 * f * t) * np.exp(-t / 0.07)
    e = np.minimum(1, t / 0.008) ** 1.2 * np.exp(-t / 1.25) * np.clip(1 - (t - dur - 0.4) / 1.6, 0, 1) ** 2
    return (s * e * vel * 0.20).astype(np.float32)
def pad(m, dur, vel, det=0.0):           # airy pad: three detuned soft saws, harmonics rolled off, slow swell
    f = hz(m) * 2 ** (det / 1200); n = int((dur + 2.5) * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for dc, ph in ((-7, 0.3), (0, 1.1), (6, 2.0)):
        ff = f * 2 ** (dc / 1200)
        for k in range(1, 9):
            if ff * k > 3200: break
            s += np.sin(2 * np.pi * ff * k * t + ph * k) / k ** 1.45
    e = env_adsr(n, 1.6, 2.0, 0.85, dur, 2.4)
    return (s * e * vel * 0.045).astype(np.float32)
def glass(m, dur, vel):                  # airy shimmer: a pure sine two octaves up, slow swell, slow tremolo
    f = hz(m + 24); n = int((dur + 2.5) * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) * (1 + 0.25 * np.sin(2 * np.pi * 0.33 * t + m))
    return (s * env_adsr(n, 1.8, 2.5, 0.8, dur, 2.2) * vel * 0.03).astype(np.float32)
def bass(m, dur, vel):                   # round low bass, felt more than heard
    f = hz(m); n = int((dur + 1.0) * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) + 0.12 * np.sin(4 * np.pi * f * t)
    e = np.minimum(1, t / 0.04) * (0.55 + 0.45 * np.exp(-t / 0.8)) * np.clip(1 - (t - dur) / 0.8, 0, 1) ** 2
    return (s * e * vel * 0.30).astype(np.float32)
from functools import lru_cache
_ep, _bell, _pad, _bass, _gl = epiano, bell, pad, bass, glass
@lru_cache(maxsize=None)
def _c(kind, m, dur, det):
    return {'ep': lambda: _ep(m, dur, 1.0), 'bell': lambda: _bell(m, dur, 1.0), 'pad': lambda: _pad(m, dur, 1.0, det), 'bass': lambda: _bass(m, dur, 1.0), 'glass': lambda: _gl(m, dur, 1.0)}[kind]()
def epiano(m, dur, vel): return _c('ep', m, round(dur, 3), 0) * vel
def bell(m, dur, vel): return _c('bell', m, round(dur, 3), 0) * vel
def pad(m, dur, vel, det=0.0): return _c('pad', m, round(dur, 3), float(round(det))) * vel
def bass(m, dur, vel): return _c('bass', m, round(dur, 3), 0) * vel
def glass(m, dur, vel): return _c('glass', m, round(dur, 3), 0) * vel
# ---- harmony (bass note, chord tones for pad and piano)
CH = {'Gmaj7': (43, [55, 59, 62, 66]), 'A6': (45, [57, 61, 64, 66]), 'F#m7': (42, [54, 57, 61, 64]), 'Bm7': (47, [54, 57, 62, 66]),
      'Dmaj7': (38, [57, 61, 62, 66]), 'Em7': (40, [55, 59, 62, 64]), 'Asus': (45, [57, 62, 64, 69]), 'A': (45, [57, 61, 64, 69]),
      'D/F#': (42, [57, 62, 66, 69]), 'Gadd9': (43, [55, 57, 62, 67])}
A_ = ['Gmaj7', 'A6', 'F#m7', 'Bm7', 'Gmaj7', 'A6', 'Dmaj7', 'Dmaj7']
B_ = ['Em7', 'F#m7', 'Gmaj7', 'A6', 'Em7', 'F#m7', 'Gadd9', 'Asus']
INTRO = ['Gmaj7', 'A6', 'Dmaj7', 'Dmaj7']
# ---- melodies: (bar, beat, midi, beats, vel)
MA = [(0, 0, 71, 1.5, .9), (0, 1.5, 69, .5, .7), (0, 2, 66, 2, .8), (1, 0, 64, 1, .75), (1, 1, 66, 1, .8), (1, 2, 69, 2, .85),
      (2, 0, 73, 1.5, .9), (2, 1.5, 71, .5, .7), (2, 2, 69, 2, .8), (3, 0, 66, 3, .8),
      (4, 0, 71, 1, .8), (4, 1, 74, 1, .85), (4, 2, 76, 1.5, .9), (4, 3.5, 74, .5, .7), (5, 0, 73, 1.5, .85), (5, 1.5, 71, .5, .7), (5, 2, 69, 2, .8),
      (6, 0, 66, 1, .75), (6, 1, 69, 1, .8), (6, 2, 73, 2, .85), (7, 0, 74, 4, .85)]
MA2 = [(0, 0, 78, 1.5, .8), (0, 1.5, 76, .5, .6), (0, 2, 74, 2, .75), (1, 0, 73, 1, .7), (1, 1, 74, 1, .7), (1, 2, 76, 2, .8),
       (2, 0, 73, 2, .8), (2, 2, 69, 2, .7), (3, 0, 71, 1, .7), (3, 1, 69, 1, .65), (3, 2, 66, 2, .75),
       (4, 0, 74, 1.5, .8), (4, 1.5, 76, .5, .65), (4, 2, 78, 2, .85), (5, 0, 76, 2, .8), (5, 2, 73, 2, .75),
       (6, 0, 69, 2, .75), (6, 2, 73, 1, .7), (6, 3, 76, 1, .7), (7, 0, 74, 4, .8)]
MB = [(0, 0, 67, 1, .75), (0, 1, 71, 1, .8), (0, 2, 74, 2, .85), (1, 0, 73, 1.5, .85), (1, 1.5, 69, .5, .65), (1, 2, 66, 2, .75),
      (2, 0, 71, 1, .8), (2, 1, 69, 1, .7), (2, 2, 71, 1, .75), (2, 3, 74, 1, .8), (3, 0, 76, 3, .85),
      (4, 0, 67, 1, .7), (4, 1, 71, 1, .75), (4, 2, 76, 1.5, .85), (4, 3.5, 74, .5, .65), (5, 0, 73, 2, .8), (5, 2, 69, 2, .75),
      (6, 0, 71, 1.5, .8), (6, 1.5, 69, .5, .65), (6, 2, 67, 1, .7), (6, 3, 66, 1, .7), (7, 0, 64, 2, .75), (7, 2, 69, 2, .7)]
SPARSE = lambda mel: [n for n in mel if n[0] in (0, 1, 2, 3)]            # first half only: the piano answers alone
# ---- form: (section, chords, melody or None, piano pattern, intensity)
FORM = [('intro', INTRO, None, 'whole', .7)]
cycle = [('A', A_, MA, 'arp', .85), ('A2', A_, SPARSE(MA2), 'arp', .9), ('B', B_, MB, 'arp2', .95), ('A3', A_, MA2, 'arp', 1.0),
         ('br', A_, None, 'whole', .75), ('B2', B_, SPARSE(MB), 'arp2', .9), ('A4', A_, MA, 'arp', .95), ('br2', B_, None, 'whole', .8)]
bars_needed = int(np.ceil(T / BAR)) + 1; k = 0
while sum(len(f[1]) for f in FORM) < bars_needed: FORM.append(cycle[k % len(cycle)]); k += 1
# ---- render
bar = 0; plan = []; prev_in = FORM[0][4]
for name, chords, mel, pat, sec_in in FORM:
    sb = bar
    for bi, cname in enumerate(chords):
        inten = prev_in + (sec_in - prev_in) * min(1.0, (bi + 0.5) / 2.0)     # two bars to grow into the new section
        t0 = bar * BAR; bm, tones = CH[cname]
        if t0 > T + 2: break
        for j, m in enumerate(tones):                                                  # pad: the whole chord, slow swell
            add('pad', t0, pad(m, BAR + 0.15, 0.9 * inten, det=rng.uniform(-3, 3)), pan=(-0.55, -0.2, 0.2, 0.55)[j])
        add('bass', t0, bass(bm, BAR * 0.95, 0.95 * inten))
        gv = inten * min(1.0, max(0.0, (inten - 0.78) / 0.12))                      # the shimmer fades in and out with the intensity
        ts_ = sorted(tones); pair = (ts_[1], ts_[2]) if ts_[2] - ts_[1] > 2 else (ts_[0], ts_[2])   # never a semitone (Dmaj7: A and D)
        if gv > 0.02:
            for j, m in enumerate(pair): add('glass', t0, glass(m, BAR + 0.2, gv), pan=(-0.6, 0.6)[j])
        if pat == 'whole':                                                             # breakdown: two soft rolled chords per bar
            for half in (0, 2):
                for j, m in enumerate(sorted(tones)):
                    add('ep', t0 + half * BEAT + j * 0.045 + rng.normal(0, 0.004), epiano(m, 1.8 * BEAT, (0.55 + 0.1 * j / 4) * inten), pan=-0.25 + 0.5 * j / 3)
        else:                                                                          # broken chords in eighth notes
            ts = sorted(tones); up = [bm + 12, ts[1], ts[2], ts[3], ts[3] + 12 if pat == 'arp2' else ts[2] + 12, ts[3], ts[2], ts[1]]
            for e8, m in enumerate(up):
                v = (0.62 if e8 % 2 == 0 else 0.48) * (1.08 if e8 == 0 else 1) * inten * rng.uniform(0.92, 1.05)
                add('ep', t0 + e8 * BEAT / 2 + rng.normal(0, 0.006), epiano(m, BEAT * 0.9, v), pan=-0.35 + 0.7 * (m - 47) / 40)
        bar += 1
    prev_in = sec_in
    if mel:
        s0 = sb * BAR
        for b_, beat, m, d, v in mel:
            add('bell', s0 + b_ * BAR + beat * BEAT + rng.normal(0, 0.004), bell(m, d * BEAT, v * 0.9 * sec_in), pan=0.15 * np.sin(m))
    plan.append((name, round(sb * BAR, 2)))
# ---- buses: tone shaping
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bus(k, fn): L[k] = fn(L[k]).astype(np.float32); R[k] = fn(R[k]).astype(np.float32)
bus('ep', lambda x: lp(hp(x, 120), 3800)); bus('bell', lambda x: lp(hp(x, 300), 5200)); bus('glass', lambda x: lp(hp(x, 600), 7000)); bus('pad', lambda x: lp(hp(x, 140), 2000)); bus('bass', lambda x: lp(x, 240))
# bell echo: a soft dotted-eighth ping-pong
d = int(0.75 * BEAT * SR)
for _ in range(1):
    el, er = np.zeros(N, np.float32), np.zeros(N, np.float32); fb = 0.32; srcL, srcR = L['bell'].copy(), R['bell'].copy()
    for rep in range(1, 5):
        g = fb ** rep; sh = d * rep
        if rep % 2: el[sh:] += srcR[:-sh] * g; er[sh:] += srcL[:-sh] * g
        else: el[sh:] += srcL[:-sh] * g; er[sh:] += srcR[:-sh] * g
    L['bell'] += lp(el, 3500).astype(np.float32) * 0.8; R['bell'] += lp(er, 3500).astype(np.float32) * 0.8
mixL = 1.0 * L['ep'] + 0.95 * L['bell'] + 1.0 * L['pad'] + 0.62 * L['bass'] + 1.0 * L['glass']
mixR = 1.0 * R['ep'] + 0.95 * R['bell'] + 1.0 * R['pad'] + 0.62 * R['bass'] + 1.0 * R['glass']
# ---- reverb: a long smooth hall from decorrelated decaying noise (darker as it decays), 25 ms pre-delay
irn = int(3.2 * SR); ti = np.arange(irn) / SR
def ir(seed):
    r = np.random.default_rng(seed).standard_normal(irn) * np.exp(-ti * 6.9 / 2.9)
    lo = lp(r, 3800); hi = r - lo; r = lo + hi * np.exp(-ti * 2.2)
    r[: int(0.025 * SR)] = 0; return (r / np.sqrt((r ** 2).sum())).astype(np.float32)
sendL = hp(mixL, 200); sendR = hp(mixR, 200)
wetL = oaconvolve(sendL, ir(11))[:N]; wetR = oaconvolve(sendR, ir(12))[:N]
outL = mixL + 0.55 * wetL; outR = mixR + 0.55 * wetR
# a breath of air on top (soft filtered noise that swells with the phrases): the 'refreshing' sparkle
an = np.random.default_rng(3).standard_normal((2, N)); an = sosfilt(butter(2, [3000, 9000], 'band', fs=SR, output='sos'), an)
swell = 0.7 + 0.3 * np.sin(2 * np.pi * np.arange(N) / SR / (8 * BAR))
def bandE(x, a, b):
    X = np.abs(np.fft.rfft(x[: SR * 40])); f = np.fft.rfftfreq(SR * 40, 1 / SR); return (X[(f >= a) & (f < b)] ** 2).sum(), (X ** 2).sum()
_, tot = bandE(outL, 20, 24000); ea, _ = bandE(an[0] * swell, 20, 24000); ga = np.sqrt(tot * 10 ** (-41 / 10) / ea)
outL = outL + an[0] * swell * ga; outR = outR + an[1] * swell * ga
# gentle glue: a slow soft-knee level rider so nothing pokes out, then fade in and out
st = np.stack([outL, outR], 1); st = hp(st.T, 45).T; st = lp(st.T, 12000).T
from scipy.signal import iirpeak
def peq(x, f0, gain_db, q):                      # peaking EQ (RBJ biquad)
    A = 10 ** (gain_db / 40); w0 = 2 * np.pi * f0 / SR; al = np.sin(w0) / (2 * q)
    b = np.array([1 + al * A, -2 * np.cos(w0), 1 - al * A]); a = np.array([1 + al / A, -2 * np.cos(w0), 1 - al / A])
    from scipy.signal import lfilter; return lfilter(b / a[0], a / a[0], x)
st = peq(peq(peq(st.T, 260, -3.0, 0.9), 2600, -4.5, 0.8), 1300, -2.0, 1.0).T          # room for the voice
def movavg(x, n):
    c = np.cumsum(np.concatenate([[0.0], x])); y = (c[n:] - c[:-n]) / n; pad = (len(x) - len(y)); return np.concatenate([np.full(pad // 2, y[0]), y, np.full(pad - pad // 2, y[-1])])
lvl = np.sqrt(movavg((st ** 2).mean(1), SR // 2)) + 1e-9
ref = np.percentile(lvl[SR * 5: int(T * SR)], 60); g = (ref / lvl) ** 0.55                               # both ways: sections sit within about 1 dB
g = np.clip(movavg(g, SR * 3), 0.5, 1.6)
st *= g[:, None]
tt = np.arange(N) / SR; fade = np.clip(tt / 3.0, 0, 1) * np.clip((T - tt) / 4.0, 0, 1)
st = (st * fade[:, None])[: int(T * SR)]
st /= np.abs(st).max() / 0.7
with wave.open(OUT, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st, -1, 1) * 32767).astype(np.int16).tobytes())
json.dump(plan, open(OUT.replace('.wav', '_plan.json'), 'w')); print('wrote', OUT, round(len(st) / SR, 2), 's; sections', len(plan))
