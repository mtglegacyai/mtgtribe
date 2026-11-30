# The edit of Scott's 11-minute MoveMint video for MTG's full video: what stays (source seconds), pauses tightened,
# 5% faster, and every word mapped to its time in the edit (for captions, titles and graphics).
# Left out (MTG's rules: no price predictions, no conflicting facts, no "get in fast", nothing against network marketing):
#   23.0-25.8   "This is not MLM, it's not network marketing,"
#   285.0-310.7 "the timing is perfect", supply and demand, a limited supply
#   318.4-328.3 "the supply is set, the demand is elevated, and the value is seen as extremely valuable"
#   386.6-396.6 "I think logically that the token's going to go up in value ... However, there's no guarantee."
#   397.45-398.1 the repeated "What if it comes down?"
#   404.5-418.6 "as less than savvy people get out ... I think obviously that it would go up"
#   434.5-440.45 "They might even have a little bonus ... $500 ... $550" (MTG's page: +20% with an invite)
#   442.75-443.55 "within the hour"
#   536.4-544.35 "you're going to send in $300" (MTG's guide: buy inside the app with an invite link)
#   560.3-587.7 the checking account at 1% a year, "$300 goes to 320, 370, 390, 410"
#   590.1-592.35 "I wanted to keep it close to 10 minutes."
#   601.2-606.6 "periodically I'll be doing these update videos"
#   621.6-624.1 "Well, because there's no MLM or networking or anything."
import json
KEEP = [(1.20, 22.80), (25.80, 284.70), (310.70, 318.40), (328.30, 386.60), (396.60, 397.45), (398.10, 404.50), (418.60, 434.50),
        (440.45, 442.75), (443.55, 536.40), (544.35, 560.30), (587.70, 590.10), (592.35, 601.20), (606.60, 621.60), (624.10, 659.30)]
SPEED = 1.05; GAP_MAX = 0.60; GAP_TO = 0.28
W = json.load(open('transcript.json'))['words']
segs = []
for k, (a, b) in enumerate(KEEP):
    ws = [w for w in W if w[0] >= a - 0.05 and w[1] <= b + 0.3]
    cur = a
    for i in range(len(ws) - 1):
        gap = ws[i + 1][0] - ws[i][1]
        if gap > GAP_MAX:                                   # a long pause inside a kept passage: keep only GAP_TO of it
            cut0 = ws[i][1] + GAP_TO / 2; cut1 = ws[i + 1][0] - GAP_TO / 2
            segs.append([round(cur, 3), round(cut0, 3), k]); cur = cut1
    segs.append([round(cur, 3), round(b, 3), k])
out, t = [], 0.0
for a, b, k in segs:
    out.append([round(t / SPEED, 4), a, b, k]); t += b - a
T = t / SPEED
def src2out(s):
    for o0, a, b, k in out:
        if a - 1e-6 <= s <= b + 1e-6: return round(o0 + (s - a) / SPEED, 3)
    return None
WO = []
for w in W:
    s, e = src2out(w[0]), src2out(w[1])
    if s is not None and e is not None: WO.append([s, e, w[2], w[0]])
json.dump({'speed': SPEED, 'segs': out, 'T': round(T, 3)}, open('edl.json', 'w'))
json.dump(WO, open('words_out.json', 'w'))
blocks = [sum(1 for s in out if s[3] == k) for k in range(len(KEEP))]
print('kept', round(sum(b - a for a, b in KEEP), 1), 's of 660; segments', len(out), blocks, '; edit', round(T, 1), 's at', SPEED, '; words', len(WO), 'of', len(W))
