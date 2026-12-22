# usage: python3 v3/map_time.py <old_t> [...]   a time in the SECOND v2 build (round-2 review, old edit v3/bak_r2/edl.json) -> the same moment of Scott's source -> the time in the
# NEW v2 file (QA round edit). Prints "cut" when that moment was cut from the new edit (then the nearest kept moment). Times after the old
# main part (506.64 s and later, the ending) map by the length change of the main part.
import json, sys
O = json.load(open('v3/bak_r2/edl.json')); N = json.load(open('edl.json')); SP = 1.05
def src(segs, t):
    i = max(j for j, s in enumerate(segs) if s[0] <= t + 1e-6); o0, a, b, k = segs[i]; return a + (t - o0) * SP
def out(segs, s):
    best = None
    for o0, a, b, k in segs:
        if a - 1e-6 <= s <= b + 1e-6: return round(o0 + (s - a) / SP, 3), ''
        d = min(abs(s - a), abs(s - b)); c = o0 + ((min(max(s, a), b)) - a) / SP
        if best is None or d < best[0]: best = (d, c)
    return round(best[1], 3), f'cut (nearest kept moment, {best[0]:.2f} s of source away)'
for a in sys.argv[1:]:
    t = float(a)
    if t >= O['T'] - 0.35: print(f'{t} -> {round(t - O["T"] + N["T"], 3)} (ending)'); continue
    s = src(O['segs'], t); n, note = out(N['segs'], s); print(f'{t} -> source {s:.2f} -> {n} {note}')
