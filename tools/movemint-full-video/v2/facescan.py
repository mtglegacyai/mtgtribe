import cv2, json, numpy as np
E = json.load(open('edl.json'))
cap = cv2.VideoCapture('src/in.mp4'); fps = cap.get(5)
det = cv2.FaceDetectorYN.create('/tmp/claude-0/-home-user/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/neutral/facescan/yunet.onnx', '', (360, 640), 0.6, 0.3, 5000)
rows = []
for o0, a, b, k in E['segs']:
    t = a
    while t < b:
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(t * fps)); ok, f = cap.read()
        if not ok: break
        _, faces = det.detect(f)
        if faces is not None and len(faces):
            x, y, w, h = faces[np.argmax(faces[:, 14])][:4]
            rows.append([round(t, 2), float(x), float(y), float(w), float(h)])
        else: rows.append([round(t, 2), None, None, None, None])
        t += 0.5
json.dump(rows, open('v2/faces.json', 'w'))
v = np.array([r[1:] for r in rows if r[1] is not None])
print('samples', len(rows), 'with face', len(v))
for name, col in zip('x y w h'.split(), v.T): print(name, 'min %.0f p5 %.0f med %.0f p95 %.0f max %.0f' % (col.min(), *np.percentile(col, [5, 50, 95]), col.max()))
crown = v[:, 1] - 0.45 * v[:, 3]; chin = v[:, 1] + v[:, 3]
print('crown min %.0f p1 %.0f p5 %.0f med %.0f' % (crown.min(), *np.percentile(crown, [1, 5, 50])))
print('chin med %.0f p95 %.0f max %.0f' % (np.median(chin), np.percentile(chin, 95), chin.max()))
cx = v[:, 0] + v[:, 2] / 2; print('cx min %.0f p5 %.0f med %.0f p95 %.0f max %.0f' % (cx.min(), *np.percentile(cx, [5, 50, 95]), cx.max()))
