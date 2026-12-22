"""smooth.py: the pictures between two rendered frames, by following every part of the picture both ways and trusting the side that can see it
(ffmpeg's minterpolate smeared the tile edges beside the gold). between(a, b, t) with 0 < t < 1."""
import cv2, numpy as np
D = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); D.setFinestScale(0); D.setPatchSize(8); D.setPatchStride(3); D.setGradientDescentIterations(40); D.setVariationalRefinementIterations(8)
CL = cv2.createCLAHE(4, (8, 8))
def grey(i): return CL.apply(cv2.cvtColor(i, cv2.COLOR_BGR2GRAY))    # lift the dark tiles, so their movement is seen too
def flows(a, b): return D.calc(grey(a), grey(b), None), D.calc(grey(b), grey(a), None)
def warp(i, f):
    h, w = f.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(np.float32); return cv2.remap(i, x + f[..., 0], y + f[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def between(a, b, t, F):
    ab, ba = F                                                       # the movement seen from the picture in between, estimated from both ends
    f0 = -t * warp(ab, -t * ab); f1 = -(1 - t) * warp(ba, -(1 - t) * ba)
    A, B = warp(a, f0).astype(np.float32), warp(b, f1).astype(np.float32)
    ea = np.linalg.norm(warp(ab, f0) + warp(ba, f0 + warp(ab, f0)), axis=2); eb = np.linalg.norm(warp(ba, f1) + warp(ab, f1 + warp(ba, f1)), axis=2)
    wa, wb = (1 - t) * np.exp(-ea * 1.2) + 1e-3, t * np.exp(-eb * 1.2) + 1e-3; s = cv2.GaussianBlur(wa / (wa + wb), (0, 0), 1.2)[..., None]
    k = cv2.GaussianBlur(np.clip((np.minimum(ea, eb) - .8) / 2, 0, 1), (0, 0), 3)[..., None]      # neither side can see it: a soft dissolve
    out = (A * s + B * (1 - s)) * (1 - k) + (a.astype(np.float32) * (1 - t) + b.astype(np.float32) * t) * k
    return np.clip(out, 0, 255).astype(np.uint8)
