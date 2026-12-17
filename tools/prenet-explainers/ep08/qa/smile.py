import sys, json, subprocess, numpy as np, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
V, OUT = sys.argv[1], sys.argv[2]
opt = vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=sys.argv[3]), output_face_blendshapes=True, running_mode=vision.RunningMode.IMAGE, num_faces=1)
lm = vision.FaceLandmarker.create_from_options(opt)
W = H = 540
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', V, '-vf', f'fps=25,scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
res = []
for i, f in enumerate(fr):
    r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(f)))
    if not r.face_blendshapes: res.append(None); continue
    b = {c.category_name: c.score for c in r.face_blendshapes[0]}
    res.append([round(i / 25, 2), round((b['mouthSmileLeft'] + b['mouthSmileRight']) / 2, 3), round(b['jawOpen'], 3)])
json.dump(res, open(OUT, 'w'))
print(len(res))
