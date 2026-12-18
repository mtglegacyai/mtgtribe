"""Writes stage/data.js for the Parity proof of payment tutorial (no screen recording: the phone screens are drawn by stage/proof.js).

  python3 make_data.py TIMELINE.json stage/data.js

window.TL  the timeline (paragraphs with their spoken words and times)
window.CH  caption chunks: what people READ (script.tokens), at most 7 words, broken after punctuation where possible"""
import json, re, sys
from script import tokens

tl = json.load(open(sys.argv[1]))
MAXW = 7


def chunks(words):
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
        n = -(-len(g) // MAXW); size = -(-len(g) // n)
        for i in range(0, len(g), size):
            out.append(g[i:i + size])
    return out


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
with open(sys.argv[2], 'w') as f:
    f.write(f'window.TL={json.dumps(tl, separators=(",", ":"))};\nwindow.CH={json.dumps(CH, separators=(",", ":"))};\n')
    if __import__('os').environ.get('NEUTRAL') == '1':
        f.write('window.NEUTRAL=true;\n')
print('chunks', len(CH), 'longest', max(len(c['ws']) for c in CH), 'total', tl['total'])
