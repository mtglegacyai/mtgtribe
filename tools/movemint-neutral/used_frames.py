# The exact recording frames the stage draws (same formula as engine.js frameSrc, every output frame, plus cross-fade frames).
import json, os
def used_frames(B):
    s = open(os.path.join(B, 'stage', 'timeline.js')).read(); TL = json.loads(s[s.index('=') + 1:].strip().rstrip(';'))
    fps = TL['fps']; SH = TL['shots']; used = set()
    def k_of(sh, t):
        local = (t - sh['t0']) * sh['speed'] + (sh['src0'] - sh['cstart'])
        return min(sh['n'] - 1, max(0, int(local * sh['cfps'] + 0.5)))   # Math.round
    for f in range(int(round(TL['T'] * fps))):
        t = f / fps
        for i, sh in enumerate(SH):
            if sh['t0'] <= t < sh['t1']:
                used.add(k_of(sh, t))
                if i and abs(SH[i - 1]['t1'] - sh['t0']) < .01 and sh.get('xfade'): used.add(k_of(SH[i - 1], min(t, SH[i - 1]['t1'] - .001)))
                break
    return sorted(used)
