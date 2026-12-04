# Run from the work folder (s/ holds the voices and their word lists). The final voice is the calm reading; this one only drives the take.
# Flat V3 reading (expressiveness 0) re-timed phrase by phrase onto the calm reading, to drive the avatar take only.
import json, subprocess, numpy as np, tempfile, os
SR = 44100
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout, np.float32).copy()
c = json.load(open('s/words_tts_calm.json')); f = json.load(open('s/words_tts_flat.json'))
assert [x[0] for x in c] == [x[0] for x in f]
calm = load('s/vo_calm_raw.wav'); flat = load('s/vo_flat_dl.wav')
out = np.zeros(len(calm), np.float32)
# phrases: break where the calm reading pauses 0.2 s or more
br = [0] + [i for i in range(1, len(c)) if c[i][1] - c[i-1][2] >= 0.2] + [len(c)]
P, Q = 0.04, 0.08
for a, b in zip(br, br[1:]):
    cs, ce = c[a][1] - P, c[b-1][2] + Q; fs, fe = f[a][1] - P, f[b-1][2] + Q
    seg = flat[int(fs*SR):int(fe*SR)]
    ratio = (fe - fs) / (ce - cs)
    with tempfile.TemporaryDirectory() as td:
        i, o = os.path.join(td, 'i.wav'), os.path.join(td, 'o.f32')
        subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-y',i], input=seg.tobytes(), check=True)
        subprocess.run(['ffmpeg','-v','error','-i',i,'-af',f'atempo={ratio:.5f}','-f','f32le','-ac','1','-ar',str(SR),'-y',o], check=True)
        s = np.fromfile(o, np.float32)
    n = int(round((ce - cs) * SR)); s = s[:n]
    fade = int(0.012 * SR); w = np.ones(len(s), np.float32); w[:fade] = np.linspace(0, 1, fade); w[-fade:] = np.linspace(1, 0, fade)
    st = int(cs * SR); out[st:st+len(s)] += (s * w)[:len(out)-st]
    print(f'{c[a][0]:>8s}..{c[b-1][0]:<8s} calm {cs:6.2f}-{ce:6.2f} flat {fs:6.2f}-{fe:6.2f} tempo {ratio:.3f}')
subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_s16le','-y','s/vo_driver.wav'], input=out.tobytes(), check=True)
print('driver', len(out)/SR, 's; calm', len(calm)/SR)
