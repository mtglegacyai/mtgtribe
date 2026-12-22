# Sharpen every frame of the founder's tile 4x (Real-ESRGAN general x4v3, denoise 0.6) and calm the pink cast a little.
import sys, os, glob, numpy as np, torch
from PIL import Image, ImageEnhance
sys.path.insert(0, '../sr'); from srvgg import load
torch.set_num_threads(4); m = load(0.6, '../sr')
fs = sorted(glob.glob('raw/s*.png'))
for k, f in enumerate(fs):
    out = f.replace('raw/s', 'card/s').replace('.png', '.jpg')
    if os.path.exists(out): continue
    x = torch.from_numpy(np.asarray(Image.open(f).convert('RGB')).astype(np.float32) / 255).permute(2, 0, 1)[None]
    with torch.no_grad(): y = m(x).clamp(0, 1)[0].permute(1, 2, 0).numpy()
    y = y * np.array([0.955, 1.0, 1.02], np.float32)                                   # less magenta on the skin
    im = Image.fromarray((np.clip(y, 0, 1) * 255).round().astype(np.uint8))
    im = ImageEnhance.Color(im).enhance(0.92); im = ImageEnhance.Contrast(im).enhance(1.04)
    im.save(out, quality=93)
    if k % 50 == 0: print(k, flush=True)
print('UPDONE', len(fs))
