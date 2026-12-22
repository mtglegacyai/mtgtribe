# Clip 3 "Only You Can Open Your Wallet": beats, captions, 3D and 2D cutaways, title-zone states, end card, sound cues.
import json
W = json.load(open('words_raw.json')); S = json.load(open('segs.json'))
def at(i): return round(W[i][0], 3)
def en(i): return round(W[i][1], 3)
FIX = {'MOVEMENT.': 'MOVEMINT', 'MOVEMENT,': 'MOVEMINT', 'MOVEMENT': 'MOVEMINT'}
def disp(i):
    d = W[i][2].upper(); d = FIX.get(d, d)
    return d.rstrip(',.')
# sanity: the words this timeline is keyed to
for i, w in [(6, 'If'), (16, "couldn't."), (19, 'Nobody'), (24, 'you.'), (25, 'And'), (32, 'Solana,'), (34, 'movement,'), (36, 'stocks.'),
             (37, 'You'), (43, 'time,'), (44, 'any'), (56, 'stocks'), (59, 'You'), (63, 'wallet.'), (64, "It's"), (66, 'automatic'),
             (67, 'through'), (70, 'Wherever'), (76, 'automatically'), (83, 'holders'), (86, 'rewards'), (89, 'stocks.')]:
    assert W[i][2] == w, (i, W[i][2], w)
HOOK_END = 2.25
# cutaways: 3D (lock, move, drops) and 2D (wallets)
B = {'lock': [at(19) - 0.06, at(25) - 0.06], 'move': [at(25) - 0.06, at(37) - 0.08], 'wallets': [at(44) - 0.06, at(59) - 0.08],
     'drops': [at(67) - 0.06, en(89) + 0.1]}
B = {k: [round(v[0], 3), round(v[1], 3)] for k, v in B.items()}
LAST = W[-1][1]; END = round(LAST + 0.1, 3)
SCROLL_FROM = round(END + 1.3, 3); SCROLL_DUR = 3.0; SCROLL_PX = 71
T = round(SCROLL_FROM + SCROLL_DUR + 1.1, 2)

CH = [(6, 8), (9, 11), (12, 14), (15, 16), (17, 18),          # if i wanted / to get access / to your wallet / i couldn't / it's impossible
      (37, 39), (40, 41), (42, 43),                           # you can move / them at / any time
      (59, 61), (62, 63), (64, 66)]                           # you can use / any wallet / it's all automatic
EMO = {"COULDN'T": '🚫', 'IMPOSSIBLE': '🔒', 'TIME': '⏰', 'WALLET': '✅', 'AUTOMATIC': '⚡'}
KEY = {'ACCESS', 'WALLET', "COULDN'T", 'IMPOSSIBLE', 'MOVE', 'ANY', 'TIME', 'AUTOMATIC'}
chunks = []
for a, b in CH:
    ws = [[at(i), en(i), disp(i), disp(i) in KEY, EMO.get(disp(i), '')] for i in range(a, b + 1)]
    if (a, b) == (12, 14): ws[-1][4] = ''                      # "to your wallet": no tick yet
    chunks.append({'t0': at(a), 'w': ws})
for k, c in enumerate(chunks):
    nxt = chunks[k + 1]['t0'] if k + 1 < len(chunks) else END
    c['t1'] = round(min(nxt, c['w'][-1][1] + 0.5), 3)
for c in chunks:                                   # never inside a cutaway
    for b0, b1 in B.values():
        if c['t0'] < b0 < c['t1']: c['t1'] = b0
chunks = [c for c in chunks if not any(b0 <= c['t0'] < b1 for b0, b1 in B.values())]

