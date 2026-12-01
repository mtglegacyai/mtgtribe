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
# Third QA round: the lines are chosen by one optimal line breaker (dynamic programming) over each stretch of speech, instead of
# chunks that were split, re-split and patched. Every word still lights on its own voice onset; only the grouping into lines changes.
# A line: at most 5 words and the card's width (930 px; up to 7% narrower when it must). It is chosen for, in order of weight:
#   on screen at least 0.3 s (shorter reads as a flicker); its last word visible long enough to be read before the line changes;
#   no sentence end inside a line, breaks at sentence ends and commas, never inside "going to", "you know", "a lot", "kind of";
#   no line ending on a dangling "the", "a", "to", "of"...; 2 to 4 words (a lone short word reads choppy).
HOLD = 0.6                                                           # a pause under 0.6 s keeps the line up (no blank band)
WS = [list(x) + [0] for c in CAP for x in c['w']]                    # [on, end, text, key, punct(2 sentence, 1 comma), calm]
GLUE = {('GOING', 'TO'), ('YOU', 'KNOW'), ('A', 'LOT'), ('KIND', 'OF'), ('SORT', 'OF'), ('GOT', 'TO'), ('HAVE', 'TO'), ('WANT', 'TO'), ('NEED', 'TO'),
        ('PHANTOM', 'WALLET'), ('TELEGRAM', 'GROUP'), ('GAS', 'FEES'), ('TOKENIZED', 'STOCKS'), ('TOKENIZED', 'ASSETS')}
ARTICLE = {'THE', 'A', 'AN', 'MY', 'YOUR', 'THEIR', 'HIS', 'OUR', 'THIS', 'THESE', 'THOSE'}
DANGLE = {'TO', 'OF', 'AND', 'OR', 'BUT', 'SO', 'IF', 'IN', 'ON', 'AT', 'FOR', 'WITH', 'IS', 'ARE', 'IT\'S', 'THAT', 'AS'}
def pend_of(k):                                                      # where a stretch's last line ends
    nxt = WS[k + 1][0] if k + 1 < len(WS) else TL['T']; return min(nxt, WS[k][1] + 0.45)
paras, cur = [], [0]
for k in range(1, len(WS)):
    if WS[k][0] - pend_of(k - 1) >= HOLD: paras.append(cur); cur = []
    cur.append(k)
paras.append(cur)
def lcost(ix, i, j, end):
    L = [WS[x] for x in ix[i:j]]; wd = wid(L)
    if len(L) > 5 or wd > MAXW * 1.07: return 1e9
    c = 0.4 if wd > MAXW else 0.0
    dur = end - L[0][0]; c += 25 * max(0.0, 0.3 - dur)
    if len(L) >= 2: c += 4 * max(0.0, 0.15 - (end - L[-1][0]))
    for m, x in enumerate(L[:-1]):
        if x[4] == 2: c += 0.6
        elif x[4] == 1 and x[2].rstrip('?') != L[m + 1][2].rstrip('?'): c += 0.12      # "up, up, up" is one phrase
    if j < len(ix):
        last, nx = L[-1], WS[ix[j]]
        c -= 0.25 if last[4] == 2 else (0.12 if last[4] == 1 else 0.0)
        if last[4] == 0 and (last[2], nx[2].rstrip('?')) in GLUE: c += 0.35
        if last[4] == 0 and last[2] in ARTICLE: c += 0.3
        elif last[4] == 0 and last[2] in DANGLE: c += 0.12
    if len(L) == 1: c += 0.15 + (0.15 if len(L[0][2]) <= 4 else 0.0) + (0.3 if dur < 0.45 else 0.0)
    if len(L) == 5: c += 0.15
    return c
CAP = []
for ix in paras:
    n = len(ix); pe = pend_of(ix[-1]); best = [0.0] + [1e18] * n; arg = [0] * (n + 1)
    for j in range(1, n + 1):
        end = WS[ix[j]][0] if j < n else pe
        for i in range(max(0, j - 5), j):
            v = best[i] + lcost(ix, i, j, end)
            if v < best[j]: best[j], arg[j] = v, i
    cuts, j = [], n
    while j > 0: cuts.append((arg[j], j)); j = arg[j]
    for i, j in reversed(cuts):
        CAP.append(dict(t0=WS[ix[i]][0], t1=(WS[ix[j]][0] if j < n else pe), w=[WS[x] for x in ix[i:j]]))
