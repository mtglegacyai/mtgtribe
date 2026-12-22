# every Scott -> graphic fade-in, frame by frame (card region), one row per graphic: v3/qa3/dissolves.jpg
import json, subprocess, numpy as np, cv2
TL = json.load(open('tl.json')); C = json.load(open('v2/layout.json'))['card']; F = 'v2/MoveMint-Explained-Full-Video-MTG-v2.mp4'
handed = {g.get('to') for g in TL['gr']}
rows = []
for g in TL['gr']:
    if g['id'] in handed: continue
    t = g['t0'] - 0.25
    o = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', F, '-frames:v', '17', '-vf', f"crop={C['w']}:{C['h']}:{C['x']}:{C['y']},scale=188:235",
                        '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
    fr = np.frombuffer(o, np.uint8).reshape(-1, 235, 188, 3)
    row = np.hstack(list(fr)); cv2.putText(row, g['id'], (4, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2); rows.append(row)
w = max(r.shape[1] for r in rows); rows = [np.pad(r, ((0, 0), (0, w - r.shape[1]), (0, 0))) for r in rows]
cv2.imwrite('v3/qa3/dissolves.jpg', np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 82]); print('rows', len(rows))