MAIN = {'l1': 'Only You Can', 'l2': 'Open Your Wallet', 'e': '🔐'}
TZ = [(HOOK_END, MAIN),
      (at(6), {'small': 'Even The Founder', 'big': "Can't Get In", 'e': '🚫'}),
      (at(17), {'small': "It's", 'big': 'Impossible', 'e': '🔒'}),
      (B['lock'][0], {'l1': 'Nobody Has Access', 'l2': 'But You', 'e': '🔑'}),
      (B['move'][0], {'l1': 'Move Your', 'l2': 'Tokens', 'e': '💸'}),
      (at(32), {'small': 'Your', 'big': 'SOL', 'e': '🟣'}), (at(34), {'small': 'Your', 'big': 'MINT', 'e': '🪙'}),
      (at(36), {'small': 'Your', 'big': 'Stocks', 'e': '📈'}),
      (B['move'][1], {'l1': 'Move Them', 'l2': 'Any Time', 'e': '⏰'}),
      (B['wallets'][0], {'l1': 'Any Solana', 'l2': 'Wallet', 'e': '👛'}),
      (at(54), {'l1': 'Your Stocks', 'l2': 'Arrive There Too', 'e': '📈'}),
      (B['wallets'][1], {'l1': 'Any Solana', 'l2': 'Wallet', 'e': '✅'}),
      (at(64), {'l1': "It's All", 'l2': 'Automatic', 'e': '⚡'}),
      (B['drops'][0], {'l1': 'Through The', 'l2': 'Blockchain', 'e': '⛓️'}),
      (at(70), {'l1': 'Wherever', 'l2': 'You Hold', 'e': '📍'}),
      (at(76), {'l1': 'Sent Out', 'l2': 'Automatically', 'e': '⚡'}),
      (at(83), {'l1': 'To All', 'l2': 'The Holders', 'e': '👥'}),
      (at(86), {'l1': 'Rewards And', 'l2': 'Stocks', 'e': '📈'}),
      (END, {'l1': 'Watch Every Video', 'l2': 'And The 4 Simple Steps', 'e': '👇'})]
# lock: the face scan runs, the padlock snaps shut on "you"
LOCK = dict(scan=round(at(19) + 0.1, 3), ok=round(at(23), 3), shut=round(at(24) + 0.05, 3))
# move: the path lights on "move", then a coin flies across on each thing he names
MOVE = dict(path=round(at(28) - 0.05, 3), items=[[round(at(32) - 0.12, 3), 'sol'], [round(at(34) - 0.12, 3), 'mint'], [round(at(36) - 0.14, 3), 'stock']], fly=0.55)
# wallets: a row for each wallet he names, stocks tags on "stocks"
WAL = dict(rows=[[round(at(44) + 0.02, 3), 'Phantom', '#ab9ff2', 'P'], [round(at(47), 3), 'Trust Wallet', '#3375bb', 'T'],
                 [round(at(50), 3), 'Jupiter', '#21c29a', 'J'], [round(at(52), 3), 'SafePal', '#4a5cff', 'S']],
           note=round(at(44) + 0.7, 3), stocks=round(at(56), 3))
# drops: a ping over each wallet on "wherever", rewards rain on "automatically", a burst on "rewards" and "stocks"
DROP = dict(ping=[at(70), at(72), round(at(74) + 0.05, 3)], rain=at(76), burst=[at(86), at(89)])
SEGT = [s[0] for s in S['segs']]
PUNCH = sorted(set([t for t in SEGT if t > 0.1] + [at(16), at(18), at(42), at(62)]))
TL = dict(fps=30, T=T, srcfps=25, speed=S['speed'], segs=S['segs'], hookEnd=HOOK_END, B=B, chunks=chunks, tz=TZ, end=END,
          tap=round(END + 0.65, 3), punch=PUNCH, scrollFrom=SCROLL_FROM, scrollDur=SCROLL_DUR, scrollPx=SCROLL_PX,
          lock=LOCK, move=MOVE, wal=WAL, drop=DROP)
open('stage/timeline.js', 'w').write('window.TL=' + json.dumps(TL, ensure_ascii=False) + ';\n')
lands = [round(t + MOVE['fly'], 3) for t, _ in MOVE['items']]
sfx = {'whoosh': [0.0, HOOK_END] + [v[0] for v in B.values()] + [END],
       'pop': lands + [r[0] for r in WAL['rows']] + DROP['burst'],
       'tick': [LOCK['scan'], round(LOCK['scan'] + 0.35, 3)] + DROP['ping'] + [round(WAL['stocks'] + 0.08 * i, 3) for i in range(4)],
       'click': [LOCK['shut'], TL['tap']]}
json.dump({'sfx': sfx, 'T': T}, open('mixcues.json', 'w'))
print('T', T, 'END', END, 'B', B, 'chunks', len(chunks))
for c in chunks: print(c['t0'], c['t1'], ' '.join(w[2] + w[4] for w in c['w']))
