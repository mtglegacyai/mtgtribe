# motion.py frames_dir out.npz : per frame pose (MediaPipe) + frame difference, to find jumps and hand glitches
# needs: pip install mediapipe; apt-get install libegl1 libgles2; the pose model pose_landmarker_full.task in the scratchpad models folder
import sys, os, numpy as np, cv2, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
src, out = sys.argv[1], sys.argv[2]
files = sorted(f for f in os.listdir(src) if f.endswith('.jpg'))
opt = vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path='/tmp/claude-0/-home-user/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/models/pose_landmarker_full.task'),
                                   running_mode=vision.RunningMode.VIDEO, num_poses=1)
det = vision.PoseLandmarker.create_from_options(opt)
P = np.full((len(files), 33, 4), np.nan); D = np.zeros(len(files)); prev = None
for i, f in enumerate(files):
    im = cv2.imread(os.path.join(src, f)); sm = cv2.resize(im, (270, 480))
    g = cv2.cvtColor(sm, cv2.COLOR_BGR2GRAY).astype(np.float32)
    if prev is not None: D[i] = np.abs(g - prev).mean()
    prev = g
    r = det.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(cv2.resize(im, (540, 960)), cv2.COLOR_BGR2RGB)), int(i * 40))
    if r.pose_landmarks:
        P[i] = [[l.x, l.y, l.visibility, l.presence] for l in r.pose_landmarks[0]]
np.savez(out, P=P, D=D)
print('frames', len(files))
