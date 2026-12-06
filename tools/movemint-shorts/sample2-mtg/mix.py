# Sample 2 mix: MTG's V3 voice at -16 LUFS, his theme song "They Call Me MTG" in full (51.4 s) at half his usual level
# (-29 LUFS: MTG asked for half, then half again, 3 Dec 2026; his usual level is about -17), ending on the last frame, the four signature sounds; master -14 LUFS, TP -1.5.
# The song file is MTG's own: kept outside the repository (THEME env or theme.mp3 next to this script).
import json, os, re, subprocess, sys, wave
import numpy as np
sys.path.insert(0, '/home/user/mtgtribe/tools/movemint-clips/common')
import mtg_ending as ME
D = os.path.dirname(os.path.abspath(__file__)); SR = 48000
THEME = os.environ.get('THEME') or os.path.join(D, 'theme.mp3'); TRACK_LUFS = float(os.environ.get('TRACK_LUFS', '-29'))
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
# the song, whole, a soft dip where the voice lives, its own level set over its full length, then placed to end on the last frame
song = ff(THEME, 2, 'equalizer=f=2500:t=q:w=1.2:g=-3')
song *= 10 ** ((TRACK_LUFS - lufs(song)) / 20)
off = N - len(song)
bed = np.zeros((N, 2), np.float32)
if off >= 0: bed[off:] = song
else: bed[:] = song[-off:]
tt = np.arange(N) / SR; s0 = max(off, 0) / SR
lv = np.clip((tt - s0) / 0.4, 0, 1)                     # a short fade in where the song starts
e0 = int((C['end_vo'] + 0.15) * SR); lift = np.ones(N); lift[e0:] = 10 ** (3 / 20)
lift = np.convolve(lift, np.ones(int(0.6 * SR)) / int(0.6 * SR), 'same'); lift[-int(0.3 * SR):] = lift[-int(0.3 * SR) - 1]
bed *= (lv * lift)[:, None]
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
print('song starts at', round(s0, 2), 's, song length', round(len(song) / SR, 2), '| mix.wav', re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1], 'LUFS, true peak', re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)[-1], cnt)
