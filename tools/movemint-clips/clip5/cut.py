# Clip 5 edit, 6% faster: talk_raw.wav, segs.json ([out_start, in, out, vmin]) and the founder tile frames named by source frame.
# vmin: the first frame allowed on screen for that line (the call shows another person's name card just before it).
import json, subprocess, os, numpy as np
from scipy.io import wavfile
E = json.load(open('edl.json')); SRC = '../src/founder.mp4'; SPEED = 1.06; FPS = 25
GAP = {5: 0.3, 6: 0.2, 7: 0.2, 9: 0.45, 10: 0.25}                           # a breath (1x seconds) before these lines
os.makedirs('seg', exist_ok=True); os.makedirs('raw', exist_ok=True)
parts, segs, c = [], [], 0.0
for k, e in enumerate(E):
    i, o = e[0], e[1]; vmin = e[2] if len(e) > 2 else i; d = o - i; a = f'seg/a{k}.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{i:.3f}', '-i', SRC, '-t', f'{d:.3f}', '-vn', '-ac', '1', '-ar', '48000',
                    '-af', f'afade=t=in:d=0.015,afade=t=out:st={d - 0.015:.3f}:d=0.015', a], check=True)
    if k in GAP: parts.append(np.zeros(int(GAP[k] * 48000), np.int16)); c += GAP[k]
    parts.append(wavfile.read(a)[1]); segs.append([round(c / SPEED, 4), i, o, vmin]); c += d
    f0, f1 = int(np.floor(vmin * FPS)), int(np.ceil(o * FPS))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{f0 / FPS:.3f}', '-i', SRC, '-frames:v', str(f1 - f0 + 1), '-vf', 'crop=192:344:223:0',
                    '-start_number', str(f0), 'raw/s%06d.png'], check=True)
wavfile.write('cat.wav', 48000, np.concatenate(parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'cat.wav', '-af', f'atempo={SPEED}', 'talk_raw.wav'], check=True)
json.dump({'speed': SPEED, 'fps': FPS, 'segs': segs, 'T': round(c / SPEED, 4)}, open('segs.json', 'w'))
# another attendee must never show (a caller's tile, or a name card): any such frame becomes the nearest founder frame of the same line
from PIL import Image
def caller(p):
    f = np.asarray(Image.open(p).convert('RGB'), np.float32); a = f[250:340, 30:160]
    return a[..., 0].mean() - a[..., 2].mean() > 50 or f[:, :20].mean() < 60
fixed = 0
for k, e in enumerate(E):
    vmin = e[2] if len(e) > 2 else e[0]; f0, f1 = int(np.floor(vmin * FPS)), int(np.ceil(e[1] * FPS))
    fs = [f'raw/s{n:06d}.png' for n in range(f0, f1 + 1) if os.path.exists(f'raw/s{n:06d}.png')]
    bad = [caller(p) for p in fs]; good = [i for i, b in enumerate(bad) if not b]
    for i, b in enumerate(bad):
        if b: j = min(good, key=lambda g: abs(g - i)); Image.open(fs[j]).save(fs[i]); fixed += 1
print('frames of other attendees replaced', fixed)
print('edit', round(c, 2), 's at 1x,', round(c / SPEED, 2), 's at', SPEED, '; frames', len(os.listdir('raw')))
