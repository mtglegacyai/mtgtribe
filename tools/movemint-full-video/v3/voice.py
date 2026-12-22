# Scott's voice on the exact edit timeline: audio only, straight from the source (no video in the concat, so no frame padding and
# no drift), every join a 30 ms equal-power crossfade over the room tone on both sides (never a dip to silence), then 5% faster.
# Writes v3/voice_raw.wav (48 kHz mono float), the input of the mix.
import json, subprocess, numpy as np, wave
SR = 48000; E = json.load(open('edl.json')); SEGS = E['segs']; SP = E['speed']; T = E['T']
W = json.load(open('v3/words_src.json'))
A = np.fromfile('v3/src48.f32', np.float32)
XF = 0.030; P = XF / 2
PAD_OVR = {624.20: 0.005, 396.645: 0.005, 398.155: 0.005, 25.815: 0.008, 178.355: 0.005, 178.89: 0.005,
           490.57: 0.005, 526.67: 0.008, 527.22: 0.008, 404.455: 0.025, 17.55: 0.006}   # 404.455: the nasal tail of 'token.' fades over 50 ms   # tight joins in running speech: a 10 ms fade
def pad_room(t, side):                           # how far a join may reach into the removed audio without touching a word there
    for k, v in PAD_OVR.items():
        if abs(t - k) < 0.002: return v
    if side == 'after':
        nxt = [w[0] for w in W if w[0] > t + 0.003]; lim = (min(nxt) - t - 0.005) if nxt else P
    else:
        prv = [w[1] for w in W if w[1] < t - 0.003]; lim = (t - max(prv) - 0.005) if prv else P
    return max(0.004, min(P, lim))
total = sum(b - a for o0, a, b, k in SEGS); N = int(round(total * SR)) + SR
out = np.zeros(N, np.float32); pos = 0.0; small = 0
for i, (o0, a, b, k) in enumerate(SEGS):
    pa = 0.0 if i == 0 else pad_room(a, 'before'); pb = 0.025 if i == len(SEGS) - 1 else pad_room(b, 'after')
    small += (pa < P - 1e-6) + (pb < P - 1e-6)
    x = A[int(round((a - pa) * SR)):int(round((b + pb) * SR))].astype(np.float64)
    na, nb = int(round(2 * pa * SR)), int(round(2 * pb * SR))
    w = np.ones(len(x))
    if na: w[:na] = np.sin(np.pi / 2 * (np.arange(na) + 0.5) / na)
    if nb: w[-nb:] = np.cos(np.pi / 2 * (np.arange(nb) + 0.5) / nb)
    s0 = int(round((pos - pa) * SR)); out[s0:s0 + len(x)] += (x * w).astype(np.float32)
    pos += b - a
out = out[:int(round(total * SR))]
open('v3/voice_src.f32', 'wb').write(out.tobytes())
st = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', 'v3/voice_src.f32', '-af', f'atempo={SP}',
                     '-c:a', 'pcm_f32le', 'v3/voice_raw.wav'], check=True)
d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'v3/voice_raw.wav'], capture_output=True, text=True).stdout)
print('joins', len(SEGS) - 1, '(pads shortened near a word:', small, ') source', round(total, 3), 's -> voice', round(d, 3), 's; edit T', T)
