# Clip 4 "AI Checks Every Push-Up (And The Workout Is Optional)": beats, captions, cutaways, title states, end card, sound cues.
import json
W = json.load(open('words_raw.json')); S = json.load(open('segs.json'))
def at(i): return round(W[i][0], 3)
def en(i): return round(W[i][1], 3)
FIX = {'MOVEMENTS.': 'MINT', 'MOVEMENT': 'MINT', 'MEDALS': 'METALS', 'WORKOUT,': 'WORKOUT'}
def disp(i):
    d = W[i][2].upper(); d = FIX.get(d, d)
    return d.rstrip(',.')
for i, w in [(8, 'on'), (10, 'on'), (12, 'missions'), (14, 'AI'), (25, 'perfect'), (28, 'I'), (34, 'up'), (37, 'burpees'), (40, "I'm"),
             (49, 'So'), (62, 'earn.'), (63, 'So'), (67, 'is'), (71, 'your'), (78, 'catch'), (86, 'neighborhood.'), (87, "I'm"), (95, "There's"),
             (99, 'come.'), (100, 'That'), (107, "That's"), (111, 'the'), (117, 'stock'), (120, 'medals'), (124, "that's"), (133, 'you'),
             (141, 'you'), (145, 'rewards')]:
    assert W[i][2] == w, (i, W[i][2], w)
HOOK_END = 2.25
B = {'push': [at(14) - 0.06, at(28) - 0.06], 'moves': [at(28) - 0.06, at(49) - 0.06], 'map': [at(67) - 0.05, at(87) - 0.06],
     'drops': [at(111) - 0.06, at(133) - 0.06]}
B = {k: [round(v[0], 3), round(v[1], 3)] for k, v in B.items()}
LAST = W[-1][1]; END = round(LAST + 0.12, 3)
SCROLL_FROM = round(END + 1.3, 3); SCROLL_DUR = 3.0; SCROLL_PX = 71
T = round(SCROLL_FROM + SCROLL_DUR + 1.1, 2)

CH = [(8, 9), (10, 12),                                         # on there / on the missions
      (49, 50), (51, 53), (54, 56), (57, 58), (59, 60), (61, 62),  # so yes / there's other ways / to work out / and play / the game / and earn
      (64, 65), (66, 66),                                       # right now / currently
      (87, 88), (89, 91), (92, 94), (95, 97), (98, 99),         # i'm doing / so many updates / every single day / there's a lot / to come
      (100, 102), (103, 105), (106, 106), (107, 108), (109, 110),  # that has nothing / to do with / workout / that's just / another utility
      (133, 135), (136, 138), (139, 140), (141, 143), (144, 145)]  # you don't have / to work out / at all / you still earn / the rewards
EMO = {'MISSIONS': '🏆', 'OUT': '💪', 'GAME': '🎮', 'EARN': '✨', 'DAY': '🛠️', 'COME': '🚀', 'WORKOUT': '🤷', 'ALL': '🙌', 'REWARDS': '🎁'}
KEY = {'MISSIONS', 'OTHER', 'WORK', 'OUT', 'GAME', 'CURRENTLY', 'UPDATES', 'DAY', 'COME', 'NOTHING', 'WORKOUT', 'UTILITY', "DON'T", 'ALL', 'STILL', 'REWARDS'}
chunks = []
for a, b in CH:
    ws = [[at(i), en(i), disp(i), disp(i) in KEY, EMO.get(disp(i), '')] for i in range(a, b + 1)]
    if (a, b) == (54, 56): ws[1][3] = True
    if (a, b) in ((136, 138), (141, 143)): ws[-1][4] = ''        # "to work out" and "you still earn": no emoji, the twist speaks for itself
    chunks.append({'t0': at(a), 'w': ws})
for k, c in enumerate(chunks):
    nxt = chunks[k + 1]['t0'] if k + 1 < len(chunks) else END
    c['t1'] = round(min(nxt, c['w'][-1][1] + 0.5), 3)
for c in chunks:
    for b0, b1 in B.values():
        if c['t0'] < b0 < c['t1']: c['t1'] = b0
chunks = [c for c in chunks if not any(b0 <= c['t0'] < b1 for b0, b1 in B.values())]
chunks = [c for c in chunks if c['t0'] >= HOOK_END + 0.5]    # no captions until the link pill has risen out of the caption band

