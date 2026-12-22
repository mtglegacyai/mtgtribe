# Mouth close-ups around chosen words: one row per word, 12 frames (40 ms apart), the voice's waveform under each frame,
# the frame where the word's sound starts outlined in yellow. Usage: mouthsheet.py framesdir voice.wav words.json out.jpg word@time ...
import sys, subprocess, numpy as np, cv2, json
fd, wav, wj, out = sys.argv[1:5]; picks = sys.argv[5:]; FPS = 25; SR = 16000
M = '/tmp/claude-0/-home-user/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/models/yunet.onnx'
pcm = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', wav, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
det = cv2.FaceDetectorYN.create(M, '', (1080, 1920), 0.6); rows = []
for pk in picks:
    w, t0 = pk.split('@'); t0 = float(t0); f0 = int(t0 * FPS)
    cells = []
    for f in range(f0 - 6, f0 + 6):
        im = cv2.imread(f'{fd}/f{f + 1:05d}.jpg'); _, fs = det.detect(im); r = fs[0]
        cx, cy = (r[10] + r[12]) / 2, (r[11] + r[13]) / 2; mw = abs(r[12] - r[10]) * 1.25
        c = im[int(cy - mw * .5):int(cy + mw * .5), int(cx - mw * .65):int(cx + mw * .65)]; c = cv2.resize(c, (156, 120), interpolation=cv2.INTER_CUBIC)
        # the sound during this frame (40 ms), as a waveform
        a, b = int(f / FPS * SR), int((f + 1) / FPS * SR); x = pcm[a:b]; wv = np.full((50, 156, 3), 20, np.uint8)
        for i in range(156):
            s = x[int(i / 156 * len(x)):int((i + 1) / 156 * len(x)) + 1]; h = int(min(1, np.abs(s).max() * 3) * 24) if len(s) else 0
            cv2.line(wv, (i, 25 - h), (i, 25 + h), (120, 230, 120), 1)
        cell = np.vstack([c, wv]); cv2.putText(cell, f'{(f / FPS - t0) * 1000:+.0f}', (4, 14), 0, .45, (255, 255, 255), 1)
        if f == int(t0 * FPS): cv2.rectangle(cell, (0, 0), (155, 169), (0, 230, 255), 3)
        cells.append(cell)
    row = np.hstack(cells); lab = np.zeros((26, row.shape[1], 3), np.uint8); cv2.putText(lab, f'{w}  (sound starts {t0:.2f}s)', (6, 19), 0, .6, (0, 230, 255), 2)
    rows.append(np.vstack([lab, row]))
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])
