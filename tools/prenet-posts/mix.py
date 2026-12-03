# PRENET posts: the soundtrack, composed here (no voice, no HeyGen credits).
# MTG on post 1's first mix (3 Dec 2026): "too loud ... not soft at all ... something that is soft, refreshing. Almost like the
# raindrops ... the sound of an ocean, when the water comes ... nice, gentle. Think of a gentle breeze." So the bed is nature,
# not a beat: slow ocean waves (one breaks as the number lands, one on the call to action), light rain with a few close drops,
# a breeze that comes and goes, a very soft pad and a few water-drop notes on top. No kick, no riser, no hit.
# MTG's four signature sounds (whoosh, tick, pop, click) stay, quieter. Master -24 LUFS (MTG picked rain and asked for half the volume, 3 Dec 2026), true peak -2, silence on the last frame.
# Usage: python3 mix.py p01 [ocean|rain]   (cues from pN/out/cues.json, written by render.js; writes pN/out/mix.wav)
#   ocean: waves in front, breeze, a light rain far behind.   rain: gentle rain in front, waves far away, breeze.
import json, os, re, subprocess, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

post = sys.argv[1]; STYLE = sys.argv[2] if len(sys.argv) > 2 else 'rain'
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), post)
C = json.load(open(os.path.join(D, 'out', 'cues.json'))); T = C['T']; SR = 48000; N = int(round(T * SR))
HIT = C.get('impact', [6.6])[0]; RISE0 = C.get('rise', [3.8])[0]; CTA = C.get('cta', [23.6])[0]
rng = np.random.default_rng(11); tt = np.arange(N) / SR

def write(path, x):
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
def filt(x, f, kind, o=2): return sosfilt(butter(o, f, kind, fs=SR, output='sos'), x)
def brown(n):   # soft, deep noise (like distant water)
    x = np.cumsum(rng.standard_normal(n)); x -= filt(x, 8, 'low', 1); return x / (np.abs(x).max() + 1e-9)
def pink(n):
    w = rng.standard_normal(n); x = filt(w, 600, 'low', 1) + .35 * filt(w, 2500, 'low', 1) + .12 * w; return x / (np.abs(x).max() + 1e-9)
def smooth(x, sec): return filt(x, 1 / sec, 'low', 2)
def add(buf, t0, x, g=1.0):
    i = int(t0 * SR)
    if i < 0: x = x[-i:]; i = 0
    if i < len(buf): buf[i:i + len(x)] += x[:len(buf) - i] * g
def stereo(m, pan):   # pan -1..1, equal power
    a = (pan + 1) * np.pi / 4; return np.stack([m * np.cos(a), m * np.sin(a)], 1)

# --- ocean: a deep, slow surf underneath and waves that swell, break and wash back. They break where the story lands.
crash = sorted({0.9, HIT, (HIT + 18.6) / 2 - .4, 18.6 - .3, CTA, min(CTA + 4.4, T - 2.2)})
def ocean():
    out = np.zeros((N, 2))
    for ch in range(2):   # distant surf, slightly different per ear
        b = filt(filt(brown(N), 420, 'low', 2), 110, 'high', 2) * (.55 + .25 * np.sin(2 * np.pi * tt / 7.5 + ch))
        out[:, ch] += b * .5
    for k, c in enumerate(crash):
        big = .55 if c in (HIT, CTA) else .45
        sw = (c - RISE0) if c == HIT else 2.6          # the wave before the number swells with the counter
        a0, a1 = c - sw, c + 5.5
        i0, i1 = max(int(a0 * SR), 0), min(int(a1 * SR), N); x = tt[i0:i1]
        pre = np.clip((x - a0) / sw, 0, 1) ** 2.2 * (x < c)
        r = np.clip((x - c) / .4, 0, 1)   # the break grows out of the swell, no jump
        aft = (x >= c) * (np.exp(-np.clip(x - c, 0, None) / 1.5) * r + .55 * (1 - r))
        env = pre * .55 + aft
        bright = np.clip(pre, 0, 1) ** 2 * .35 + (x >= c) * np.exp(-np.clip(x - c, 0, None) / .9)
        pan = rng.uniform(-.35, .35)
        for ch in range(2):
            n = len(x); w = pink(n) * .6 + rng.standard_normal(n) * .4
            dark = filt(filt(w, 600, 'low', 2), 120, 'high', 2); light = filt(filt(w, [500, 2600], 'band', 2), 3200, 'low', 2)
            foam = filt(rng.standard_normal(n) * (rng.random(n) < .02), [1800, 5200], 'band', 2) * np.exp(-np.clip(x - c - .4, 0, None) / 1.2) * (x >= c + .2)
            s = (dark * (1 - .6 * bright) + light * bright * 1.4 + foam * .5) * env * big
            out[i0:i1, ch] += s * (1 - pan if ch else 1 + pan) * .9
    return out

