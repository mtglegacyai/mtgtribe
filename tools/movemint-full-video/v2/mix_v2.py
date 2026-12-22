# v2 sound: Scott's voice cleaned and levelled (as v1), the new melodic bed (v2/music/bed.wav, stereo) riding softly under him with a
# smooth duck, the signature whoosh on every graphic, a soft tick on every chapter title, a pop on the hook. Loudness -14 LUFS, TP -1.5.
import json, re, subprocess, sys, wave, os
import numpy as np
sys.path.insert(0, '/tmp/claude-0/-home-user-mtgtribe/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/tut1/build/sig')
import mtg_ending as ME
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SR = 48000; TL = json.load(open('tl.json')); T = TL['T']; N = int(round(T * SR))
BED_LUFS = float(os.environ.get('BED_LUFS', '-32.5'))
def ff(path, af=None, ch=1):
    cmd = ['ffmpeg', '-v', 'error', '-i', path] + (['-af', af] if af else []) + ['-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-']
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy(); return x.reshape(-1, ch) if ch > 1 else x
def write(path, x):
    x = np.clip(x, -1, 1); st = np.stack([x, x], 1) if x.ndim == 1 else x
    with wave.open(path, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
def lufs(x):
    write('v2/_m.wav', x); out = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', 'v2/_m.wav', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', out)[-1])
def movavg(x, n):
    c = np.cumsum(np.concatenate([[0.0], x])); y = (c[n:] - c[:-n]) / n; p = len(x) - len(y); return np.concatenate([np.full(p // 2, y[0]), y, np.full(p - p // 2, y[-1])])
vf = ('highpass=f=85,lowpass=f=11500,afftdn=nf=-28:nr=12,equalizer=f=220:t=q:w=1.1:g=-2.5,equalizer=f=3000:t=q:w=1.0:g=3,equalizer=f=6500:t=q:w=1.2:g=1.5,'
      'acompressor=threshold=-22dB:ratio=3:attack=5:release=110:makeup=3,deesser=i=0.25')
voice = ff('talk.mov', vf); voice = np.pad(voice, (0, max(0, N - len(voice))))[:N]; voice *= 10 ** ((-16 - lufs(voice)) / 20)
bed = ff('v2/music/bed.wav', None, 2); bed = np.pad(bed, ((0, max(0, N - len(bed))), (0, 0)))[:N]
# smooth duck: voice level -> gain, attack ~150 ms, release ~700 ms (one-pole on a 20 ms RMS)
rms = np.sqrt(movavg(voice ** 2, int(0.02 * SR))); hop = 240; r = rms[::hop]
thr = np.percentile(r[r > 1e-4], 30) if (r > 1e-4).any() else 1e-3
act = np.clip((r / (thr * 1.6)), 0, 1) ** 0.7
g = np.zeros_like(act); a_up = 1 - np.exp(-hop / SR / 0.15); a_dn = 1 - np.exp(-hop / SR / 0.7)
for i in range(len(act)): prev = g[i - 1] if i else 0; g[i] = prev + (a_up if act[i] > prev else a_dn) * (act[i] - prev)
duck_db = -6.5 * g; duck = 10 ** (np.interp(np.arange(N), np.arange(len(g)) * hop, duck_db) / 20)
tt = np.arange(N) / SR; fade = np.clip(tt / 1.5, 0, 1) * np.clip((T - 0.35 - tt) / 3.5, 0, 1)
bed = bed * (duck * fade)[:, None]
bed *= 10 ** ((BED_LUFS - lufs(bed[: int((T - 4) * SR)])) / 20)
bank = ME.sfx_bank(SR); sfx = np.zeros(N, np.float32)
def put(kind, t, gn=1.0):
    s = bank[kind]().astype(np.float32) * ME.SFX_GAIN_AT_MINUS16 * gn; i = int(t * SR)
    if 0 <= i < N: sfx[i:i + len(s)] += s[:N - i]
put('pop', 0.05, 0.7)
wh = []
for gr in TL['gr']: put('whoosh', gr['t0'] - 0.22, 0.6); put('whoosh', gr['t1'] - 0.2, 0.38); wh += [gr['t0'] - 0.22, gr['t1'] - 0.2]
for s, d in TL['titles'][1:]:
    if min(abs(s - w) for w in wh) > 0.6: put('tick', s, 0.32)
mix = np.stack([voice + sfx, voice + sfx], 1) + bed
write('v2/main_mix_raw.wav', mix)
p1 = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', 'v2/main_mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(p1[p1.rfind('{'):p1.rfind('}') + 1])
af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
      f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'v2/main_mix_raw.wav', '-af', af, '-ar', str(SR), 'v2/main_mix.wav'], check=True)
o = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', 'v2/main_mix.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
print('v2/main_mix.wav', re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1], 'LUFS, true peak', re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)[-1], 'length', round(T, 2),
      '| bed alone', round(lufs(bed), 1), 'LUFS, duck median', round(float(np.median(duck_db)), 1), 'dB')
