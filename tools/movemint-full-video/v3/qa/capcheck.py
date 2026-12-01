# caption word timing against real speech (v3/onset.py) and against the reviewers' measured onsets (old output time -> source -> new)
import json, sys, numpy as np
sys.path.insert(0, 'v3'); from o2s import o2s
E = json.load(open('edl.json')); S = E['segs']; SP = E['speed']
def s2o(s):
    for o0, a, b, k in S:
        if a - 1e-6 <= s <= b + 1e-6: return o0 + (s - a) / SP
    return None
tt, sp = np.load('v3/qa3/speech.npy'); sp = sp > 0.5
TL = json.load(open('tl.json')); words = [w for c in TL['cap'] for w in c['w']]
def i_(t): return int(min(len(tt) - 1, max(0, round((t - tt[0]) / 0.005))))
early, late = [], []
for k, w in enumerate(words):
    t0 = w[0]; i = i_(t0)
    if not sp[i:i_(t0 + 0.12)].any():
        q = i
        while q < len(sp) - 1 and not sp[q]: q += 1
        d = tt[q] - t0
        if d > 0.12: early.append((round(t0, 2), w[2], round(d, 2)))
    else:
        b = i
        while b > 0 and sp[b - 1]: b -= 1
        if k and tt[b] > words[k - 1][0] + 0.05 and t0 - tt[b] > 0.12: late.append((round(t0, 2), w[2], round(t0 - tt[b], 2)))
print('early (lit >0.12 s before speech):', len(early), [x for x in early if x[2] >= 0.2])
print('late (speech began >0.12 s before, after the previous word):', len(late), late)
EXP = {'BUT': [15.30, 17.95, 166.48], 'YOUR': [41.39], 'IN': [97.85], 'WHY': [121.90], 'EVERY': [140.65], 'COLLECTED': [153.68], 'AND': [227.50],
       "YOU'RE": [246.65], 'EVERYTHING': [408.20], 'WE': [492.85], 'IT': [36.78], 'SO': [47.52], 'A': [48.10], 'TOKEN': [48.32], 'YEARS': [94.80],
       'WORLD': [136.02], 'WITH': [372.92], 'THEM': [373.05], 'NOW': [373.20, 29.88], 'AS': [373.96], 'I': [374.10], 'PUMP': [61.05, 61.28],
       'GUYS': [30.53], 'EXTREMELY': [383.78], 'TOKENIZED': [192.84], '1%': [289.20], 'YOU': [416.22, 360.80], 'KNOW': [416.28], 'FINANCIAL': [416.49],
       "MCDONALD'S": [199.85]}
bad = 0
for wd, lst in EXP.items():
    for ot in lst:
        src = o2s(ot); nt = s2o(src)
        if nt is None: print(f'  {wd} {ot}: cut'); continue
        c = [w for w in words if w[2].rstrip('?') == wd and abs(w[0] - nt) < 0.7]
        got = min(c, key=lambda w: abs(w[0] - nt))[0] if c else None
        ok = got is not None and -0.10 <= got - nt <= 0.06
        bad += not ok
        print(f"  {'ok ' if ok else 'BAD'} {wd:10s} spoken {nt:7.2f}  lit {got if got is None else round(got, 2)}  ({'' if got is None else round(got - nt, 2)})")
print('expected-onset misses', bad)
