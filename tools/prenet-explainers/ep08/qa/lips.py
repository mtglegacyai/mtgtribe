import sys, json, subprocess, numpy as np, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
V, OUT, M = sys.argv[1], sys.argv[2], sys.argv[3]
crop = sys.argv[4] if len(sys.argv) > 4 else None
opt = vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=M), running_mode=vision.RunningMode.IMAGE, num_faces=1)
lm = vision.FaceLandmarker.create_from_options(opt)
vf = (crop + ',' if crop else '') + 'scale=540:540'
fps = float(eval(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=r_frame_rate','-of','csv=p=0',V],capture_output=True,text=True).stdout.strip()))
raw = subprocess.run(['ffmpeg','-v','error','-i',V,'-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, 540, 540, 3)
res = []
for i, f in enumerate(fr):
    r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(f)))
    if not r.face_landmarks: res.append([i / fps, None]); continue
    p = r.face_landmarks[0]; d = lambda a, b: ((p[a].x - p[b].x) ** 2 + (p[a].y - p[b].y) ** 2) ** .5
    res.append([round(i / fps, 4), round(d(13, 14) / d(10, 152), 5)])
json.dump(res, open(OUT, 'w')); print(len(res), fps)
