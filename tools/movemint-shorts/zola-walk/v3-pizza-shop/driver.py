# driver.py calm_words.json src_words.json calm.wav src.wav out.wav
# Re-times a DRIVER reading (src) phrase by phrase onto the final calm reading, to drive the avatar take only (never heard).
# Both word lists have the same number of words (src may use calmer stand-in words, one for one); phrases break where the
# calm reading pauses 0.2 s or more; each src phrase [s-0.04, e+0.08] is atempo'd to the calm phrase length, 12 ms fades.
import sys, json, subprocess, numpy as np, tempfile, os
SR = 44100
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout, np.float32).copy()
cw, fw, cwav, fwav, dst = sys.argv[1:6]
c = json.load(open(cw)); f = json.load(open(fw)); assert len(c) == len(f), (len(c), len(f))
calm = load(cwav); flat = load(fwav)
out = np.zeros(len(calm), np.float32)
br = [0] + [i for i in range(1, len(c)) if c[i][1] - c[i-1][2] >= 0.2] + [len(c)]
P, Q = 0.04, 0.08
for a, b in zip(br, br[1:]):
    cs, ce = c[a][1] - P, c[b-1][2] + Q; fs, fe = max(0, f[a][1] - P), f[b-1][2] + Q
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
    print(f'{c[a][0]:>8s}..{c[b-1][0]:<8s} -> {f[a][0]:>8s}..{f[b-1][0]:<8s} calm {cs:6.2f}-{ce:6.2f} tempo {ratio:.3f}')
subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_s16le','-y',dst], input=out.tobytes(), check=True)
print('driver', len(out)/SR, 's; calm', len(calm)/SR)
