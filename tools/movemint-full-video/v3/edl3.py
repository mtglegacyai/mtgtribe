# v2 (QA round): the edit of Scott's 11-minute MoveMint video, rebuilt so picture, voice, captions and graphics share one timeline.
# Changes from the first v2 edit (all from the independent QA panel, checked on the source audio, 10 ms energy, 30 Nov 2026):
#   - no 0.04 s sliver segment (it flashed 2 frames of another shot at 448.83)
#   - cut "but you're going to buy 300 tokens and those $300 worth of tokens are going to sit in your wallet." (554.20-587.81):
#     "300 tokens" for $300 implied 1 MINT costs $1, which is not true; he already said "$300 worth of assets ... in your wallet"
#   - cut the stumble "transparently, transparently" (510.375-512.99): "Everything is transparency on the blockchain."
#   - cut the slip "these hash fees," (164.37-165.33): "Well, these gas fees are typically collected"
#   - every edge moved to where the sound really stops or starts: "thing." "space." "start." "tokens" were clipped, "So" lost its S,
#     "hey" was chopped, "-our" of "within the hour" leaked in; the end now keeps "Have a good day. Bye." and a breath after it
#   - onsets cut off before (To-kenized, S-o daily, a lot, Ex-tremely, S-o immediately, G-et back) now start in the quiet before them
#   - a word is captioned when most of it is inside the edit (clipped to the edge), not dropped
# Second QA round (30 Nov 2026): "tokens" keeps its "-ens" (ends 442.81) and no tail of "hour" follows (443.70); no "-ng" of "anything"
#   before "The reason" (624.20); the "um" before "a lot" (342) and before "Get back" (592) left out; clean starts at 25.74, 396.645,
#   398.155; the repeat "it's being sold," (178.355-178.89) cut; the reason for "you're not spending money" kept: "You're going to get
#   $300 worth of assets. They're going to be in your wallet." (from 539.43; "send in $300" stays out); zero-length words kept.
# Left out, as before (MTG's rules: no price predictions, no conflicting facts, no "get in fast", nothing against network marketing):
#   23.0-25.8 "not MLM"; 285.0-310.7 timing/supply; 318.4-328.2 supply and demand; 386.6-396.6 "logically go up";
#   397.45-398.1 repeated question; 404.5-418.6 "it would go up"; 434.7-440.45 bonus $500/$550; 442.7-443.6 "within the hour";
#   536.46-539.43 "send in $300"; 554.2-587.8 (above, and the 1% checking account); 590.1-592.35 "10 minutes"; 601.2-606.6 update videos;
#   621.6-624.1 "no MLM"
import json, subprocess, os, numpy as np
from scipy.signal import butter, sosfilt
KEEP = [(1.20, 22.92), (25.74, 164.37), (165.33, 178.355), (178.89, 284.86), (310.70, 318.40), (328.21, 386.60), (396.645, 397.45),
        (398.155, 404.455), (418.60, 434.66), (440.45, 442.81), (443.70, 510.375), (512.99, 536.46), (539.43, 554.20), (587.81, 590.10),
        (592.63, 601.20), (606.60, 621.60), (624.20, 659.90)]
LOCK = {404.455, 536.46, 539.43, 592.63, 22.92, 25.74, 164.37, 165.33, 178.355, 178.89, 284.86, 328.21, 396.645, 398.155, 434.66, 442.81,
        443.70, 510.375, 512.99, 554.20, 587.81, 624.20, 659.90}
SPEED = 1.05; GAP_MAX = 0.60; GAP_TO = 0.28; SR = 48000
W = [list(w) for w in json.load(open('transcript.json'))['words']]
# word times checked on the source (faster-whisper medium.en on short windows plus the energy curve)
PATCH = [(509.25, 514.45, [[509.30, 510.14, 'Everything'], [510.14, 510.37, 'is'], [510.42, 511.32, 'transparently,'], [511.32, 512.70, 'transparently,'],
                           [513.00, 513.52, 'transparency'], [513.52, 513.84, 'on'], [513.84, 513.98, 'the'], [513.98, 514.38, 'blockchain.']]),
         (328.30, 328.45, [[328.24, 328.42, 'So'], [328.45, 328.56, 'the']]),
         (346.55, 347.90, [[346.40, 346.60, 'hey,'], [347.64, 347.94, 'send']]),
         (442.35, 442.85, [[442.38, 442.80, 'tokens']]),
         (74.00, 74.45, [[74.06, 74.34, 'dumped,'], [74.40, 74.48, 'all']]),            # "dumped, dumped, dumped, all the way down"
         (342.30, 342.70, [[342.63, 342.74, 'a']]),                                       # "a lot" starts at 342.63 (the "um" before it is left out)
         (500.25, 501.70, [[500.30, 500.46, 'and'], [500.48, 500.58, 'you'], [500.64, 500.74, 'can'], [500.76, 501.04, 'click'],
                           [501.06, 501.24, 'and'], [501.24, 501.32, 'you'], [501.32, 501.40, 'can'], [501.40, 501.62, 'see'], [501.66, 501.80, 'what']]),
         (592.40, 592.50, [[592.64, 592.80, 'Get']]),
         (434.15, 434.65, [[434.18, 434.62, 'start.']]),
         (658.80, 659.10, [[658.84, 659.05, 'day.'], [659.17, 659.31, 'Bye.']])]
