# v2 captions (QA round: no blank frame between lines: each line starts on the exact printed end of the one before and its first word
# is on screen from its first frame; lines are cleared before the hand-off to the ending): same word-by-word style as v1 (pop, lime on the word being said, gold key words), now in their own band below the card.
# Each line is measured with the real font and narrowed if it would be wider than 940 px, so it never runs past the card's width.
import json
from PIL import ImageFont
TL = json.load(open('tl.json')); CAP = TL['cap']; LY = json.load(open('v2/layout.json'))
FS = 74; F = ImageFont.truetype('fonts/MontBlack.ttf', FS); MAXW = 930
CY = LY['capY'] - 7                                                  # centred between the card's rim and the pill
def ts(x): h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return f'{h}:{m:02d}:{s:05.2f}'
WHITE, LIME, GOLD = '&HFFFFFF&', '&H61FBCB&', '&H6BD5FF&'
head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,MontBlack,{FS},&H00FFFFFF,&H00FFFFFF,&H00101302,&H96000000,0,0,0,0,100,100,2,0,1,9,4,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def wid(ws): text = ' '.join(w[2] for w in ws); return F.getlength(text) + 2 * len(text) + 18
SPLIT = []                                                           # a line too wide is split into shorter lines (never squeezed hard)
carry = []                                                           # a lone word left over by a split goes to the front of the next line
for ci, c in enumerate(CAP):
    ws = carry + c['w']; carry = []
    if wid(ws) <= MAXW: SPLIT.append(dict(t0=ws[0][0], t1=c['t1'], w=ws)); continue
    groups, cur = [], []
    for w in ws:
        if cur and wid(cur + [w]) > MAXW: groups.append(cur); cur = []
        cur.append(w)
    groups.append(cur)
    nx = CAP[ci + 1] if ci + 1 < len(CAP) else None
    if len(groups) > 1 and len(groups[-1]) == 1 and groups[-1][0][4] < 2 and nx and nx['t0'] - c['t1'] < 0.25 and wid(groups[-1] + nx['w']) <= MAXW:
        carry = groups.pop()
    for k, gw in enumerate(groups):
        SPLIT.append(dict(t0=gw[0][0], t1=(groups[k + 1][0][0] if k + 1 < len(groups) else (carry[0][0] if carry else c['t1'])), w=gw))
CAP = SPLIT
# second QA round: no caption line shorter than 0.3 s (a lone word for 3 frames reads as a flicker). A short line is re-split with its
# neighbour (or joined to it) wherever the words still fit the width, choosing the split whose shortest line lasts longest.
def dend(k): return CAP[k + 1]['t0'] if k + 1 < len(CAP) and CAP[k + 1]['t0'] - CAP[k]['t1'] < 0.25 else CAP[k]['t1']
def dur(k): return dend(k) - CAP[k]['t0']
import itertools
def score(parts, end):                                               # shortest line, minus sentence ends inside a line, plus clean breaks
    durs = [(parts[m + 1][0][0] if m + 1 < len(parts) else end) - g[0][0] for m, g in enumerate(parts)]
    return min(durs) - sum(0.25 for g in parts for x in g[:-1] if x[4] == 2) + 0.05 * sum(g[-1][4] > 0 for g in parts[:-1])
