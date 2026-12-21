import json, sys, subprocess, numpy as np
wav, lips = sys.argv[1], sys.argv[2]
x = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',wav,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout, np.float32)
h = 160; n = len(x)//h; e = np.log(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1)) + 1e-4)
L = json.load(open(lips)); t = np.array([a for a, b in L]); g = np.array([b if b is not None else np.nan for a, b in L], float); ok = ~np.isnan(g)
tt = np.arange(0, t[-1], 0.01); j = np.interp(tt, t[ok], g[ok])
m = min(len(e), len(j)); z = lambda a: (lambda b: (b - b.mean()) / (b.std() + 1e-9))(a - np.convolve(a, np.ones(51)/51, 'same'))
E, J = z(e[:m]), z(j[:m]); best = max((np.corrcoef(E[max(0,-k):m-max(0,k)], J[max(0,k):m-max(0,-k)])[0,1], k) for k in range(-30, 31))
print(f'lips follow the sound by {best[1]*10:+d} ms (r={best[0]:.2f})')