MAIN = {'l1': 'AI Checks', 'l2': 'Every Push-Up', 'e': '💪'}
TZ = [(HOOK_END, {'l1': 'A Push-Up Contest', 'l2': 'In The Missions', 'e': '🏆'}),          # the hook already said AI checks every push-up
      (B['push'][0], {'l1': 'AI Tracks', 'l2': 'Every Move', 'e': '🤖'}),
      (at(25), {'l1': 'Perfect', 'l2': 'Push-Ups Only', 'e': '✅'}),
      (B['moves'][0], {'l1': 'More Workouts', 'l2': 'Coming Next', 'e': '🔜'}),
      (at(49), {'l1': 'More Ways To', 'l2': 'Move And Play', 'e': '🎮'}),
      (at(63), {'l1': 'What It Tracks', 'l2': 'Right Now', 'e': '📍'}),
      (B['map'][0], {'small': 'It Tracks Your', 'big': 'Walking', 'e': '🚶'}),
      (at(71), {'small': 'And Your', 'big': 'Sprints', 'e': '🏃'}),
      (at(78), {'l1': 'Catch Things In', 'l2': 'Your Neighbourhood', 'e': '✨'}),
      (B['map'][1], {'l1': 'New Updates', 'l2': 'Every Single Day', 'e': '🛠️'}),
      (at(95), {'l1': "There's A Lot", 'l2': 'To Come', 'e': '🚀'}),
      (at(100), {'l1': 'Plot Twist:', 'l2': 'Workout Is Optional', 'e': '🤷'}),
      (B['drops'][0], {'l1': 'Just Hold', 'l2': 'MINT', 'e': '🪙'}),
      (at(117), {'l1': 'Stocks And', 'l2': 'Metals', 'e': '📈'}),
      (at(124), {'l1': 'Rewards While', 'l2': 'You Hold', 'e': '🪙'}),
      (B['drops'][1], {'l1': 'No Workout', 'l2': 'Needed', 'e': '🙌'}),
      (at(141), {'l1': 'Rewards Come', 'l2': 'From Holding', 'e': '🎁'}),
      (END, {'l1': 'Watch Every Video', 'l2': 'And The 4 Simple Steps', 'e': '👇'})]
# push-ups: a rep bottoms out every 1.35 s from the start of the cutaway; the PERFECT stamp lands on "perfect"
P0 = B['push'][0]; REPS = [round(P0 + 0.675 + 1.35 * k, 3) for k in range(5) if P0 + 0.675 + 1.35 * k < B['push'][1] - 0.2]
# the workout cards: push-ups live, up-downs and burpees next
MOVES = [[round(B['moves'][0] + 0.1, 3), 'Push-Ups', '💪', 'Live Now', 1], [at(34), 'Up-Downs', '🔁', 'Coming Next', 0], [at(37), 'Burpees', '🤸', 'Coming Next', 0]]
MOVENOTE = at(41)
COINS = [round(at(78) + 0.1, 3), round(at(80) + 0.05, 3), round(at(83), 3), round(at(86) + 0.1, 3)]
SPRINT = [at(71), round(at(73) + 0.35, 3)]
DROP = dict(rain=round(B['drops'][0] + 0.45, 3), burst=[at(117), at(120)])
SEGT = [s[0] for s in S['segs']]
PUNCH = sorted(set([t for t in SEGT if t > 0.1] + [at(12), at(62), at(99), at(106), at(140), at(145)]))
TL = dict(fps=30, T=T, srcfps=25, speed=S['speed'], segs=S['segs'], hookEnd=HOOK_END, B=B, chunks=chunks, tz=TZ, end=END,
          tap=round(END + 0.65, 3), punch=PUNCH, scrollFrom=SCROLL_FROM, scrollDur=SCROLL_DUR, scrollPx=SCROLL_PX,
          perfect=at(25), reps=REPS, moves=MOVES, movenote=MOVENOTE, coins=COINS, sprint=SPRINT, drop=DROP)
open('stage/timeline.js', 'w').write('window.TL=' + json.dumps(TL, ensure_ascii=False) + ';\n')
sfx = {'whoosh': [0.0, HOOK_END] + [v[0] for v in B.values()] + [END],
       'pop': [m[0] for m in MOVES] + COINS + [TL['perfect']] + DROP['burst'],
       'tick': REPS + [MOVENOTE],
       'click': [TL['tap']]}
json.dump({'sfx': sfx, 'T': T}, open('mixcues.json', 'w'))
print('T', T, 'END', END, 'B', B, 'chunks', len(chunks), 'reps', REPS)
for c in chunks: print(c['t0'], c['t1'], ' '.join(w[2] + w[4] for w in c['w']))
