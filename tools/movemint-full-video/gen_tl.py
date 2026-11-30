# Timeline of MTG's full MoveMint video (edited times): the hook, the chapter titles, the 14 graphics and their cues, captions.
import json
E = json.load(open('edl.json')); SEGS = E['segs']; SP = E['speed']; T = E['T']
WO = json.load(open('words_out.json'))                  # [out_start, out_end, word, src_start]
def o(s):                                                 # source second -> edited second (the nearest kept moment)
    best = None
    for o0, a, b, k in SEGS:
        if a - 1e-6 <= s <= b + 1e-6: return round(o0 + (s - a) / SP, 3)
        d = min(abs(s - a), abs(s - b))
        if best is None or d < best[0]: best = (d, o0 + ((s if s > a else a) - a) / SP if s <= b else o0 + (b - a) / SP)
    return round(best[1], 3)
HOOK_END = 2.6
# ---- graphics: id, source start, source end, cues (source seconds)
G = [
 ('pump',   63.0,  75.4, dict(hype=65.0, pup=65.76, up=67.56, p1=68.26, p2=68.58, p3=68.98, sell=70.02, d1=73.26, d2=73.62, d3=74.08)),
 ('spell', 110.30, 113.5, dict(l=[110.54, 110.6, 110.72, 110.9, 111.22, 111.54, 112.44, 113.12])),
 ('fees',  146.2, 171.6, dict(buy=149.28, sell=150.14, bs=[151.2, 151.8, 152.28], fee=154.12, gas=155.42, visa=159.3, shop=161.52, vfee=163.16, dev=166.7, keep=170.06)),
 ('comm',  182.5, 200.5, dict(back=187.82, comm=189.1, move=190.94, people=193.76, updown=196.94, always=199.3)),
 ('tick',  214.6, 221.2, dict(t=[215.42, 216.4, 217.3, 218.54, 219.98], all=221.06)),
 ('assets',234.4, 243.1, dict(a=[236.12, 236.86, 237.84, 238.64, 240.76, 241.92])),
 ('drops', 256.5, 280.5, dict(daily=258.94, prorata=259.42, five=263.62, ex=266.28, ex2=267.2, roughly=268.9, more=277.46)),
 ('burn',  342.3, 359.6, dict(send=347.3, pct=350.06, wk=351.38, guar=352.64, great=356.2, burned=358.24)),
 ('wallet',360.2, 374.6, dict(nowhere=360.98, own=365.46, w=[366.9, 367.98, 368.82], control=371.7, only=373.74)),
 ('updown',396.6, 404.4, dict(down=396.92, buysell=398.84, sweep=400.44, drop=401.8)),
 ('sell',  457.0, 470.5, dict(a=[460.38, 462.44, 463.32, 464.2], sell=467.88, yours=468.52)),
 ('chain', 485.8, 510.6, dict(every=486.66, ledger=487.82, tg=490.86, sol=493.24, made=499.22, whole=501.94, who=503.7, sellg=508.94, trans=510.38)),
 ('start', 517.2, 536.1, dict(decide=519.18, wallet=523.56, friend=525.26, walk=534.22)),
 ('tell',  630.1, 641.3, dict(n=[630.4, 631.32, 632.12, 633.74], move=636.5)),
]
def mp(v): return [o(x) for x in v] if isinstance(v, list) else o(v)
GR = [dict(id=g, t0=round(o(a) - 0.08, 3), t1=round(o(b) + 0.05, 3), c={k: mp(v) for k, v in cu.items()}) for g, a, b, cu in G]
# ---- chapter titles (source time, title)
TT = [(1.2, {'l1': 'MoveMint', 'l2': 'Explained Simply', 'e': '🎓'}),
      (54.4, {'l1': 'Why Most Tokens', 'l2': 'Crash And Burn', 'e': '📉'}),
      (93.7, {'l1': 'How He Found', 'l2': 'MoveMint', 'e': '🔎'}),
      (131.7, {'l1': 'Why Is It', 'l2': 'Different?', 'e': '💡'}),
      (140.8, {'l1': "Why It's Called", 'l2': 'MoveMint', 'e': '✊'}),
      (146.2, {'l1': 'Every Trade', 'l2': 'Pays A Fee', 'e': '💳'}),
      (164.1, {'l1': 'Usually The Developer', 'l2': 'Keeps The Fees', 'e': '🏦'}),
      (182.5, {'l1': 'MoveMint Gives Them', 'l2': 'Back To Holders', 'e': '🤝'}),
      (201.1, {'l1': 'Fees Buy', 'l2': 'Tokenized Stocks', 'e': '📈'}),
      (234.4, {'l1': 'Stocks, Gold, Silver', 'l2': 'And Stablecoins', 'e': '🪙'}),
      (250.7, {'l1': 'Dropped Daily', 'l2': 'Into Your Wallet', 'e': '🪂'}),
      (262.4, {'l1': 'Hold More,', 'l2': 'Receive More', 'e': '📊'}),
      (310.7, {'l1': 'Why People', 'l2': 'Hold It', 'e': '💎'}),
      (342.3, {'l1': 'No More', 'l2': 'Getting Burned', 'e': '🔥'}),
      (360.2, {'l1': 'Your Money Stays', 'l2': 'In Your Wallet', 'e': '🔐'}),
      (375.0, {'l1': 'Start With What', 'l2': 'Feels Comfortable', 'e': '🙂'}),
      (396.6, {'l1': 'Price Up Or Down?', 'l2': 'Trading Makes Fees', 'e': '↕️'}),
      (418.6, {'l1': 'You Hold', 'l2': 'Your Assets', 'e': '🔑'}),
      (451.4, {'l1': 'Sell Any Time,', 'l2': "They're Yours", 'e': '✅'}),
      (476.6, {'l1': 'Everything Is', 'l2': 'On The Blockchain', 'e': '🔍'}),
      (517.2, {'l1': 'How To', 'l2': 'Get Started', 'e': '🚀'}),
      (544.4, {'l1': 'No Promises', 'l2': 'Of Returns', 'e': '🤝'}),
      (587.7, {'l1': 'Ask The Friend', 'l2': 'Who Shared This', 'e': '💬'}),
      (606.6, {'l1': 'Join The', 'l2': 'Community', 'e': '💬'}),
      (613.9, {'l1': 'Be Part Of', 'l2': 'The Movement', 'e': '✊'}),
      (630.1, {'l1': '10 Tell 10', 'l2': 'Tell 10', 'e': '📣'}),
      (655.8, {'l1': 'Every Video And', 'l2': 'The 4 Simple Steps', 'e': '👇'})]
