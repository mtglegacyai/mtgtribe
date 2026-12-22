# SRVGGNetCompact (Real-ESRGAN general x4v3), written out so it runs on plain torch without basicsr
import torch, torch.nn as nn, torch.nn.functional as F
class SRVGG(nn.Module):
    def __init__(s, nin=3, nout=3, nf=64, nc=32, up=4):
        super().__init__(); s.up = up
        s.body = nn.ModuleList([nn.Conv2d(nin, nf, 3, 1, 1), nn.PReLU(num_parameters=nf)])
        for _ in range(nc): s.body.extend([nn.Conv2d(nf, nf, 3, 1, 1), nn.PReLU(num_parameters=nf)])
        s.body.append(nn.Conv2d(nf, nout * up * up, 3, 1, 1)); s.ps = nn.PixelShuffle(up)
    def forward(s, x):
        o = x
        for m in s.body: o = m(o)
        return s.ps(o) + F.interpolate(x, scale_factor=s.up, mode='nearest')
def load(dn=0.5, d='.'):
    import os
    a = torch.load(os.path.join(d, 'realesr-general-x4v3.pth'), map_location='cpu'); a = a.get('params', a)
    if dn < 1:
        b = torch.load(os.path.join(d, 'realesr-general-wdn-x4v3.pth'), map_location='cpu'); b = b.get('params', b)
        a = {k: dn * a[k] + (1 - dn) * b[k] for k in a}      # denoise strength, as in Real-ESRGAN's own script
    m = SRVGG(); m.load_state_dict(a, strict=True); m.eval(); return m
