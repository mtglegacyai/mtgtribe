# Sample 1 (MTG version) mix: MTG's V3 voice, a soft, clean, smooth, refreshing bed composed here, the four signature sounds.
# The bed: 84 bpm, D major colours (Dmaj9, Bm9, Gmaj9, A6sus), a soft electric piano, a warm airy pad, a smooth sine bass,
# a sparse kalimba-like pluck line, a whisper of shaker; no hard drums. Room reverb from a decaying noise tail.
import json, os, re, subprocess, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
sys.path.insert(0, '/home/user/mtgtribe/tools/movemint-clips/common')
import mtg_ending as ME
D = os.path.dirname(os.path.abspath(__file__)); SR = 48000
C = json.load(open(os.path.join(D, 'mixcues.json'))); T = C['T']; N = int(round(T * SR))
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
voice = ff(os.path.join(D, 'vo.wav'), 1, 'highpass=f=70,acompressor=threshold=-22dB:ratio=2.5:attack=6:release=120:makeup=2')[:, 0]
voice = np.pad(voice, (0, max(0, N - len(voice))))[:N]; voice *= 10 ** ((-16 - lufs(voice)) / 20)
rng = np.random.default_rng(11); tt = np.arange(N) / SR; BPM = 84; beat = 60 / BPM; bar = 4 * beat
mid = lambda m: 440.0 * 2 ** ((m - 69) / 12)
# chords as MIDI notes (voiced in the middle), bass roots
CH = [([62, 66, 69, 73, 76], 38), ([59, 62, 66, 69, 73], 35), ([55, 59, 62, 66, 69], 31), ([57, 62, 64, 66, 69], 33)]
def ep(f, n, vel=1.0):   # soft electric piano: two-operator FM with a decaying index, a gentle tremolo
    x = np.arange(n) / SR; idx = 1.6 * np.exp(-x / 0.25) + 0.25
    s = np.sin(2 * np.pi * f * x + idx * np.sin(2 * np.pi * f * x)) * np.exp(-x / 1.4) * np.clip(x / 0.006, 0, 1)
    return vel * s * (0.9 + 0.1 * np.sin(2 * np.pi * 4.5 * x))
def pluck(f, n):         # kalimba-like: a bright sine with a quick inharmonic shimmer
    x = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * x) + 0.3 * np.sin(2 * np.pi * f * 3.01 * x) * np.exp(-x / 0.08)) * np.exp(-x / 0.55) * np.clip(x / 0.003, 0, 1)
L = np.zeros((N, 2)); R = lambda a: (a, a)
epl = np.zeros(N); padl = np.zeros(N); bass = np.zeros(N); pl = np.zeros(N); sh = np.zeros(N)
nbar = int(T / bar) + 1
for k in range(nbar):
    notes, root = CH[k % 4]; b0 = k * bar
    for hit, vel in [(0.0, 1.0), (1.5 * beat, 0.6), (2.5 * beat, 0.75)]:          # gentle comping
        i = int((b0 + hit) * SR); n = min(int(1.8 * SR), N - i)
        if n <= 0: continue
        for j, m in enumerate(notes): epl[i:i + n] += ep(mid(m), n, vel) * (1.0 if j else 0.8) * np.clip(np.arange(n) / SR / (0.004 + 0.012 * j), 0, 1)
    a, b = int(b0 * SR), min(int((b0 + bar) * SR), N)
    if a < N:
        x = np.arange(b - a) / SR
        for m in notes[1:]:
            f = mid(m); padl[a:b] += (np.sin(2 * np.pi * f * x) + np.sin(2 * np.pi * f * 1.004 * x + 1.3)) * np.clip(x / 0.6, 0, 1) * np.clip((bar - x) / 0.4, 0, 1)
        for hit, ln in [(0, 1.5 * beat), (1.5 * beat, beat), (2.5 * beat, 1.5 * beat)]:   # smooth bass, sine with a soft attack
            i = int((b0 + hit) * SR); n = min(int(ln * SR), N - i)
            if n <= 0: continue
            y = np.arange(n) / SR; bass[i:i + n] += np.sin(2 * np.pi * mid(root) * y) * np.clip(y / 0.02, 0, 1) * np.clip((ln - y) / 0.06, 0, 1)
