# PRENET posts: the soundtrack, composed here (no voice, no HeyGen credits). A warm night-sky bed in F major at 100 bpm:
# a pad and a soft pulse under the hook, a riser that climbs with the counter, a soft hit when the number lands, a light
# groove with a bell arpeggio through the middle, a lift on the call to action, silence on the last frame. On top: MTG's four
# signature sounds (whoosh, tick, pop, click, synthesised exactly as in tools/movemint-clips/common/mtg_ending.py).
# Usage: python3 mix.py p01   (reads the cues from p01/stage/timeline.js via cues.json written by render.js, writes p01/out/mix.wav)
import json, os, re, subprocess, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

post = sys.argv[1]; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), post)
C = json.load(open(os.path.join(D, 'out', 'cues.json'))); T = C['T']; SR = 48000; N = int(round(T * SR))
HIT = C.get('impact', [6.6])[0]; RISE0 = C.get('rise', [3.6])[0]; CTA = C.get('cta', [23.6])[0]
rng = np.random.default_rng(5); tt = np.arange(N) / SR
def write(path, x):
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
def lp(x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def hp(x, f): return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)
def ramp(a, b): return np.clip((tt - a) / max(b - a, 1e-3), 0, 1)
BEAT = 0.6; BAR = 4 * BEAT
# chords (root positions spread wide): F, C/E, Dm, Bb, each one bar
CH = [[87.31, 130.81, 174.61, 220.0, 261.63, 329.63], [82.41, 130.81, 196.0, 261.63, 329.63, 392.0],
      [73.42, 146.83, 174.61, 220.0, 293.66, 349.23], [58.27, 116.54, 174.61, 233.08, 293.66, 349.23]]