def fits(g, alone): return wid(g) <= (MAXW * 1.07 if alone else MAXW) and len(g) <= 5
fixed = 0
for _ in range(6):
    changed = False
    for i in range(len(CAP)):
        if i >= len(CAP): continue
        lone = len(CAP[i]['w']) == 1 and len(CAP[i]['w'][0][2]) <= 6 and dur(i) < 0.5   # a short word left alone also reads choppy
        if dur(i) >= 0.30 and not lone: continue
        best = None
        for p0 in (i - 2, i - 1, i):
            for p1 in range(max(p0, i), min(p0 + 3, len(CAP))):
                if p0 < 0 or any(CAP[k + 1]['t0'] - CAP[k]['t1'] >= 0.25 for k in range(p0, p1)): continue
                ws = [x for k in range(p0, p1 + 1) for x in CAP[k]['w']]; end = dend(p1)
                cur = score([CAP[k]['w'] for k in range(p0, p1 + 1)], end)
                for nparts in (1, 2, 3):
                    for cuts in itertools.combinations(range(1, len(ws)), nparts - 1):
                        parts = [ws[x:y] for x, y in zip((0,) + cuts, cuts + (len(ws),))]
                        if not all(fits(g, nparts == 1) for g in parts): continue
                        sc = score(parts, end)
                        if sc > cur + 0.05 and (best is None or sc - cur > best[0]): best = (sc - cur, p0, p1, parts)
        if best:
            _, p0, p1, parts = best; t1q = CAP[p1]['t1']
            CAP[p0:p1 + 1] = [dict(t0=g[0][0], t1=(parts[m + 1][0][0] if m + 1 < len(parts) else t1q), w=g) for m, g in enumerate(parts)]
            changed = True; fixed += 1
    if not changed: break
print('short lines re-split', fixed, '| still under 0.3 s:', [(round(CAP[k]['t0'], 2), ' '.join(w[2] for w in CAP[k]['w']), round(dur(k), 2)) for k in range(len(CAP)) if dur(k) < 0.3])
lines, widest, narrowed = [], 0, 0
cs = lambda x: round(x * 100) / 100                                  # ASS times are in centiseconds: work in the printed values
END = cs(TL['T'] - 0.36)                                             # the last line fades and lifts away with the other overlays
for i, c in enumerate(CAP):
    t0 = cs(c['t0']); nxt = cs(CAP[i + 1]['t0']) if i + 1 < len(CAP) else None
    t1 = nxt if (nxt is not None and CAP[i + 1]['t0'] - c['t1'] < 0.25) else cs(c['t1'])     # a short pause keeps the line up (no blink)
    t1 = min(t1, END)
    if t1 <= t0: continue
    ws = c['w']; parts = []
    text = ' '.join(w[2] for w in ws); width = F.getlength(text) + 2 * len(text) + 18          # spacing 2 + outline both sides
    sx = 100 if width <= MAXW else int(100 * MAXW / width); narrowed += sx < 100; widest = max(widest, width)
    for j, (a, b, w, key) in enumerate(x[:4] for x in ws):
        on = 0 if j == 0 else max(0, int(round((a - t0) * 1000))); nxt_on = int(round(((ws[j + 1][0] if j + 1 < len(ws) else t1 + 9) - t0) * 1000))
        base = GOLD if key else WHITE
        vis = '' if j == 0 else f"\\alpha&HFF&\\t({on},{on + 1},\\alpha&H00&)"
        pop = 130 if (t1 - t0) >= 0.25 or j else 60                   # a very short line pops fast, so its word is shown at full size
        parts.append(f"{{{vis}\\fscy55\\c{LIME}\\t({on},{on + pop},\\fscy112)\\t({on + pop},{on + pop + 80},\\fscy100)\\t({nxt_on},{nxt_on + 60},\\c{base})}}{w}")
    pos = f"\\pos(540,{CY})"
    if t1 >= END - 0.005:                                            # the very last line: fades out and rises 26 px with the title, pill and credit
        m0 = int(round((END - 0.27 - t0) * 1000)); pos = f"\\move(540,{CY},540,{CY - 26},{max(0, m0)},{int(round((t1 - t0) * 1000))})\\fad(0,{min(240, int((t1 - t0) * 1000))})"
    lines.append(f"Dialogue: 0,{ts(t0)},{ts(t1)},Cap,,0,0,0,,{{{pos}\\fscx{sx}}}" + ' '.join(parts))
open('v2/captions.ass', 'w').write(head + '\n'.join(lines) + '\n'); print('events', len(lines), 'widest', int(widest), 'narrowed', narrowed)
