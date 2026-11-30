# Frames where the caller's tile (orange hoodie) is on screen instead of the founder's: R - B of the chest area > 50.
import subprocess, sys, numpy as np
def scan(a, b):
    f0 = int(np.floor(a * 25)); n = int(np.ceil(b * 25)) - f0
    raw = subprocess.run(['ffmpeg','-v','error','-ss',f'{f0 / 25:.3f}','-i','../src/founder.mp4','-frames:v',str(n),'-vf','crop=192:344:223:0','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 344, 192, 3).astype(np.float32)
    low = fr[:, 250:340, 30:160]; d = low[..., 0].mean(axis=(1, 2)) - low[..., 2].mean(axis=(1, 2))
    runs = []
    for i, v in enumerate(d):
        if v > 50:
            if runs and runs[-1][1] == f0 + i - 1: runs[-1][1] = f0 + i
            else: runs.append([f0 + i, f0 + i])
    return [(r[0] / 25, (r[1] + 1) / 25) for r in runs]
if __name__ == '__main__':
    for a, b in [(2666.8, 2678.4), (2685.8, 2698.4), (2701.8, 2708.4), (2788.4, 2799.8), (2876.6, 2889.0)]:
        print(a, b, 'caller on screen:', [(round(x, 2), round(y, 2)) for x, y in scan(a, b)])