for a, b, new in PATCH:
    W = [w for w in W if not (a <= w[0] <= b)] + new
W.sort(key=lambda w: w[0])
# words the recogniser gave no length (start = end) were dropped from the captions: give each its own short span
for i, w in enumerate(W):
    if w[1] - w[0] < 0.02 and i + 1 < len(W):
        n = W[i + 1]
        if n[0] > w[0] + 0.02: w[1] = round(min(w[0] + 0.15, n[0]), 3)
        else: w[1] = round(w[0] + min(0.15, 0.4 * (n[1] - w[0])), 3); n[0] = w[1]
# ---- energy, for edges
if not os.path.exists('v3/src48.f32'):
    open('v3/src48.f32', 'wb').write(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'src/in.mp4', '-vn', '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True).stdout)
A = np.fromfile('v3/src48.f32', np.float32); HP = sosfilt(butter(4, 3500, 'hp', fs=SR, output='sos'), A)
def lv(x, t, half=0.02):
    s = x[max(0, int((t - half) * SR)):int((t + half) * SR)]; return 20 * np.log10(np.sqrt((s ** 2).mean()) + 1e-9)
def quiet(t): return lv(A, t) <= -40 and lv(HP, t) <= -52
def refine(t, kind, lo, hi):                         # nearest quiet point to t inside [lo, hi]
    if quiet(t): return t, ''
    cands = [t + d * s for d in np.arange(0.005, 0.121, 0.005) for s in (1, -1)]
    for c in cands:
        if lo <= c <= hi and quiet(c): return round(c, 3), 'moved'
    return t, 'LOUD'
segs, log = [], []
for k, (a, b) in enumerate(KEEP):
    ws = [w for w in W if w[0] >= a - 0.05 and w[1] <= b + 0.3]
    cur = a
    for i in range(len(ws) - 1):
        gap = ws[i + 1][0] - ws[i][1]
        if gap > GAP_MAX:                            # a long pause inside a kept passage: keep only GAP_TO of it
            c0, f0 = refine(ws[i][1] + GAP_TO / 2, 'end', ws[i][1] + 0.03, ws[i][1] + gap / 2)
            c1, f1 = refine(ws[i + 1][0] - GAP_TO / 2, 'start', ws[i + 1][0] - gap / 2, ws[i + 1][0] - 0.03)
            if f0 or f1: log.append(f'  gap {ws[i][2]}|{ws[i + 1][2]}: end {ws[i][1] + GAP_TO / 2:.3f}->{c0} {f0}  start {ws[i + 1][0] - GAP_TO / 2:.3f}->{c1} {f1}')
            segs.append([round(cur, 3), round(c0, 3), k]); cur = c1
    segs.append([round(cur, 3), round(b, 3), k])
for a, b, k in segs:                                 # report the passage edges that are not in quiet (locked ones were set by hand)
    for t, kind in ((a, 'start'), (b, 'end')):
        if t not in LOCK and not quiet(t): log.append(f'  edge {kind} {t:.3f}: {lv(A, t):.0f}/{lv(HP, t):.0f} dB')
# onsets the transcript placed late (the first sound of the word was cut off) and the false start after "hey,"
OVR = {211.48: 211.30, 250.54: 250.40, 483.3: 483.03, 346.845: 346.62, 347.5: 347.42, 544.32: 544.08}
for s_ in segs:
    for j in (0, 1):
        for o_, n_ in OVR.items():
            if abs(s_[j] - o_) < 0.002: s_[j] = n_; log.append(f'  set {o_} -> {n_} (checked on the energy curve)')
segs = [s for s in segs if s[1] - s[0] >= 0.25]       # never a sliver
out, t = [], 0.0
for a, b, k in segs:
    out.append([round(t / SPEED, 4), a, b, k]); t += b - a
T = round(t / SPEED, 3)
def src2out(s):
    for o0, a, b, k in out:
        if a - 1e-6 <= s <= b + 1e-6: return round(o0 + (s - a) / SPEED, 3)
    return None
WO = []
for w in W:                                           # a word is kept when most of it is inside one segment; its ends are clipped to it
    best = None
    for o0, a, b, k in out:
        ov = min(w[1], b) - max(w[0], a)
        if ov > 0 and (best is None or ov > best[0]): best = (ov, a, b)
    if best and best[0] >= 0.5 * max(w[1] - w[0], 0.02):
        s, e = max(w[0], best[1]), min(w[1], best[2]); WO.append([src2out(s), src2out(e), w[2], w[0]])
json.dump({'speed': SPEED, 'segs': out, 'T': T}, open('edl.json', 'w'))
json.dump(WO, open('words_out.json', 'w'))
json.dump(W, open('v3/words_src.json', 'w'))
print('segments', len(out), 'shortest', round(min((out[i + 1][0] if i + 1 < len(out) else T) - out[i][0] for i in range(len(out))), 3), 's; edit', T, 's; words', len(WO))
print('\n'.join(log) if log else '  every edge is in quiet')
