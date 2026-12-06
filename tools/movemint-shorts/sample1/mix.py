# Sample short mix: the host's voice, a light upbeat bed (composed here, 100 bpm, Am F C G), the four signature sounds.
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
rng = np.random.default_rng(5); tt = np.arange(N) / SR; BPM = 100; beat = 60 / BPM
def env_at(times, dur, decay):
    e = np.zeros(N)
    for t0 in times:
        i = int(t0 * SR); n = min(int(dur * SR), N - i)
        if n > 0: x = np.arange(n) / SR; e[i:i + n] += np.exp(-x / decay)
    return e
nb = int(T / beat) + 1; beats = [k * beat for k in range(nb)]
# kick: pitch-swept sine on every beat
kick = np.zeros(N)
for t0 in beats:
    i = int(t0 * SR); n = min(int(0.35 * SR), N - i)
    if n <= 0: continue
    x = np.arange(n) / SR; f = 48 + 90 * np.exp(-x / 0.03)
    kick[i:i + n] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x / 0.12)
clap = sosfilt(butter(2, [900, 5000], 'band', fs=SR, output='sos'), rng.standard_normal(N)) * env_at([b for k, b in enumerate(beats) if k % 2 == 1], 0.2, 0.05)
hat = sosfilt(butter(2, 7000, 'high', fs=SR, output='sos'), rng.standard_normal(N)) * env_at([k * beat / 2 + beat / 2 * 0 for k in range(2 * nb)], 0.06, 0.015)
chords = [(110.0, 130.81, 164.81), (87.31, 110.0, 130.81), (130.81, 164.81, 196.0), (98.0, 123.47, 146.83)]   # Am F C G
pad = np.zeros(N); bass = np.zeros(N); bar = 4 * beat
for k in range(int(T / bar) + 1):
    a, b = int(k * bar * SR), min(int((k + 1) * bar * SR), N)
    if a >= N: break
    x = np.arange(b - a) / SR; ch = chords[k % 4]
    pad[a:b] = sum(np.sin(2 * np.pi * f * 2 * x) + 0.5 * np.sin(2 * np.pi * f * 2 * 1.003 * x) for f in ch) * np.clip(x / 0.25, 0, 1)
    for j in range(8):   # eighth-note bass pulse on the root
        s0 = int(j * beat / 2 * SR)
        if a + s0 >= b: break
        n = min(int(beat / 2 * SR), b - a - s0); y = np.arange(n) / SR
        bass[a + s0:a + s0 + n] += np.sin(2 * np.pi * ch[0] * y) * np.exp(-y / 0.18)
pad = sosfilt(butter(2, 1800, 'low', fs=SR, output='sos'), pad)
bed = 0.9 * kick + 0.25 * clap + 0.12 * hat + 0.10 * pad + 0.45 * bass
# arpeggio sparkle in the call to action and the end card
arp = np.zeros(N); notes = [440.0, 523.25, 659.25, 783.99]
for k in range(int((T - C['end_vo'] + 4) / (beat / 2))):
    t0 = C['end_vo'] - 3.5 + k * beat / 2; i = int(t0 * SR); n = min(int(0.4 * SR), N - i)
    if i < 0 or n <= 0: continue
    y = np.arange(n) / SR; arp[i:i + n] += np.sin(2 * np.pi * notes[k % 4] * y) * np.exp(-y / 0.15)
bed = bed + 0.18 * arp
bed = np.stack([bed, bed], 1)
# level: well under the voice while she talks, lifting a little on the end card, fading to silence on the last frame
lv = np.full(N, 10 ** (-1 / 20)); e0 = int((C['end_vo'] + 0.2) * SR); lv[e0:] = 10 ** (4 / 20)
lv = np.convolve(lv, np.ones(int(0.3 * SR)) / int(0.3 * SR), 'same')
fade = np.clip((T - tt) / 1.6, 0, 1) ** 1.5 * np.clip(tt / 0.15, 0, 1)
bed *= (lv * fade)[:, None]
bed *= 10 ** ((-31 - lufs(bed[: e0])) / 20)
bank = ME.sfx_bank(SR); sfx = np.zeros(N, np.float32); cnt = {}
for kind, ts in C['sfx'].items():
    last = -9
    for t1 in sorted(ts):
        if t1 - last < (0.35 if kind == 'whoosh' else 0.06): continue
        s = bank[kind]().astype(np.float32) * ME.SFX_GAIN_AT_MINUS16; i = int(t1 * SR)
        if 0 <= i < N: sfx[i:i + len(s)] += s[:N - i]; last = t1; cnt[kind] = cnt.get(kind, 0) + 1
mix = voice[:, None] * np.ones((1, 2)) + bed + sfx[:, None]
write(os.path.join(D, 'mix_raw.wav'), mix)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(D, 'mix_raw.wav'), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), os.path.join(D, 'mix.wav')], check=True)
o = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', os.path.join(D, 'mix.wav'), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
print('mix.wav', re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1], 'LUFS, true peak', re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)[-1], cnt)