# --- rain: a soft hush and single drops (a bubble that rises in pitch), a few close, deeper ones.
def rain(rate, close_rate):
    out = np.zeros((N, 2))
    hush = np.stack([filt(filt(rng.standard_normal(N), [1200, 4500], 'band', 2), 5000, 'low', 2) for _ in range(2)], 1)
    out += hush * .035 * (.8 + .2 * np.sin(2 * np.pi * tt / 9.0))[:, None]
    def drop(f0, d, amp, pan):
        n = int(d * SR); t1 = np.arange(n) / SR
        f = f0 * (1 + .9 * t1 / d)                               # the little upward chirp of a falling drop
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t1 / (d * .28)) * np.clip(t1 / .0015, 0, 1)
        return stereo(x * amp, pan)
    t = 0.0
    while t < T:
        t += rng.exponential(1 / rate)
        add(out, t, drop(rng.uniform(1500, 3000), rng.uniform(.018, .04), np.exp(rng.normal(-3.4, .5)), rng.uniform(-.8, .8)))
    t = 0.0
    while t < T:
        t += rng.exponential(1 / close_rate)
        add(out, t, drop(rng.uniform(900, 1500), rng.uniform(.05, .09), np.exp(rng.normal(-2.3, .3)), rng.uniform(-.6, .6)))
    for ch in range(2): out[:, ch] = filt(out[:, ch], 5200, 'low', 2)
    return out

# --- breeze: air that comes and goes, its colour drifting slowly.
def breeze():
    out = np.zeros((N, 2))
    for ch in range(2):
        w = rng.standard_normal(N)
        lo = filt(w, [220, 520], 'band', 2); hi = filt(w, [500, 1100], 'band', 2)
        mix = .5 + .5 * np.sin(2 * np.pi * tt / 11 + ch * 1.3)
        g = smooth(rng.standard_normal(N), 2.5); g /= g.std() + 1e-9
        amp = np.clip(.55 + .22 * g + .25 * np.sin(2 * np.pi * tt / 13 + ch), .1, 1.2)
        out[:, ch] = (lo * (1 - mix) + hi * mix) * amp
    return out / (np.abs(out).max() + 1e-9)

# --- a soft pad (sines, slow breaths) that changes chord with the waves: Fmaj9, Bbmaj9, Dm9, Csus2, Fmaj9 bright.
CH = [[87.31, 174.61, 220.0, 261.63, 329.63, 392.0], [116.54, 174.61, 233.08, 293.66, 349.23, 440.0],
      [73.42, 146.83, 220.0, 261.63, 349.23, 329.63], [65.41, 130.81, 196.0, 261.63, 293.66, 392.0],
      [87.31, 174.61, 261.63, 329.63, 392.0, 523.25]]
EDGES = [0, HIT, crash[2], crash[3], CTA, T + 1]
def pad():
    out = np.zeros((N, 2))
    for k in range(5):
        a0, a1 = EDGES[k], EDGES[k + 1]
        i0, i1 = max(int((a0 - .2) * SR), 0), min(int((a1 + 2.0) * SR), N); x = tt[i0:i1]
        env = np.clip((x - a0 + .2) / 1.8, 0, 1) ** 1.5 * np.clip((a1 + 2.0 - x) / 2.2, 0, 1)
        for j, f in enumerate(CH[k]):
            g = .5 if j == 0 else (.32 if f < 300 else .2)
            for ch, det in ((0, 1.0), (1, 1.0025)):
                out[i0:i1, ch] += np.sin(2 * np.pi * f * det * x + j + ch) * g * env * (.85 + .15 * np.sin(2 * np.pi * (.13 + .02 * j) * x))
    for ch in range(2): out[:, ch] = filt(out[:, ch], 1400, 'low', 2)
    return out * (.75 + .25 * np.clip((tt - CTA + .5) / 1.5, 0, 1))[:, None]

# --- water-drop notes (F major pentatonic, high and gentle), a little cascade as the number lands and on the call to action.
PENT = [698.46, 783.99, 880.0, 1046.5, 1174.66, 1396.91, 1567.98]
def note(f, amp):
    n = int(2.4 * SR); t1 = np.arange(n) / SR
    x = (np.sin(2 * np.pi * f * t1) + .22 * np.sin(2 * np.pi * 2 * f * t1) * np.exp(-t1 * 6) + .08 * np.sin(2 * np.pi * 3.01 * f * t1) * np.exp(-t1 * 12))
    return x * np.exp(-t1 * 1.9) * np.clip(t1 / .006, 0, 1) * amp
