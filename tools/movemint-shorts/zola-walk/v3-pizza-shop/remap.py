# remap.py edl.json src_frames out_frames : builds the re-cut take frame by frame (hard links, no re-encode)
import json, os, sys
E = json.load(open(sys.argv[1])); src, out = sys.argv[2], sys.argv[3]; os.makedirs(out, exist_ok=True)
fps = E['fps']; N = round(E['len'] * fps); rows = E['rows']; nsrc = len(os.listdir(src))
cuts = [round(r[0] * fps) for r in rows] + [N]
for j, (o0, s0) in enumerate(rows):
    a, b = cuts[j], cuts[j + 1]; s = round(s0 * fps)
    assert s + (b - a) <= nsrc, (o0, s0)
    for k in range(a, b):
        p = os.path.join(out, f'f{k + 1:05d}.jpg')
        if os.path.exists(p): os.remove(p)
        os.link(os.path.join(src, f'f{s + (k - a) + 1:05d}.jpg'), p)
    print(f'out {a / fps:6.2f}-{b / fps:6.2f}  <- src {s / fps:6.2f}-{(s + b - a) / fps:6.2f}')
print('frames', N, 'cuts at', [c / fps for c in cuts[1:-1]])