MEL = [(0, 78), (1.5, 81), (3, 76), (4, 74), (6, 73), (7, 76), (8, 78), (9.5, 81), (10.5, 83), (12, 81), (13, 78), (14, 76)]   # in beats, F#5 A5 E5 D5 ...
for rep in range(int(T / (16 * beat)) + 1):
    for bt, m in MEL:
        t0 = rep * 16 * beat + bt * beat + 2 * bar * 0
        i = int(t0 * SR); n = min(int(1.2 * SR), N - i)
        if 0 <= i < N and n > 0: pl[i:i + n] += pluck(mid(m), n)
for k in range(int(T / (beat / 2)) + 1):   # whisper of shaker on the off-beats
    i = int((k * beat / 2 + beat / 4) * SR); n = min(int(0.07 * SR), N - i)
    if 0 <= i < N and n > 0: sh[i:i + n] += rng.standard_normal(n) * np.exp(-np.arange(n) / SR / 0.02) * (0.7 if k % 2 else 0.4)
sh = sosfilt(butter(2, 6500, 'high', fs=SR, output='sos'), sh)
padl = sosfilt(butter(2, 2200, 'low', fs=SR, output='sos'), padl)
epl = sosfilt(butter(2, 5000, 'low', fs=SR, output='sos'), epl)
dry = np.stack([0.30 * epl + 0.16 * padl + 0.55 * bass + 0.10 * pl + 0.05 * sh,
                0.30 * epl + 0.16 * padl * 0.95 + 0.55 * bass + 0.13 * pl + 0.045 * sh], 1)
ir_n = int(2.2 * SR); irt = np.arange(ir_n) / SR
ir = np.stack([rng.standard_normal(ir_n), rng.standard_normal(ir_n)], 1) * np.exp(-irt / 0.55)[:, None]; ir = sosfilt(butter(2, 6000, 'low', fs=SR, output='sos'), ir, axis=0)
wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:N] for c in range(2)], 1)
wet *= np.abs(dry).max() / (np.abs(wet).max() + 1e-9)
bed = 0.8 * dry + 0.45 * wet
# level: soft under his voice, a gentle lift on the end card, a smooth fade to silence on the last frame
lv = np.full(N, 1.0); e0 = int((C['end_vo'] + 0.2) * SR); lv[e0:] = 10 ** (5 / 20)
lv = np.convolve(lv, np.ones(int(0.5 * SR)) / int(0.5 * SR), 'same')
fade = np.clip((T - tt) / 1.8, 0, 1) ** 1.5 * np.clip(tt / 0.6, 0, 1)
bed *= (lv * fade)[:, None]
bed *= 10 ** ((-30 - lufs(bed[: e0])) / 20)
write(os.path.join(D, 'bed.wav'), bed)
bank = ME.sfx_bank(SR); sfx = np.zeros(N, np.float32); cnt = {}
for kind, ts in C['sfx'].items():
    last = -9
    for t1 in sorted(ts):
        if t1 - last < (0.35 if kind == 'whoosh' else 0.06): continue
        s = bank[kind]().astype(np.float32) * ME.SFX_GAIN_AT_MINUS16 * 0.8; i = int(t1 * SR)
        if 0 <= i < N: sfx[i:i + len(s)] += s[:N - i]; last = t1; cnt[kind] = cnt.get(kind, 0) + 1
mix = voice[:, None] * np.ones((1, 2)) + bed + sfx[:, None]
write(os.path.join(D, 'mix_raw.wav'), mix)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(D, 'mix_raw.wav'), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), os.path.join(D, 'mix.wav')], check=True)
o = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', os.path.join(D, 'mix.wav'), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
print('mix.wav', re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1], 'LUFS, true peak', re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)[-1], cnt)