def chimes():
    out = np.zeros((N, 2)); t = 1.6
    while t < T - 3:
        if not (HIT - .3 < t < HIT + 1.4 or CTA - .3 < t < CTA + 1.4):
            add(out, t, stereo(note(PENT[rng.integers(0, 6)], rng.uniform(.25, .5)), rng.uniform(-.6, .6)))
        t += rng.choice([1.2, 1.8, 2.4])
    for j, f in enumerate([1567.98, 1174.66, 1046.5, 880.0]):   # down, like drops landing
        add(out, HIT + j * .16, stereo(note(f, .55 - j * .06), -.4 + j * .27))
    for j, f in enumerate([880.0, 1046.5, 1174.66, 1396.91]):   # up, opening the call to action
        add(out, CTA + j * .18, stereo(note(f, .5), .4 - j * .27))
    return out

def verb(x, sec, wet):   # a soft room: decaying filtered noise, different per ear
    out = np.zeros_like(x); n = int(sec * SR); t1 = np.arange(n) / SR
    for ch in range(2):
        ir = filt(rng.standard_normal(n), 4500, 'low', 2) * np.exp(-t1 / (sec / 5)); ir /= np.sqrt((ir ** 2).sum())
        out[:, ch] = x[:, ch] * (1 - wet) + fftconvolve(x[:, ch], ir)[:N] * wet * 1.4
    return out
def level(x, ratio=.55):   # a slow, gentle leveller: the loudest wave moments come down towards the calm ones
    e = np.sqrt(np.maximum(smooth((x ** 2).mean(1), .35), 1e-12)); m = np.median(e)
    return x * np.clip((e / m) ** -ratio, .3, 1.0)[:, None] * (e > m)[:, None] + x * (e <= m)[:, None]
def norm(x): return x / (np.sqrt((x ** 2).mean()) + 1e-9)   # rms 1, so the balance below is in rms terms

if STYLE == 'rain':
    bed = norm(rain(26, 1.6)) * .55 + norm(level(ocean())) * .16 + norm(breeze()) * .14
else:
    bed = norm(level(ocean())) * .55 + norm(breeze()) * .17 + norm(rain(12, .5)) * .09
music = norm(verb(pad(), 3.0, .35)) * .16 + norm(verb(chimes(), 3.2, .45)) * .14
mus = bed + music
mus *= (np.clip(tt / 1.2, 0, 1) * np.clip((T - .1 - tt) / 2.4, 0, 1) ** 1.3)[:, None]   # in gently, silence on the last frame

# --- MTG's four signature sounds (as in tools/movemint-clips/common/mtg_ending.py), softer than in the first mix
def sfx_bank():
    r = np.random.default_rng(7)
    def whoosh():
        n = int(0.5 * SR); x = r.standard_normal(n).astype(np.float32); o = np.zeros(n, np.float32)
        for k in range(10):
            a, b = k * n // 10, (k + 1) * n // 10; fc = 500 + 3500 * (k / 9)
            o[a:b] = sosfilt(butter(2, [fc * 0.6, fc * 1.4], btype='band', fs=SR, output='sos'), x)[a:b]
        o *= np.sin(np.pi * np.linspace(0, 1, n)) ** 2; return o / np.abs(o).max() * 0.08
    def tick():
        n = int(0.08 * SR); t1 = np.arange(n) / SR
        x = (np.sin(2 * np.pi * 1760 * t1) + 0.4 * np.sin(2 * np.pi * 3520 * t1)) * np.exp(-t1 * 55); return x / np.abs(x).max() * 0.07
    def pop():
        n = int(0.12 * SR); t1 = np.arange(n) / SR; f = 380 + 700 * t1 / t1[-1]
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t1 * 30); return x / np.abs(x).max() * 0.12
    def click():
        n = int(0.05 * SR); t1 = np.arange(n) / SR
        x = r.standard_normal(n) * np.exp(-t1 * 180) + 0.6 * np.sin(2 * np.pi * 2200 * t1) * np.exp(-t1 * 120)
        x = sosfilt(butter(2, [900, 6000], btype='band', fs=SR, output='sos'), x); return x / np.abs(x).max() * 0.10
    return dict(whoosh=whoosh, tick=tick, pop=pop, click=click)
bank = sfx_bank(); sfx = np.zeros(N); cnt = {}
for kind in ('whoosh', 'tick', 'pop', 'click'):
    for t1 in C.get(kind, []):
        add(sfx, t1, bank[kind](), 1.0); cnt[kind] = cnt.get(kind, 0) + 1
raw = os.path.join(D, 'out', 'mix_raw.wav'); write(raw, mus * .1 + sfx[:, None] * .45)
o = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', raw, '-af', 'loudnorm=I=-24:TP=-8:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(o[o.rindex('{'):o.rindex('}') + 1])
af = f"loudnorm=I=-24:TP=-8:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
out = os.path.join(D, 'out', 'mix.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', af, '-ar', str(SR), out], check=True)
o = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
print(STYLE, 'mix.wav', re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1], 'LUFS, true peak', re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)[-1], 'dBFS, sounds', cnt, 'waves at', [round(c, 1) for c in crash])
