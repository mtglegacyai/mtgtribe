# self-checks on the finished file before the review panel: picture vs card frames, voice lag, codec bursts, loudness, end strip
import json, subprocess, numpy as np, cv2, re, os
os.chdir('/tmp/claude-0/-home-user/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/fv')
F = 'v2/MoveMint-Explained-Full-Video-MTG-v2.mp4'; TL = json.load(open('tl.json')); T = TL['T']; L = json.load(open('v2/layout.json'))['card']
def frame(path, t, w=None, h=None):
    o = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.4f}', '-i', path, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    W, H = (w, h) if w else (1080, 1920); return np.frombuffer(o, np.uint8).reshape(H, W, 3).astype(np.float32)
# 1. picture: final frame n against card frames n-1, n, n+1 (only where no graphic is on the card)
cov = lambda t: any(g['t0'] - 0.3 <= t <= g['t1'] + 0.3 for g in TL['gr'])
ts = [t for t in np.linspace(5, T - 3, 60) if not cov(t)][:40]; offs = []
for t in ts:
    n = int(round(t * 30)); f = frame(F, n / 30 + 0.001)[L['y'] + 60:L['y'] + L['h'] - 60, L['x'] + 60:L['x'] + L['w'] - 60]
    e = []
    for d in (-1, 0, 1):
        c = frame('v3/card_talk.mp4', (n + d) / 30 + 0.001, 940, 1175)[60:-60, 60:-60]; e.append(np.abs(cv2.resize(f, (205, 264)) - cv2.resize(c, (205, 264))).mean())
    offs.append(int(np.argmin(e)) - 1)
print('picture offset vs card frames (want all 0):', {k: offs.count(k) for k in set(offs)})
# 2. voice lag: final audio vs voice_raw (cross-correlation), want about 0 ms
def aud(path, t, d, ch=1):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-t', str(d), '-i', path, '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float)
lags = []
for t in (40, 120, 200, 280, 360, 440):
    a = aud('v3/voice_raw.wav', t, 6); b = aud(F, t - 0.1, 6.2)
    c = [np.dot(a[:-1], b[k:k + len(a) - 1]) for k in range(0, 9600, 24)]; lags.append((np.argmax(c) * 24 - 4800) / 48)
print('voice lag final vs voice_raw ms (want ~0):', lags)
# 3. codec bursts: final minus main_mix above 5 kHz, compared with the mix's own HF level
from scipy.signal import butter, sosfilt
m = aud('v3/main_mix.wav', 0, T - 0.5); f = aud(F, 0, T - 0.5); n = min(len(m), len(f)); sos = butter(4, 5000, 'hp', fs=48000, output='sos')
r = sosfilt(sos, f[:n] - m[:n]); hm = sosfilt(sos, m[:n]); W = 480
rr = np.sqrt((r[:len(r) // W * W].reshape(-1, W) ** 2).mean(1)); hh = np.sqrt((hm[:len(hm) // W * W].reshape(-1, W) ** 2).mean(1))
bad = np.where((rr > 2 * np.maximum(hh, 1e-4)) & (rr > 10 ** (-40 / 20)))[0]
print('codec bursts above 5 kHz (10 ms windows, residual > 2x mix HF and > -40 dBFS):', len(bad), [round(i * W / 48000, 2) for i in bad[:10]])
# 4. loudness
o = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', F, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
print('loudness', re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1], 'LUFS; LRA', re.findall(r'LRA:\s+(-?[\d.]+) LU', o)[-1], '; true peak', re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)[-1])
# 5. the end strip, T-0.8 to T+0.6 every 2 frames
strip = [cv2.resize(frame(F, T - 0.8 + k / 15), (216, 384)) for k in range(21)]
cv2.imwrite('v3/qa3/end_strip.jpg', cv2.cvtColor(np.vstack([np.hstack(strip[i:i + 7]) for i in (0, 7, 14)]).astype(np.uint8), cv2.COLOR_RGB2BGR))
p = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,profile,level,pix_fmt,color_space,r_frame_rate,nb_frames,sample_rate:format=duration,size', '-of', 'compact', F], capture_output=True, text=True).stdout
print(p)
