# v2 captions: same word-by-word style as v1 (pop, lime on the word being said, gold key words), now in their own band below the card.
# Each line is measured with the real font and narrowed if it would be wider than 940 px, so it never runs past the card's width.
import json
from PIL import ImageFont
TL = json.load(open('tl.json')); CAP = TL['cap']; LY = json.load(open('v2/layout.json'))
FS = 74; F = ImageFont.truetype('fonts/MontBlack.ttf', FS); MAXW = 930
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
for c in CAP:
    ws = c['w']
    if wid(ws) <= MAXW: SPLIT.append(c); continue
    groups, cur = [], []
    for w in ws:
        if cur and wid(cur + [w]) > MAXW: groups.append(cur); cur = []
        cur.append(w)
    groups.append(cur)
    for k, gw in enumerate(groups):
        SPLIT.append(dict(t0=gw[0][0], t1=(groups[k + 1][0][0] if k + 1 < len(groups) else c['t1']), w=gw))
CAP = SPLIT
lines, widest, narrowed = [], 0, 0
for c in CAP:
    t0, t1 = c['t0'] - 0.03, c['t1']; ws = c['w']; parts = []
    text = ' '.join(w[2] for w in ws); width = F.getlength(text) + 2 * len(text) + 18          # spacing 2 + outline both sides
    sx = 100 if width <= MAXW else int(100 * MAXW / width); narrowed += sx < 100; widest = max(widest, width)
    for j, (a, b, w, key) in enumerate(ws):
        on = max(0, int((a - t0) * 1000)); nxt = int(((ws[j + 1][0] if j + 1 < len(ws) else t1 + 9) - t0) * 1000)
        base = GOLD if key else WHITE
        parts.append(f"{{\\alpha&HFF&\\fscy55\\c{LIME}\\t({on},{on + 1},\\alpha&H00&)\\t({on},{on + 130},\\fscy112)\\t({on + 130},{on + 210},\\fscy100)\\t({nxt},{nxt + 60},\\c{base})}}{w}")
    lines.append(f"Dialogue: 0,{ts(t0)},{ts(t1)},Cap,,0,0,0,,{{\\pos(540,{LY['capY']})\\fscx{sx}}}" + ' '.join(parts))
open('v2/captions.ass', 'w').write(head + '\n'.join(lines) + '\n'); print('events', len(lines), 'widest', int(widest), 'narrowed', narrowed)
