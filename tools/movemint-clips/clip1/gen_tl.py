# Sample 2 timeline: beats, kinetic caption chunks, 3D cutaway cues, title-zone states, end card, sound cues.
import json
W = json.load(open('words_raw.json'))           # [start, end, word] on the clip timeline (already 1.06x)
S = json.load(open('segs.json'))
FIX = {'NIVITA,': 'NVIDIA,', 'Nivida': 'NVIDIA', 'Nivida,': 'NVIDIA,'}
def disp(w): return FIX.get(w, w).upper()
def at(i): return round(W[i][0], 3)

HOOK_END = 2.30
B1 = [5.12, 10.40]; B2 = [11.80, 14.75]; B3 = [21.66, 24.50]
LAST = W[-1][1]; END = round(LAST + 0.08, 3); TRACK_AT = END
SCROLL_FROM = round(END + 1.3, 3); SCROLL_DUR = 3.0; SCROLL_PX = 71      # the hero, then a slow little scroll that ends as on MTG's phone
T = round(SCROLL_FROM + SCROLL_DUR + 1.1, 2)

# caption chunks (founder-full parts only; cutaways speak through the big title zone)
CH = [(8, 10), (11, 12), (13, 14), (15, 16), (17, 18),          # so the beauty / of this / project is / you actually / earn stocks
      (27, 28), (29, 29), (30, 31),                             # just by / holding / the token
      (37, 38), (39, 40), (41, 43), (44, 45), (46, 46), (47, 48), (49, 49), (50, 50), (51, 52), (53, 54),
      (55, 56), (57, 59), (60, 61), (62, 63), (64, 64),
      (72, 72), (73, 73), (74, 74), (75, 77)]
EMO = {'STOCKS': '📈', 'STOCKS,': '📈', 'TOKEN,': '✊', 'DAY.': '📅', 'NO': '🚫', 'WALLET,': '👛', 'WALLET.': '👛', 'TIME': '⏱️', 'TIME.': '⏱️', 'TOKENIZED': '🪙'}
KEY = {'STOCKS', 'STOCKS,', 'BEAUTY', 'HOLDING', 'REAL', 'TIME', 'TIME.', 'EVERY', 'SINGLE', 'DAY.', 'NO', 'CLAIMING', 'HOLD', 'WALLET,',
       'WALLET.', 'TOKENIZED', 'TOKEN,', 'EARN'}
chunks = []
for a, b in CH:
    ws = []
    for i in range(a, b + 1):
        d = disp(W[i][2]); ws.append([at(i), round(W[i][1], 3), d.rstrip(',.') if d not in ('DAY.', 'WALLET.') else d.rstrip('.'), d in KEY, EMO.get(d, '')])
    chunks.append({'t0': at(a), 'w': ws})
for k, c in enumerate(chunks):
    nxt = chunks[k + 1]['t0'] if k + 1 < len(chunks) else END
    c['t1'] = round(min(nxt, c['w'][-1][1] + 0.5), 3)
# a chunk never shows inside a cutaway
for c in chunks:
    for b0, b1 in (B1, B2, B3):
        if b0 <= c['t0'] < b1: c['skip'] = True
        if c['t0'] < b0 < c['t1']: c['t1'] = b0
chunks = [c for c in chunks if not c.get('skip')]

ITEMS = [(at(18), 'stock', 'STOCKS', '📈'), (at(19), 'cash', 'CASH', '💵'), (at(20), 'metals', 'METALS', '⛏️'), (at(21), 'gold', 'GOLD', '🥇'),
         (at(22), 'silver', 'SILVER', '🥈'), (at(23), 'platinum', 'PLATINUM', '✨'), (at(24), 'copper', 'COPPER', '🟤'),
         (at(25), 'bond', 'BONDS', '🏛️')]
CARDS = [(at(33), 'NVDA', 'Nvidia'), (at(34), 'TSLA', 'Tesla'), (at(35), 'AMZN', 'Amazon'), (at(36), 'MSFT', 'Microsoft')]
DROPS = [round(at(65) + i * 0.3, 3) for i in range(8)]       # parachute coins, "automatically get airdropped multiple times per day"
MAIN = {'l1': 'Hold <m>MINT</m>. Get Stocks', 'l2': 'Dropped In Your Wallet'}
TZ = [(HOOK_END, MAIN)]
for t, k, lab, e in ITEMS: TZ.append((t, {'big': lab, 'e': e}))
TZ.append((B1[1], MAIN))
for t, tk, nm in CARDS: TZ.append((t, {'small': 'Tokenized Stocks', 'big': nm.upper()}))
TZ.append((B2[1], MAIN))
TZ.append((B3[0], {'big': 'Auto Airdrop', 'e': '🪂'})); TZ.append((at(68), {'l1': 'Multiple Times', 'l2': 'Per Day', 'e': '🔁'}))
TZ.append((B3[1], MAIN))
TZ.append((END, {'l1': 'Watch Every Video', 'l2': 'And The 4 Simple Steps', 'e': '👇'}))
# the claim gag: a CLAIM button appears on "no", the finger goes for it, a red cross on "function", the stamp lands
CLAIM = {'in': at(48), 'aim': at(49), 'x': at(50), 'stamp': round(at(51) + 0.05, 3), 'out': round(W[54][1] + 0.1, 3)}
SEGT = [s[0] for s in S['segs']]
PUNCH = sorted(set([t for t in SEGT if t > 0.1] + [at(10), at(29), at(44), at(57), at(73)]))
TL = dict(fps=30, T=T, srcfps=25, speed=S['speed'], segs=S['segs'], hookEnd=HOOK_END, B=[B1, B2, B3], chunks=chunks, items=ITEMS,
          cards=CARDS, drops=DROPS, tz=TZ, claim=CLAIM, end=END, trackAt=TRACK_AT, tap=round(END + 0.65, 3), punch=PUNCH,
          scrollFrom=SCROLL_FROM, scrollDur=SCROLL_DUR, scrollPx=SCROLL_PX)
open('stage/timeline.js', 'w').write('window.TL=' + json.dumps(TL, ensure_ascii=False) + ';\n')
sfx = {'whoosh': [0.0, HOOK_END] + [b[0] for b in (B1, B2, B3)] + [b[1] for b in (B1, B2, B3)] + [END],
       'pop': [i[0] for i in ITEMS] + [CLAIM['in'], CLAIM['stamp']],
       'tick': [c[0] for c in CARDS] + DROPS[::2],
       'click': [CLAIM['x'], TL['tap']]}
json.dump({'sfx': sfx, 'trackAt': TRACK_AT, 'T': T}, open('mixcues.json', 'w'))
print('T', T, 'end', END, 'chunks', len(chunks), 'items', [i[0] for i in ITEMS], 'cards', [c[0] for c in CARDS])
