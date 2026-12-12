"""Timeline for the walkthrough from MTG's V3 take: python3 gen.py BUILD  (reads BUILD/voice.json; writes BUILD/timeline.json,
BUILD/stage/data.js after screen.py has written rects.json when called with 'data', and BUILD/stage/mixcues.json)."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from script import PARAS
from shots import SHOTS
B = sys.argv[1]; LEAD = 0.5; TAIL = 6.0; FPS = 30
W = json.load(open(os.path.join(B, 'voice.json')))['words']
norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower())
words, paras, i = [], [], 0
for pid, text in PARAS:
    toks = text.split(); ws = W[i:i + len(toks)]; i += len(toks)
    assert [norm(a) for a in toks] == [norm(w[0]) for w in ws], (pid, toks, [w[0] for w in ws])
    k0 = len(words)
    for tok, (_, a, b) in zip(toks, ws): words.append([tok, round(a + LEAD, 3), round(b + LEAD, 3), pid])
    paras.append({'id': pid, 'w0': k0, 'w1': len(words), 'a': words[k0][1], 'b': words[-1][2]})
assert i == len(W)
T = round(paras[-1]['b'] + TAIL, 2)
for k, p in enumerate(paras):
    p['s0'] = 0 if k == 0 else round(p['a'] - 0.3, 3)
for k, p in enumerate(paras):
    p['s1'] = paras[k + 1]['s0'] if k + 1 < len(paras) else T
step = 0
for p in paras:
    title = SHOTS[p['id']][0]; p['title'] = title
    if title and p['id'] not in ('recap', 'cta', 'group'): step += 1; p['step'] = step
def cue(p, word, nth=0):
    hits = [k for k in range(p['w0'], p['w1']) if norm(words[k][0]) == norm(word)]
    assert hits, (p['id'], word); return words[hits[min(nth, len(hits) - 1)]][1]
hls = []
for p in paras:
    for word, box in SHOTS[p['id']][2]:
        t = cue(p, word); hls.append({'t0': round(t - 0.1, 3), 't1': round(min(p['s1'] - 0.15, t + 3.2), 3), 'box': box})
# what the captions show: PRENET and NEX in capitals, spoken addresses joined into one token ("mtgtribe dot com slash Prenet" -> mtgtribe.com/prenet)
disp, k = [], 0
while k < len(words):
    w = words[k]
    if k + 2 < len(words) and words[k + 1][0] == 'dot':
        j = k; parts = [w[0]]
        while j + 2 < len(words) and words[j + 1][0] in ('dot', 'slash'):
            parts.append('.' if words[j + 1][0] == 'dot' else '/'); parts.append(words[j + 2][0]); j += 2
        tail = re.search(r'[.,?:]$', parts[-1]); txt = ''.join(parts).lower().rstrip('.,?:') + (tail.group(0) if tail else '')
        disp.append([txt, w[1], words[j][2], w[3]]); k = j + 1; continue
    txt = re.sub(r'^Prenet', 'PRENET', w[0]); txt = re.sub(r'^Nex$', 'NEX', txt)
    disp.append([txt, w[1], w[2], w[3]]); k += 1
# caption chunks: up to 6 words or 34 characters, a new chunk after . ? : and at every paragraph
chunks, cur = [], []
for k, w in enumerate(disp):
    cur.append(k); txt = ' '.join(disp[j][0] for j in cur)
    end = k + 1 == len(disp) or disp[k + 1][3] != w[3] or re.search(r'[.?:]$', w[0]) or (re.search(r',$', w[0]) and len(cur) >= 3) or len(cur) >= 6 or len(txt) >= 34
    if end: chunks.append(cur); cur = []
caps = [{'t0': disp[c[0]][1] - 0.12, 't1': disp[c[-1]][2] + 0.25, 'w': c} for c in chunks]
for a, b in zip(caps, caps[1:]): a['t1'] = min(a['t1'], b['t0'])
TLd = {'fps': FPS, 'T': T, 'lead': LEAD, 'paras': paras, 'words': words, 'disp': disp, 'hl': hls, 'caps': caps}
json.dump(TLd, open(os.path.join(B, 'timeline.json'), 'w'))
sfx = {'whoosh': [p['s0'] + 0.05 for p in paras[1:]], 'click': [h['t0'] + 0.1 for h in hls], 'pop': [], 'tick': []}
for pid, word in [('outline', 'numbers'), ('outline', 'four'), ('outline', 'link'), ('outline', 'webinars'), ('outline', 'tools'),
                  ('recap', 'numbers'), ('recap', 'four'), ('recap', 'referral'), ('recap', 'webinars'), ('recap', 'presentation'), ('recap', 'coming')]:
    sfx['tick'].append(cue(next(p for p in paras if p['id'] == pid), word))
for pid, word in [('welcome', 'congratulations'), ('oneline', 'stadium'), ('world', 'two'), ('sa', 'South'), ('cta', 'mtgtribe'),
                  ('group', 'mtgtribe'), ('teach', 'share'), ('pays', 'action'), ('bye', 'best')]:
    sfx['pop'].append(cue(next(p for p in paras if p['id'] == pid), word))
json.dump({'T': T, 'lead': LEAD, 'end_vo': paras[-1]['b'], 'sfx': sfx}, open(os.path.join(B, 'stage', 'mixcues.json'), 'w'))
if len(sys.argv) > 2 and sys.argv[2] == 'data':
    rects = json.load(open(os.path.join(B, 'rects.json')))
    open(os.path.join(B, 'stage', 'data.js'), 'w').write('window.TL=' + json.dumps(TLd) + ';\nwindow.RECTS=' + json.dumps(rects) + ';\n')
print('T', T, 'paras', len(paras), 'steps', step, 'hl', len(hls), 'caps', len(caps))
