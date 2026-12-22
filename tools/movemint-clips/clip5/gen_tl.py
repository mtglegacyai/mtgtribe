# Clip 5 "He Got Rug Pulled. So He Built This.": a story, not a feature. Cold open on a 3D rug pull, a rug-pull definition, the word
# MOVEMENT, the MOVEMENT to MOVEMINT reveal, a warm ending on "I'm building for someone".
import json
W = json.load(open('words_raw.json')); S = json.load(open('segs.json'))
def at(i): return round(W[i][0], 3)
def en(i): return round(W[i][1], 3)
FIX = {'BELIEVE': 'BELIEVES', 'FRICKIN': 'FREAKING'}
def disp(i):
    d = W[i][2].upper().rstrip(',.'); return FIX.get(d, d)
for i, w in [(2, 'rug'), (6, 'scammed'), (11, 'People'), (14, 'dirty.'), (15, 'Crypto'), (19, 'People'), (24, 'pulling.'), (25, 'But'),
             (29, 'need?'), (33, 'movement.'), (34, 'Literally.'), (35, 'At'), (43, 'believe'), (50, 'movement,'), (51, 'which'), (54, 'name'),
             (57, 'token,'), (60, "I'm"), (63, 'animal.'), (66, 'sleep.'), (67, 'The'), (79, 'first'), (80, 'kid'), (84, "I'm"), (87, 'someone.')]:
    assert W[i][2].lower().strip(",.?'") == w.lower().strip(",.?'"), (i, W[i][2], w)
HOOK_END = 2.25
B = {'rug': [0.0, at(11) - 0.06], 'word': [at(33) - 0.06, at(35) - 0.06], 'name': [at(51) - 0.06, at(60) - 0.06]}
B = {k: [round(v[0], 3), round(v[1], 3)] for k, v in B.items()}
LAST = en(87); END = round(LAST + 0.25, 3)                    # a held beat after "someone" before the end card
SCROLL_FROM = round(END + 1.3, 3); SCROLL_DUR = 3.0; SCROLL_PX = 71
T = round(SCROLL_FROM + SCROLL_DUR + 1.1, 2)
DEF = [round(at(19) - 0.05, 3), round(at(25) - 0.08, 3)]       # the rug-pull definition card, while he says "stop rug pulling"

CH = [(11, 12), (13, 14), (15, 16), (17, 18),
      (25, 27), (28, 29), (30, 32),
      (35, 37), (38, 40), (41, 43), (44, 46), (47, 49), (50, 50),
      (60, 62), (63, 63), (64, 66),
      (67, 69), (70, 72), (73, 75), (76, 78), (79, 80), (81, 83), (84, 85), (86, 87)]
EMO = {'DIRTY': '😤', 'CHANGE': '⚠️', 'NEED?': '🤔', 'MOVEMENT': '✊', 'ANIMAL': '🐺', 'SLEEP': '🌙', 'KID': '👶', 'SOMEONE': '🤍'}
KEY = {'DIRTY', 'CHANGE', 'CRYPTO', 'NEED?', 'BELIEVES', 'MOVEMENT', 'ANIMAL', 'SLEEP', 'REASON', 'FIRST', 'KID', 'SOMEONE'}
chunks = []
for a, b in CH:
    ws = [[at(i), en(i), disp(i), disp(i) in KEY, EMO.get(disp(i), '')] for i in range(a, b + 1)]
    chunks.append({'t0': at(a), 'w': ws})
for k, c in enumerate(chunks):
    nxt = chunks[k + 1]['t0'] if k + 1 < len(chunks) else END
    c['t1'] = round(min(nxt, c['w'][-1][1] + 0.5), 3)
for c in chunks:
    for b0, b1 in list(B.values()) + [DEF]:
        if c['t0'] < b0 < c['t1']: c['t1'] = b0
chunks = [c for c in chunks if not any(b0 <= c['t0'] < b1 for b0, b1 in list(B.values()) + [DEF]) and c['t0'] >= HOOK_END + 0.4]

TZ = [(HOOK_END, {'l1': 'The Founder', 'l2': 'Got Rug Pulled', 'e': '😤'}),
      (at(15), {'l1': 'Crypto Needs', 'l2': 'A Change', 'e': '⚠️'}),
      (at(19), {'small': 'Stop The', 'big': 'Rug Pulls', 'e': '🛑'}),
      (at(25), {'l1': 'What Does', 'l2': 'Crypto Need?', 'e': '🤔'}),
      (B['word'][0], {'l1': 'It Needs', 'l2': 'A Movement', 'e': '✊'}),
      (at(35), {'l1': 'If Everyone', 'l2': 'Believes', 'e': '🙌'}),
      (B['name'][0], {'l1': "That's Why It's", 'l2': 'Called MoveMint', 'e': '💡'}),
      (at(60), {'l1': 'He Builds', 'l2': 'Day And Night', 'e': '🌙'}),
      (at(67), {'l1': 'The Real Reason', 'l2': 'He Builds', 'e': '🤍'}),
      (at(79), {'l1': 'His First Child', 'l2': 'Is On The Way', 'e': '👶'}),
      (at(84), {'l1': "He's Building", 'l2': 'For Someone', 'e': '🤍'}),
      (END, {'l1': 'Watch Every Video', 'l2': 'And The 4 Simple Steps', 'e': '👇'})]
RUG = dict(pull=round(at(2) - 0.06, 3), stamp=at(6), million=at(8))
WORD = dict(slam=at(33), lit=at(34))
NAME = dict(flip=at(54), plus=at(57))
WARM = [at(67), END]
SEGT = [s[0] for s in S['segs']]
PUNCH = sorted(set([t for t in SEGT if t > 2.5] + [at(14), at(29), at(66)]))
TL = dict(fps=30, T=T, srcfps=25, speed=S['speed'], segs=S['segs'], hookEnd=HOOK_END, B=B, chunks=chunks, tz=TZ, end=END,
          tap=round(END + 0.65, 3), punch=PUNCH, scrollFrom=SCROLL_FROM, scrollDur=SCROLL_DUR, scrollPx=SCROLL_PX,
          rug=RUG, deff=DEF, word=WORD, name=NAME, warm=WARM)
open('stage/timeline.js', 'w').write('window.TL=' + json.dumps(TL, ensure_ascii=False) + ';\n')
sfx = {'whoosh': [0.0, HOOK_END, RUG['pull'], B['word'][0], B['name'][0], END],
       'pop': [RUG['stamp'], RUG['million'], WORD['slam'], WORD['lit'], NAME['flip'], DEF[0]],
       'tick': [NAME['plus']],
       'click': [TL['tap']]}
json.dump({'sfx': sfx, 'T': T, 'outroFrom': WARM[0]}, open('mixcues.json', 'w'))
print('T', T, 'END', END, 'B', B, 'DEF', DEF, 'chunks', len(chunks))
for c in chunks: print(c['t0'], c['t1'], ' '.join(w[2] + w[4] for w in c['w']))
