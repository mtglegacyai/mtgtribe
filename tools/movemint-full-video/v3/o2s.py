import json
E = json.load(open('v3/bak_r3/edl.json')); S = E['segs']; SP = E['speed']
def o2s(t):
    j = max(i for i, s in enumerate(S) if s[0] <= t + 1e-6); o0, a, b, k = S[j]; return round(a + (t - o0) * SP, 3)
