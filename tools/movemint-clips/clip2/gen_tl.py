# Clip 2 "Why He Built MoveMint": beats, captions, 3D and 2D cutaways, title-zone states, end card, sound cues.
import json
W = json.load(open('words_raw.json')); S = json.load(open('segs.json'))
def at(i): return round(W[i][0], 3)
def en(i): return round(W[i][1], 3)
FIX = {'MOVEMENT.': 'MOVEMINT', 'MOVEMENT': 'MOVEMINT'}
def disp(i):
    d = W[i][2].upper(); d = FIX.get(d, d)
    return d if d in ('DAY.',) else d.rstrip(',.')
HOOK_END = 2.25
# cutaways: 3D (mon, ar, map, ar2) and 2D (push, search)
B = {'mon': [at(13) - 0.05, at(25) - 0.08], 'ar': [at(36) - 0.05, at(47) - 0.02], 'map': [at(66) - 0.04, at(84) - 0.02],
     'ar2': [at(89) - 0.04, at(102) - 0.04], 'push': [at(102) - 0.04, at(117) - 0.02], 'search': [at(126) - 0.05, en(143) + 0.05]}
B = {k: [round(v[0], 3), round(v[1], 3)] for k, v in B.items()}
LAST = W[-1][1]; END = round(LAST + 0.1, 3)
SCROLL_FROM = round(END + 1.3, 3); SCROLL_DUR = 3.0; SCROLL_PX = 71
T = round(SCROLL_FROM + SCROLL_DUR + 1.1, 2)

CH = [(10, 12),                                   # that are just
      (25, 27), (28, 29), (30, 32), (33, 34), (35, 35),          # this gives you / an opportunity / to get involved / in crypto / while
      (47, 50), (51, 52), (53, 54), (55, 57), (58, 59), (60, 62), (63, 65),  # and you can still / get your / workout in / and get your / blood flowing / and that's why / i made this
      (84, 85), (86, 88),                         # it uses / your real camera
      (117, 119), (120, 121), (122, 125)]         # go to the / app store / and just type in
EMO = {'FLOWING': '💪', 'THIS': '', 'CAMERA': '📸', 'STORE': '📲', 'CRYPTO': '🪙'}
KEY = {'OPPORTUNITY', 'INVOLVED', 'CRYPTO', 'WORKOUT', 'BLOOD', 'FLOWING', 'WHY', 'MADE', 'REAL', 'CAMERA', 'APP', 'STORE'}
chunks = []
for a, b in CH:
    ws = [[at(i), en(i), disp(i), disp(i) in KEY, EMO.get(disp(i), '')] for i in range(a, b + 1)]
    if (a, b) == (63, 65): ws[-1][4] = '💡'; ws[-1][3] = True
    chunks.append({'t0': at(a), 'w': ws})
for k, c in enumerate(chunks):
    nxt = chunks[k + 1]['t0'] if k + 1 < len(chunks) else END
    c['t1'] = round(min(nxt, c['w'][-1][1] + 0.5), 3)
for c in chunks:                                   # never inside a cutaway
    for b0, b1 in B.values():
        if c['t0'] < b0 < c['t1']: c['t1'] = b0
chunks = [c for c in chunks if not any(b0 <= c['t0'] < b1 for b0, b1 in B.values())]

MAIN = {'l1': 'Why He Built', 'l2': 'MoveMint World', 'e': '🌍'}
TZ = [(HOOK_END, MAIN),
      (B['mon'][0], {'small': 'Crypto Traders', 'big': 'Screens All Day', 'e': '😩'}),
      (B['mon'][1], MAIN),
      (B['ar'][0], {'big': 'Go Outside', 'e': '🌳'}), (at(38), {'big': 'Walk Around', 'e': '🚶'}),
      (at(40), {'l1': 'Augmented', 'l2': 'Reality', 'e': '📱'}), (at(45), {'small': 'Using', 'big': 'AI', 'e': '🤖'}),
      (B['ar'][1], MAIN),
      (B['map'][0], {'l1': 'Walk Your', 'l2': 'Neighbourhood', 'e': '🏘️'}), (at(79), {'l1': 'Catch Things', 'l2': 'In AR', 'e': '✨'}),
      (B['map'][1], MAIN),
      (B['ar2'][0], {'l1': 'Catch It With', 'l2': 'Your Hand', 'e': '✋'}), (at(97), {'l1': 'Collect', 'l2': 'Mint Points', 'e': '⭐'}),
      (B['ar2'][1], {'l1': 'AI Checks', 'l2': 'Every Push Up', 'e': '🤖'}),
      (B['push'][1], MAIN),
      (B['search'][0], {'l1': 'Find It On', 'l2': 'The App Store', 'e': '🔍'}), (at(133), {'l1': 'Look For', 'l2': 'The Robot Logo', 'e': '🤖'}),
      (END, {'l1': 'Watch Every Video', 'l2': 'And The 4 Simple Steps', 'e': '👇'})]
COINS = [round(at(72) + 0.1, 3), round(at(76) + 0.05, 3), round(at(79) + 0.05, 3), round(at(82) + 0.1, 3)]   # map collectibles pop
TYPE = [(at(126), 'Move'), (at(127), 'MoveM'), (at(128), 'MoveMi'), (at(129), 'MoveMin'), (at(130), 'MoveMint')]
SEGT = [s[0] for s in S['segs']]
PUNCH = sorted(set([t for t in SEGT if t > 0.1] + [at(29), at(61), at(64)]))
TL = dict(fps=30, T=T, srcfps=25, speed=S['speed'], segs=S['segs'], hookEnd=HOOK_END, B=B, chunks=chunks, tz=TZ, end=END,
          tap=round(END + 0.65, 3), punch=PUNCH, scrollFrom=SCROLL_FROM, scrollDur=SCROLL_DUR, scrollPx=SCROLL_PX,
          coins=COINS, catch=at(91), points=at(97), perfect=at(114), reps=[at(104), at(108), at(113)], type=TYPE,
          result=at(131), robot=at(137), webnote=at(139))
open('stage/timeline.js', 'w').write('window.TL=' + json.dumps(TL, ensure_ascii=False) + ';\n')
sfx = {'whoosh': [0.0, HOOK_END] + [v[0] for v in B.values()] + [END],
       'pop': COINS + [TL['points'], TL['result'], TL['perfect']],
       'tick': [t for t, _ in TYPE] + TL['reps'],
       'click': [TL['catch'], TL['tap']]}
json.dump({'sfx': sfx, 'T': T}, open('mixcues.json', 'w'))
print('T', T, 'END', END, 'B', B, 'chunks', len(chunks))
for c in chunks: print(c['t0'], c['t1'], ' '.join(w[2] + w[4] for w in c['w']))
