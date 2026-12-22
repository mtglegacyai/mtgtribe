# Sample 3 mix: the founder's cleaned voice, the four signature sounds, and (MTG, 29 Nov 2026: no theme song on these clips)
# a calm outro composed here: a warm pad chord, a soft bell melody and a little air, fading to silence on the last frame.
import json, os, re, subprocess, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
sys.path.insert(0, '/tmp/claude-0/-home-user-mtgtribe/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/tut1/build/sig')
import mtg_ending as ME
D = os.path.dirname(os.path.abspath(__file__)); SR = 48000
TL = json.loads(open(os.path.join(D, 'stage/timeline.js')).read()[len('window.TL='):].rstrip().rstrip(';'))
C = json.load(open(os.path.join(D, 'mixcues.json'))); T = TL['T']; N = int(round(T * SR))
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
vf = ('highpass=f=80,lowpass=f=12000,afftdn=nf=-30:nr=10,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.0:g=3,'
      'acompressor=threshold=-24dB:ratio=3:attack=6:release=120:makeup=3,deesser=i=0.2')
voice = ff(os.path.join(D, 'talk_raw.wav'), 1, vf)[:, 0]
voice = np.pad(voice, (0, max(0, N - len(voice))))[:N]; voice *= 10 ** ((-16 - lufs(voice)) / 20)

# ---- the outro: Fmaj9 pad (F2 A2 C3 E3 G3 A3), a five note bell line (C5 E5 G5 A5 C6 shape), soft air; reverb from a decaying noise tail
t0 = C.get('outroFrom', TL['end'] - 0.15); L = N - int(t0 * SR); tt = np.arange(L) / SR; dur = L / SR   # clip 5: it starts softly under the last line
rng = np.random.default_rng(3)
def note(f, a=1.0, det=0.0016):
    ph = rng.random(3) * 6.283
    return a * (np.sin(2 * np.pi * f * tt + ph[0]) + np.sin(2 * np.pi * f * (1 + det) * tt + ph[1]) + 0.22 * np.sin(2 * np.pi * 2 * f * tt + ph[2]) + 0.06 * np.sin(2 * np.pi * 3 * f * tt))
pad = sum(note(f, a) for f, a in [(87.31, .55), (110.0, .45), (130.81, .5), (164.81, .4), (196.0, .32), (220.0, .25)])
pad *= np.clip(tt / 1.6, 0, 1) ** 1.5 * (0.85 + 0.15 * np.sin(2 * np.pi * 0.18 * tt))                 # slow swell, gentle breathing
pad = sosfilt(butter(2, 2400, 'low', fs=SR, output='sos'), pad)
bell = np.zeros(L)
for k, (f, at) in enumerate([(523.25, 0.55), (659.25, 1.25), (783.99, 1.95), (880.0, 2.75), (1046.5, 3.75), (880.0, 5.0), (783.99, 6.2)]):
    i = int(at * SR)
    if i >= L: break
    x = tt[:L - i]; env = np.exp(-x / 1.15) * np.clip(x / 0.004, 0, 1)
    bell[i:] += (0.9 * np.sin(2 * np.pi * f * x) + 0.18 * np.sin(2 * np.pi * f * 2.756 * x) * np.exp(-x / 0.25)) * env * (0.75 if k < 5 else 0.5)
air = sosfilt(butter(2, [3000, 9000], 'band', fs=SR, output='sos'), rng.standard_normal(L)) * 0.035 * np.clip(tt / 2.5, 0, 1)
dry = np.stack([pad * 0.30 + bell * 0.20 + air, pad * 0.30 + bell * 0.20 + air * 0.9], 1)
ir_n = int(2.6 * SR); irt = np.arange(ir_n) / SR
ir = np.stack([rng.standard_normal(ir_n), rng.standard_normal(ir_n)], 1) * np.exp(-irt / 0.7)[:, None]; ir = sosfilt(butter(2, 5000, 'low', fs=SR, output='sos'), ir, axis=0)
wet = np.stack([fftconvolve(dry[:, c], ir[:, c])[:L] for c in range(2)], 1); wet /= np.abs(wet).max() + 1e-9; dry /= np.abs(dry).max() + 1e-9
out = 0.62 * dry + 0.55 * wet
fade_in = np.clip(tt / 0.9, 0, 1) ** 2; fade_out = np.clip((dur - tt) / 2.2, 0, 1) ** 1.6                    # fades to silence on the last frame
out *= (fade_in * fade_out)[:, None]
out *= 10 ** ((-26.5 - lufs(out[: int((dur - 2.2) * SR)])) / 20)                                                # calm, under the level of his voice
te = TL['end'] - t0; duck = 10 ** (-9 / 20) + (1 - 10 ** (-9 / 20)) * np.clip((tt - (te - 0.3)) / 0.6, 0, 1)   # 9 dB under his voice, full at the end card
out *= duck[:, None]
outro = np.zeros((N, 2), np.float32); outro[int(t0 * SR):] = out
write(os.path.join(D, 'outro.wav'), outro[int(t0 * SR):])

bank = ME.sfx_bank(SR); sfx = np.zeros(N, np.float32); cnt = {}
for kind, ts in C['sfx'].items():
    last = -9
    for t1 in sorted(ts):
        if t1 - last < (0.35 if kind == 'whoosh' else 0.06): continue
        g = ME.SFX_GAIN_AT_MINUS16 * (0.55 if t1 >= TL['end'] - 0.05 else 1.0)                             # the end stays soft
        s = bank[kind]().astype(np.float32) * g; i = int(t1 * SR)
        if 0 <= i < N: sfx[i:i + len(s)] += s[:N - i]; last = t1; cnt[kind] = cnt.get(kind, 0) + 1
mix = voice[:, None] * np.ones((1, 2)) + outro + sfx[:, None]
write(os.path.join(D, 'mix_raw.wav'), mix)
p1 = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', os.path.join(D, 'mix_raw.wav'), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(p1[p1.rindex('{'):p1.rindex('}') + 1])
af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(D, 'mix_raw.wav'), '-af', af, '-ar', str(SR), os.path.join(D, 'mix.wav')], check=True)
o = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', os.path.join(D, 'mix.wav'), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
print('mix.wav', re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1], 'LUFS, true peak', re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)[-1], 'dBFS, sounds', cnt, 'outro from', round(t0, 2), 'to', T)
