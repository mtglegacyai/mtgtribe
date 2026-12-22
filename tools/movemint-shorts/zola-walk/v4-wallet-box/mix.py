# MoveMint walking explainer mix (MTG, 4 Dec 2026; v2 the same day: "get rid of the background ... leave only the transition effects sounds"): the voice at -16 LUFS, a light rain that never stops ("soft raindrops ...
# light, but it doesn't stop raining ... that sound that makes you want to go to sleep"), no music, the four signature
# sounds kept soft; master -14 LUFS, true peak -1.5. The rain is made here (no files): a steady hush plus many tiny drops.
import json, os, re, subprocess, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt
sys.path.insert(0, '/home/user/mtgtribe/tools/movemint-clips/common')
import mtg_ending as ME
D = os.path.dirname(os.path.abspath(__file__)); SR = 48000
RAIN_LUFS = float(os.environ.get('RAIN_LUFS', '-30'))
C = json.load(open(os.path.join(D, 'mixcues.json'))); T = C['T']; N = int(round(T * SR))
rng = np.random.default_rng(23); tt = np.arange(N) / SR
def filt(x, f, kind, o=2): return sosfilt(butter(o, f, kind, fs=SR, output='sos'), x)
def ff(path, ch, af=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', path] + (['-af', af] if af else []) + ['-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, ch).copy()
def write(path, x):
    with wave.open(path, 'wb') as w:
        w.setnchannels(x.shape[1]); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
def lufs(x):
    p = os.path.join(D, '_m.wav'); write(p, x if x.ndim == 2 else np.stack([x, x], 1))
    out = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', out)[-1])
def add(buf, t0, x):
    i = int(t0 * SR)
    if 0 <= i < len(buf): buf[i:i + len(x)] += x[:len(buf) - i]
def stereo(m, pan):
    a = (pan + 1) * np.pi / 4; return np.stack([m * np.cos(a), m * np.sin(a)], 1)
def rain():
    # the hush: soft, steady, slightly different in each ear, breathing very slowly (never stops)
    out = np.stack([filt(filt(rng.standard_normal(N), [700, 4200], 'band', 2), 4800, 'low', 2) for _ in range(2)], 1)
    out *= .05 * (.9 + .1 * np.sin(2 * np.pi * tt / 11.0))[:, None]
    def drop(f0, d, amp, pan):
        n = int(d * SR); t1 = np.arange(n) / SR
        f = f0 * (1 + .8 * t1 / d)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t1 / (d * .28)) * np.clip(t1 / .0015, 0, 1)
        return stereo(x * amp, pan)
    t = 0.0
    while t < T:                                   # many tiny far drops: the light, even patter
        t += rng.exponential(1 / 34)
        add(out, t, drop(rng.uniform(1700, 3200), rng.uniform(.014, .03), np.exp(rng.normal(-3.9, .45)), rng.uniform(-.85, .85)))
    t = 0.0
    while t < T:                                   # now and then a softer, closer drop (on a leaf, a sill)
        t += rng.exponential(1 / 1.1)
        add(out, t, drop(rng.uniform(800, 1300), rng.uniform(.05, .08), np.exp(rng.normal(-3.0, .3)), rng.uniform(-.6, .6)))
    for ch in range(2): out[:, ch] = filt(out[:, ch], 4600, 'low', 2)
    return out.astype(np.float32)
voice = ff(os.path.join(D, 'vo.wav'), 1, 'highpass=f=70,acompressor=threshold=-22dB:ratio=2.5:attack=6:release=120:makeup=2')[:, 0]
voice = np.pad(voice, (0, max(0, N - len(voice))))[:N]; voice *= 10 ** ((-16 - lufs(voice)) / 20)
bed = rain(); bed *= 10 ** ((RAIN_LUFS - lufs(bed)) / 20)
fade = np.clip(tt / 0.6, 0, 1) * np.clip((T - tt) / 0.9, 0, 1)
e0 = C['end_vo'] + 0.2; lift = 1 + (10 ** (3 / 20) - 1) * np.clip((tt - e0) / 0.6, 0, 1)   # a little more rain once she stops talking
sp = C.get('spell'); duck = np.ones(N)
if sp:   # the rain steps back 5 dB while she says the address, so every syllable of it is clear
    d0, d1 = sp[0] - 0.5, sp[1] + 2.4
    duck = 1 - (1 - 10 ** (-5 / 20)) * np.clip(np.minimum((tt - d0) / 0.5, (d1 - tt) / 0.6), 0, 1)
bed *= (fade * lift * duck)[:, None]
bank = ME.sfx_bank(SR); sfx = np.zeros(N, np.float32); cnt = {}
for kind, ts in C['sfx'].items():
    last = -9
    for t1 in sorted(ts):
        if t1 - last < (0.35 if kind == 'whoosh' else 0.06): continue
        s = bank[kind]().astype(np.float32) * ME.SFX_GAIN_AT_MINUS16 * 0.6; i = int(t1 * SR)
        if 0 <= i < N: sfx[i:i + len(s)] += s[:N - i]; last = t1; cnt[kind] = cnt.get(kind, 0) + 1
if os.environ.get('RAIN', '0') != '1': bed[:] = 0   # MTG, 4 Dec 2026: no background bed at all, only her voice and the effect sounds
mix = voice[:, None] * np.ones((1, 2)) + bed + sfx[:, None]
write(os.path.join(D, 'mix_raw.wav'), mix)
write(os.path.join(D, 'rain_only.wav'), bed)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(D, 'mix_raw.wav'), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), os.path.join(D, 'mix.wav')], check=True)
o = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', os.path.join(D, 'mix.wav'), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
print('mix.wav', re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1], 'LUFS, true peak', re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)[-1], cnt)
