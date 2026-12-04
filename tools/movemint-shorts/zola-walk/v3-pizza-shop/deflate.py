# deflate.py in.wav out.wav mode : make the avatar's DRIVER voice calmer without changing its timing (never heard in the video)
#   speech : same words, pitch movement cut to 35 %, pitch down 4 %, formants down 6 % (less "smiling" tone), loudness evened
#   hum    : rhythm and loudness only: steady pitch and one averaged vowel colour (no words, no emotion cues)
import sys, subprocess, numpy as np, pyworld as pw
SR = 24000
src, dst, mode = sys.argv[1], sys.argv[2], sys.argv[3]
x = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','1','-ar',str(SR),'-f','f64le','-'],capture_output=True).stdout, np.float64).copy()
f0, t = pw.harvest(x, SR, frame_period=5.0); sp = pw.cheaptrick(x, f0, t, SR); ap = pw.d4c(x, f0, t, SR)
v = f0 > 0; med = np.median(f0[v])
if mode == 'speech':
    f0n = np.where(v, med * 0.96 * (np.maximum(f0, 1) / med) ** 0.35, 0)
    k = np.arange(sp.shape[1]); src_k = k / 0.94
    sp = np.stack([np.interp(src_k, k, row, right=row[-1]) for row in sp])
else:
    f0n = np.where(v, med * 0.97, 0)
    e = sp.sum(1, keepdims=True); mean_shape = (sp[v] / e[v]).mean(0)
    sp = np.where(v[:, None], mean_shape[None, :] * e, sp)
y = pw.synthesize(f0n, sp, ap, SR, frame_period=5.0)
# even out loudness: 60 ms RMS envelope, push toward the median level (strength 0.45)
win = int(0.06 * SR); env = np.sqrt(np.convolve(y ** 2, np.ones(win) / win, 'same')) + 1e-6
ref = np.median(env[env > env.max() * 0.05]); g = np.clip((ref / env) ** 0.45, 0.5, 2.0); g[env < ref * 0.08] = 1.0
g = np.convolve(g, np.hanning(win) / np.hanning(win).sum(), 'same'); y = y * g
y = y / (np.abs(y).max() + 1e-9) * 0.7
subprocess.run(['ffmpeg','-v','error','-f','f64le','-ar',str(SR),'-ac','1','-i','-','-ar','44100','-c:a','pcm_s16le','-y',dst], input=y.astype(np.float64).tobytes(), check=True)
print(dst, len(y) / SR, 's, median pitch', round(med, 1))
