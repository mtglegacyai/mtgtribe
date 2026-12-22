"""Writes stage/data.js for the ClickBaitPays tour compositor (copied from tools/site-tour; DISP added) (stage.html + tour.js).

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


# spoken forms back to how people read them (MTG: numbers as digits, a $ on every amount, R1,000)
DISP = [(['click', 'bait', 'pays'], 'ClickBaitPays'), (['clickbait', 'pays', 'us', 'dot', 'com'], 'clickbaitpaysus.com'),
        (['u', 's', 'd', 't'], 'USDT'), (['one', 'thousand', 'rand'], 'R1,000'), (['fifty', 'dollars'], '$50'),
        (['five', 'buttons'], '5 buttons'), (['three', 'moves'], '3 moves'), (['two', 'more'], '2 more'), (['two', 'buttons'], '2 buttons'),
        (['four', 'pages'], '4 pages'), (['seven', 'tutorials'], '7 tutorials'), (['three', 'campaigns'], '3 campaigns')]


def display(words):
    out, i = [], 0
    while i < len(words):
        for seq, rep in DISP:
            n = len(seq)
            if [re.sub(r'[^a-z0-9]', '', w['w'].lower()) for w in words[i:i + n]] == seq:
                tail = re.sub(r'^.*?([.,:;?!]*)$', r'\1', words[i + n - 1]['w'])
                out.append({**words[i], 'w': rep + tail, 't1': words[i + n - 1]['t1']}); i += n; break
        else:
            out.append(words[i]); i += 1
    return out


CH = []
for p in tl['paras']:
    for c in chunks(display(p['words'])):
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