TITLES = [[max(HOOK_END, o(s)), d] for s, d in TT]
TITLES[0][0] = HOOK_END
# ---- captions: 1 to 3 words per chunk, a new chunk at sentence ends and long gaps
FIX = {'MVMT': 'MOVEMINT', 'MVMT.': 'MOVEMINT', 'MVMT,': 'MOVEMINT', 'MOVEMENT': 'MOVEMINT'}
KEY = {'MOVEMINT', 'FEE', 'FEES', 'GAS', 'TOKENIZED', 'STOCK', 'STOCKS', 'GOLD', 'SILVER', 'BONDS', 'DAILY', 'WALLET', 'BURNED', 'GUARANTEED',
       'CONTROL', 'ASSETS', 'TRANSPARENCY', 'BLOCKCHAIN', 'HOLD', 'MOVEMENT', 'COMMUNITY', 'HYPE', 'PUMP', 'DUMPED', 'CLEVER', 'GUARANTEE',
       'PROMISES', 'COMFORTABLE', 'SELL', 'DROPS', 'DROPPED', 'NVIDIA', 'COINBASE', 'META', "MCDONALD'S", 'GAMESTOP', 'USDT', 'USDC', 'SOLANA'}
def disp(w):
    u = w.upper().strip()
    if u.startswith('-'): u = u[1:]
    core = u.rstrip(',.?!'); punct = u[len(core):]
    core = FIX.get(core, core)
    return core + ('?' if '?' in punct else '')
SP_W = [g for g in GR if g['id'] == 'spell'][0]
chunks, cur = [], []
for i, w in enumerate(WO):
    if w[0] < 0.3: continue
    if SP_W['t0'] - 0.3 <= w[0] <= SP_W['t1'] and len(disp(w[2]).strip('?')) == 1: continue   # the spelled letters: the graphic spells them
    cur.append(w)
    end_sent = w[2].rstrip().endswith(('.', '?', '!', ','))
    gap = (WO[i + 1][0] - w[1]) if i + 1 < len(WO) else 9
    if len(cur) >= 3 or end_sent or gap > 0.35:
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
CAP = []
for k, c in enumerate(chunks):
    nxt = chunks[k + 1][0][0] if k + 1 < len(chunks) else T
    CAP.append(dict(t0=c[0][0], t1=round(min(nxt, c[-1][1] + 0.45), 3), w=[[x[0], x[1], disp(x[2]), disp(x[2]).rstrip('?') in KEY] for x in c]))
json.dump(dict(T=T, hookEnd=HOOK_END, gr=GR, titles=TITLES, cap=CAP), open('tl.json', 'w'), ensure_ascii=False)
open('cut/tl.js', 'w').write('window.TL=' + json.dumps(dict(T=T, gr=GR), ensure_ascii=False) + ';\n')
print('T', T, 'graphics', len(GR), 'total', round(sum(g['t1'] - g['t0'] for g in GR), 1), 's; titles', len(TITLES), '; caption chunks', len(CAP))
for g in GR: print(f"  {g['id']:7s} {g['t0']:7.2f} {g['t1']:7.2f} {g['t1'] - g['t0']:5.1f}s")
