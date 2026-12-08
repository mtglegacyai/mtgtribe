"""Writes stage/data.js for the ClickBaitPays calculator tutorial (copied from tools/cbp-tour; captions from script.tokens) (stage.html + tour.js).

  python3 make_data.py TIMELINE.json SCREEN.json OVERLAY.json OUT_data.js

window.TL  the timeline (paragraphs with word times)
window.SCR the shot list (pages, rings, zoom, span)
window.OV  {frames: {f: [{i, box}]}, taps: [{t, x, y}]} measured by record.js
window.CH  caption chunks: at most 7 words, broken after punctuation where possible
window.REC {f0, f1} the recorded frame range"""
import json, re, sys

tl, scr, ov = (json.load(open(p)) for p in sys.argv[1:4])
MAXW = 7


def chunks(words):
    """phrases end at . ? ! (always) and , : ; (when both sides have 3+ words); a phrase longer than MAXW is cut into
    equal parts, so no caption is left with one or two orphan words"""
    segs, cur = [], []
    for k, w in enumerate(words):
        cur.append(w)
        left = len(words) - k - 1
        if re.search(r'[.?!]$', w['w']) or (re.search(r'[,:;]$', w['w']) and len(cur) >= 3 and left >= 3):
            segs.append(cur); cur = []
    if cur:
        segs.append(cur)
    out = []
    for g in segs:
        n = -(-len(g) // MAXW)
        size = -(-len(g) // n)
        for i in range(0, len(g), size):
            out.append(g[i:i + size])
    return out


# the spoken words back to what people read (script.tokens: [$1,320.|one thousand three hundred and twenty dollars.] is one word on screen)
from script import tokens


def display(p):
    out, i, W = [], 0, p['words']
    for d, ss in tokens(p['text']):
        seg = W[i:i + len(ss)]; i += len(ss)
        out.append({**seg[0], 'w': d, 't1': seg[-1]['t1']})
    assert i == len(W), (p['id'], i, len(W))
    return out


CH = []
for p in tl['paras']:
    for c in chunks(display(p)):
        CH.append({'t0': c[0]['t0'], 't1': c[-1]['t1'], 'ws': [{'w': w['w'], 't0': w['t0']} for w in c]})

frames = {}
for fr in ov['frames']:
    if fr['rings']:
        frames[fr['f']] = fr['rings']
data = {'TL': tl, 'SCR': scr, 'OV': {'frames': frames, 'taps': ov['taps']}, 'CH': CH, 'REC': {'f0': ov['f0'], 'f1': ov['f1']}}
with open(sys.argv[4], 'w') as f:
    for k, v in data.items():
        f.write(f'window.{k}={json.dumps(v, separators=(",", ":"))};\n')
print('chunks', len(CH), 'longest', max(len(c['ws']) for c in CH), 'ring frames', len(frames), 'taps', len(ov['taps']))