def dend(k): return CAP[k + 1]['t0'] if k + 1 < len(CAP) and CAP[k + 1]['t0'] - CAP[k]['t1'] < HOLD else CAP[k]['t1']
# a last word that would still show under 0.14 s (its pop could not finish) is shown at full size at once and lit at least 0.1 s
# before the line changes (never more than 0.08 s before its voice); two words lit under 0.07 s apart pop together
calm = 0
for i, c in enumerate(CAP):
    last = c['w'][-1]; end = dend(i)
    if len(c['w']) >= 2 and end - last[0] < 0.14:
        last[5] = 1; calm += 1
        if end - last[0] < 0.1: last[0] = round(max(last[0] - 0.08, end - 0.1, c['w'][-2][0] + 0.04), 3)
    for j in range(1, len(c['w'])):
        if 0 < c['w'][j][0] - c['w'][j - 1][0] < 0.07: c['w'][j][0] = c['w'][j - 1][0]
print('stretches', len(paras), '| lines', len(CAP), '| shown at once', calm, '| under 0.3 s:',
      [(round(c['t0'], 2), ' '.join(w[2] for w in c['w']), round(dend(k) - c['t0'], 2)) for k, c in enumerate(CAP) if dend(k) - c['t0'] < 0.3])
lines, widest, narrowed = [], 0, 0
cs = lambda x: round(x * 100) / 100                                  # ASS times are in centiseconds: work in the printed values
END = cs(TL['T'] - 0.36)                                             # the last line fades and lifts away with the other overlays
for i, c in enumerate(CAP):
    t0 = cs(c['t0']); nxt = cs(CAP[i + 1]['t0']) if i + 1 < len(CAP) else None
    t1 = nxt if (nxt is not None and CAP[i + 1]['t0'] - c['t1'] < HOLD) else cs(c['t1'])     # a short pause keeps the line up (no blink)
    t1 = min(t1, END)
    if t1 <= t0: continue
    ws = c['w']; parts = []
    text = ' '.join(w[2] for w in ws); width = F.getlength(text) + 2 * len(text) + 18          # spacing 2 + outline both sides
    sx = 100 if width <= MAXW else int(100 * MAXW / width); narrowed += sx < 100; widest = max(widest, width)
    for j, (a, b, w, key, _p, calm_) in enumerate(x[:6] for x in ws):
        on = 0 if j == 0 else max(0, int(round((a - t0) * 1000))); nxt_on = int(round(((ws[j + 1][0] if j + 1 < len(ws) else t1 + 9) - t0) * 1000))
        base = GOLD if key else WHITE
        vis = '' if j == 0 else f"\\alpha&HFF&\\t({on},{on + 1},\\alpha&H00&)"
        pop = 130 if (t1 - t0) >= 0.25 or j else 60                   # a very short line pops fast, so its word is shown at full size
        if calm_: parts.append(f"{{{vis}\\c{LIME}\\t({nxt_on},{nxt_on + 60},\\c{base})}}{w}"); continue          # full size at once
        parts.append(f"{{{vis}\\fscy55\\c{LIME}\\t({on},{on + pop},\\fscy112)\\t({on + pop},{on + pop + 80},\\fscy100)\\t({nxt_on},{nxt_on + 60},\\c{base})}}{w}")
    pos = f"\\pos(540,{CY})"
    if t1 >= END - 0.005:                                            # the very last line: fades out and rises 26 px with the title, pill and credit
        m0 = int(round((END - 0.27 - t0) * 1000)); pos = f"\\move(540,{CY},540,{CY - 26},{max(0, m0)},{int(round((t1 - t0) * 1000))})\\fad(0,{min(240, int((t1 - t0) * 1000))})"
    lines.append(f"Dialogue: 0,{ts(t0)},{ts(t1)},Cap,,0,0,0,,{{{pos}\\fscx{sx}}}" + ' '.join(parts))
open('v2/captions.ass', 'w').write(head + '\n'.join(lines) + '\n'); print('events', len(lines), 'widest', int(widest), 'narrowed', narrowed)
