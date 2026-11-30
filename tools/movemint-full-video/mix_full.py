# Sound for MTG's full MoveMint video (the main part, before his signature ending): Scott's voice cleaned and levelled, a soft
# music bed far under it (it ducks while he talks and fades before the ending), and the signature whoosh and pop on the graphics.
import json, re, subprocess, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt
sys.path.insert(0, '/tmp/claude-0/-home-user-mtgtribe/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/tut1/build/sig')
import mtg_ending as ME
SR = 48000; TL = json.load(open('tl.json')); T = TL['T']
def ff(path, af=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', path] + (['-af', af] if af else []) + ['-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()
def write(path, x):
    x = np.clip(x, -1, 1); st = np.stack([x, x], 1) if x.ndim == 1 else x
    with wave.open(path, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
def lufs(x):
    write('_m.wav', x); out = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', '_m.wav', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', out)[-1])
vf = ('highpass=f=85,lowpass=f=11500,afftdn=nf=-28:nr=12,equalizer=f=220:t=q:w=1.1:g=-2.5,equalizer=f=3000:t=q:w=1.0:g=3,equalizer=f=6500:t=q:w=1.2:g=1.5,'
      'acompressor=threshold=-22dB:ratio=3:attack=5:release=110:makeup=3,deesser=i=0.25')
voice = ff('talk.mov', vf); N = int(round(T * SR)); voice = np.pad(voice, (0, max(0, N - len(voice))))[:N]
voice *= 10 ** ((-16 - lufs(voice)) / 20)
# ---- the bed: a slow four-chord pad (F, Am, Dm, Bb), 8 s a chord, soft air; ducks under the voice
tt = np.arange(N) / SR; rng = np.random.default_rng(5)
CH = [[87.31, 130.81, 174.61, 220.0, 261.63], [110.0, 164.81, 220.0, 261.63, 329.63], [73.42, 146.83, 174.61, 220.0, 293.66], [58.27, 116.54, 174.61, 233.08, 293.66]]
pad = np.zeros(N, np.float32); L = 8.0
for k in range(int(T // L) + 2):
    a = int(k * L * SR); b = min(N, int((k + 1) * L * SR + 2.0 * SR))
    if a >= N: break
    x = np.arange(b - a) / SR; env = np.clip(x / 1.8, 0, 1) ** 1.6 * np.clip((L + 2.0 - x) / 2.0, 0, 1)
    for f in CH[k % 4]:
        ph = rng.random() * 6.28
        pad[a:b] += (np.sin(2 * np.pi * f * x + ph) + 0.6 * np.sin(2 * np.pi * f * 1.003 * x + ph * 1.7) + 0.12 * np.sin(4 * np.pi * f * x)) * env * 0.2
pad = sosfilt(butter(2, 1800, 'low', fs=SR, output='sos'), pad)
air = sosfilt(butter(2, [2500, 8000], 'band', fs=SR, output='sos'), rng.standard_normal(N)) * 0.02
bed = (pad + air).astype(np.float32)
env_v = np.sqrt(np.convolve(voice ** 2, np.ones(int(0.25 * SR)) / int(0.25 * SR), 'same'))
duck = 1 - 0.45 * np.clip(env_v / (env_v.max() * 0.25 + 1e-9), 0, 1)
fade = np.clip(tt / 2.0, 0, 1) * np.clip((T - 0.4 - tt) / 3.0, 0, 1)
bed *= duck * fade; bed *= 10 ** ((-32 - lufs(bed[: int((T - 4) * SR)])) / 20)
# ---- the signature sounds: a whoosh in and out of every graphic, a pop on the hook
bank = ME.sfx_bank(SR); sfx = np.zeros(N, np.float32)
def put(kind, t, g=1.0):
    s = bank[kind]().astype(np.float32) * ME.SFX_GAIN_AT_MINUS16 * g; i = int(t * SR)
    if 0 <= i < N: sfx[i:i + len(s)] += s[:N - i]
put('pop', 0.05, 0.8)
for g in TL['gr']: put('whoosh', g['t0'], 0.75); put('whoosh', g['t1'] - 0.15, 0.5)
mix = voice + bed + sfx
write('main_mix_raw.wav', mix)
p1 = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', 'main_mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(p1[p1.rfind('{'):p1.rfind('}') + 1])
af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
      f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'main_mix_raw.wav', '-af', af, '-ar', str(SR), 'main_mix.wav'], check=True)
o = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', 'main_mix.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
print('main_mix.wav', re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1], 'LUFS, true peak', re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)[-1], 'length', round(T, 2))