ARP = [[523.25, 659.25, 783.99, 659.25], [523.25, 659.25, 783.99, 1046.5], [587.33, 698.46, 880.0, 698.46], [587.33, 698.46, 932.33, 698.46]]
def chord_at(t): return int(t // BAR) % 4
# --- pad: detuned saws softened, chord changes every bar after the hit, a held Fmaj9 before it
pad = np.zeros(N)
for b in range(int(T // BAR) + 2):
    a0, a1 = b * BAR, (b + 1) * BAR
    seg = (tt >= a0 - .05) & (tt < a1 + .3)
    if not seg.any(): continue
    notes = CH[0] + [392.0] if a0 < HIT else CH[b % 4]
    x = tt[seg]
    s = sum(np.sin(2 * np.pi * f * x + k) + .5 * np.sin(2 * np.pi * f * 1.003 * x + 2 * k) + .2 * np.sin(4 * np.pi * f * x) for k, f in enumerate(notes))
    env = np.clip((x - a0 + .05) / .25, 0, 1) * np.clip((a1 + .3 - x) / .35, 0, 1)
    pad[seg] += s * env
pad = lp(pad, 1800) * (0.85 + 0.15 * np.sin(2 * np.pi * .2 * tt))
pad *= 0.55 + 0.45 * ramp(HIT - .1, HIT + .4)
# --- kick: a soft heartbeat before the hit, then four on the floor, quieter under the honest scene, gone at the end
kick = np.zeros(N)
def add(buf, t0, x, g=1.0):
    i = int(t0 * SR)
    if 0 <= i < N: buf[i:i + len(x)] += x[:N - i] * g
kn = int(.35 * SR); kt = np.arange(kn) / SR
K = np.sin(2 * np.pi * (48 + 90 * np.exp(-kt * 30)) * kt) * np.exp(-kt * 9)
t = 0.0
while t < T - 1.2:
    if t < HIT - .05:
        if t >= .6 and (t % (2 * BEAT) < .01 or abs(t % (2 * BEAT) - .25) < .01): add(kick, t, K, .55)
    else:
        add(kick, t, K, .9 if t < CTA else 1.0)
    t = round(t + (0.25 if t < HIT - .05 else BEAT), 4)
# --- hats: off-beat air in the groove
hat = np.zeros(N); hn = int(.06 * SR); ht = np.arange(hn) / SR
H = hp(rng.standard_normal(hn), 7000) * np.exp(-ht * 70)
t = HIT + BEAT / 2
while t < T - 1.5: add(hat, t, H, .35); t += BEAT
# --- bell arpeggio (eighth notes) from the hit to the end
bell = np.zeros(N); bn = int(.9 * SR); bt = np.arange(bn) / SR
t = HIT; step = 0
while t < T - 1.0:
    f = ARP[chord_at(t - HIT)][step % 4]
    x = (np.sin(2 * np.pi * f * bt) + .25 * np.sin(2 * np.pi * f * 2.76 * bt) * np.exp(-bt * 8)) * np.exp(-bt * 3.2) * np.clip(bt / .003, 0, 1)
    add(bell, t, x, .9 if step % 2 == 0 else .6); t += BEAT / 2; step += 1
bell *= 0.7 + 0.3 * ramp(CTA, CTA + .5)
# --- riser with the counter, then the hit (sub drop and a bright chord)
rise = np.zeros(N); seg = (tt >= RISE0) & (tt < HIT)
x = tt[seg] - RISE0; d = HIT - RISE0
sweep = sosfilt(butter(4, [600, 5000], 'band', fs=SR, output='sos'), rng.standard_normal(seg.sum())) * (x / d) ** 3 * .45
tone = (np.sin(2 * np.pi * np.cumsum(220 + 660 * (x / d) ** 2) / SR) + .5 * np.sin(2 * np.pi * np.cumsum(330 + 990 * (x / d) ** 2) / SR)) * (x / d) ** 2 * .4
rise[seg] = sweep * .5 + tone
hit = np.zeros(N); hn2 = int(2.5 * SR); h2 = np.arange(hn2) / SR
HITX = np.sin(2 * np.pi * (38 + 60 * np.exp(-h2 * 12)) * h2) * np.exp(-h2 * 2.2) + sum(np.sin(2 * np.pi * f * h2) for f in [523.25, 659.25, 783.99, 1046.5]) * .18 * np.exp(-h2 * 1.6)
add(hit, HIT, HITX, 1.0)
# --- the lift into the call to action (a short swell) and the final chord
lift = np.zeros(N); seg = (tt >= CTA - 1.2) & (tt < CTA)
x = tt[seg] - (CTA - 1.2); lift[seg] = sosfilt(butter(4, [1200, 5000], 'band', fs=SR, output='sos'), rng.standard_normal(seg.sum())) * (x / 1.2) ** 2 * .2
add(hit, CTA, HITX * .55, 1.0)
music = pad * .16 + kick * .55 + hat * .18 + bell * .12 + rise * .22 + hit * .35 + lift
# reverb: a short decaying noise tail
ir_n = int(1.8 * SR); irt = np.arange(ir_n) / SR; ir = lp(rng.standard_normal(ir_n), 5000) * np.exp(-irt / .5)
wet = fftconvolve(pad * .16 + bell * .12, ir)[:N]; wet /= np.abs(wet).max() + 1e-9
music = music / (np.abs(music).max() + 1e-9) + .22 * wet
music *= np.clip(tt / .25, 0, 1) * np.clip((T - tt) / 1.6, 0, 1) ** 1.4          # in quickly, silence on the last frame
L = music.copy(); Rr = music.copy()
Rr[int(.012 * SR):] = music[:-int(.012 * SR)] * .35 + music[int(.012 * SR):] * .65    # a touch of width
mus = np.stack([L, Rr], 1)
# --- MTG's four signature sounds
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
        s = bank[kind](); add(sfx, t1, s, 3.2); cnt[kind] = cnt.get(kind, 0) + 1
raw = os.path.join(D, 'out', 'mix_raw.wav'); write(raw, mus * .5 + sfx[:, None] * 1.0)
o = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', raw, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(o[o.rindex('{'):o.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
out = os.path.join(D, 'out', 'mix.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', af, '-ar', str(SR), out], check=True)
o = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
print('mix.wav', re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1], 'LUFS, true peak', re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)[-1], 'dBFS, sounds', cnt)
