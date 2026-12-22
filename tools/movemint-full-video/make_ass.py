import json
TL = json.load(open('tl.json')); CAP = TL['cap']
def ts(x): h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return f'{h}:{m:02d}:{s:05.2f}'
WHITE, LIME, GOLD = '&HFFFFFF&', '&H61FBCB&', '&H6BD5FF&'
head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,MontBlack,70,&H00FFFFFF,&H00FFFFFF,&H00101302,&H96000000,0,0,0,0,100,100,2,0,1,9,4,2,140,140,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
lines = []
for c in CAP:
    t0, t1 = c['t0'] - 0.03, c['t1']; ws = c['w']; parts = []
    for j, (a, b, w, key) in enumerate(ws):
        on = max(0, int((a - t0) * 1000)); nxt = int(((ws[j + 1][0] if j + 1 < len(ws) else t1 + 9) - t0) * 1000)
        base = GOLD if key else WHITE
        parts.append(f"{{\\alpha&HFF&\\fscy55\\c{LIME}\\t({on},{on + 1},\\alpha&H00&)\\t({on},{on + 130},\\fscy112)\\t({on + 130},{on + 210},\\fscy100)\\t({nxt},{nxt + 60},\\c{base})}}{w}")
    lines.append(f"Dialogue: 0,{ts(t0)},{ts(t1)},Cap,,0,0,0,,{{\\pos(540,1712)}}" + ' '.join(parts))
open('captions.ass', 'w').write(head + '\n'.join(lines) + '\n'); print('events', len(lines))
