# Timeline of MTG's full MoveMint video v2 (edited times): the hook, the chapter titles, the 14 graphics and their cues, captions.
# QA round (30 Nov 2026): cues checked on the source audio (the spelled letters, "developer", "send", the chain payoff), no graphic
# dissolve ever runs across a jump cut (each one is moved so the cut happens under full cover), burn hands straight over to wallet,
# words are joined back into whole amounts ($5,000, 1%), HEY is captioned, and the ordinary word movement is not shown as MOVEMINT.
import json
E = json.load(open('edl.json')); SEGS = E['segs']; SP = E['speed']; T = E['T']
WO = json.load(open('words_out.json'))                  # [out_start, out_end, word, src_start]
# ---- a word lights when Scott says it. Second QA round: the recogniser often put a word's start at the start of the pause before it
# (lit early, over a closed mouth) or after its real onset at a moved edge (lit late). Third QA round: only real speech counts as an
# onset (voiced, or a held s/f/sh: v3/onset.py), never a breath, a lip click or a stop burst; a word is only moved onto an onset that
# lies inside its own span (never onto the next word), and a word whose given start sits on the previous word's tail skips that tail.
import sys as _sys, numpy as np
_sys.path.insert(0, 'v3'); import onset as _ON
_SP, _TT, _ = _ON.activity(_ON.load())
def _i(t): return int(min(len(_TT) - 1, max(0, round((t - _TT[0]) / 0.005))))
def _next_on(i, lim):                                         # first frame of a speech run of at least 2 frames, from i to lim
    for q in range(i, min(lim, len(_SP) - 1)):
        if _SP[q] and _SP[q + 1]: return q
    return None
snapped = [0, 0]
for k, w in enumerate(WO):
    s0, e0 = w[0], w[1]; prev = WO[k - 1] if k else None; nxt = WO[k + 1][0] if k + 1 < len(WO) else 1e9
    i0 = _i(s0); lim = _i(min(s0 + 1.6, nxt + 0.25, max(e0, s0 + 0.12)))
    if _SP[i0]:
        b = i0
        while b > 0 and (_SP[b - 1] or (b > 1 and _SP[b - 2])): b -= 1
        e = i0
        while e < len(_SP) - 1 and (_SP[e + 1] or _SP[min(e + 2, len(_SP) - 1)]): e += 1
        gap = e + 1
        while gap < len(_SP) - 1 and not _SP[gap]: gap += 1
        tail = prev is not None and (_TT[b] <= prev[0] + 0.05 or (_TT[b] < prev[1] - 0.02 and (gap - e - 1) * 0.005 >= 0.1 and _TT[e] - s0 < 0.35 * (e0 - s0)))
        # s0 sits on the previous word's tail: the run holds the previous word's start, or began inside it, holds little of this
        # word's span and a real pause follows (then the word is the next run)
        after = prev is None or _TT[b] >= prev[1] - 0.02               # this run began after the previous word ended
        if tail and _TT[e] < s0 + 0.15:                                # a short tail, then a pause: the word is the next run
            q = _next_on(e + 1, lim)
            if q is not None and _TT[q] - 0.03 > s0 + 0.06:
                w[0] = round(_TT[q] - 0.03, 3); w[1] = round(max(e0, w[0] + 0.1), 3); snapped[0] += 1
        elif not tail and after and _TT[b] < s0 - 0.08 and (prev is None or _TT[b] > prev[0] + 0.06) and s0 - _TT[b] < 0.8:
            w[0] = round(_TT[b] - 0.02, 3); snapped[1] += 1             # the word was already sounding: it starts where its run starts
    else:                                                              # in a pause: the word starts at the next real onset of its own span
        q = _next_on(i0, lim)
        if q is not None and _TT[q] - 0.03 > s0 + 0.06:
            w[0] = round(_TT[q] - 0.03, 3); w[1] = round(max(e0, w[0] + 0.1), 3); snapped[0] += 1
for k in range(1, len(WO)):                                  # never out of order
    if WO[k][0] < WO[k - 1][0] + 0.04: WO[k][0] = round(WO[k - 1][0] + 0.04, 3)
# "stable coins" is one word (the titles and graphics write Stablecoins)
M = []
for w in WO:
    if M and w[2].lower().strip(',.?!') == 'coins' and M[-1][2].lower() == 'stable': M[-1] = [M[-1][0], w[1], 'stablecoins' + w[2][5:], M[-1][3]]
    else: M.append(list(w))
WO = M
CUTS = [s[0] for s in SEGS[1:]]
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
 ('pump',   63.0,  75.4, dict(hype=65.0, pup=65.76, up=67.56, p1=68.27, p2=68.47, p3=68.69, sell=70.02, d1=73.26, d2=73.62, d3=74.08)),
 ('spell', 110.30, 114.0, dict(l=[110.51, 110.65, 110.87, 111.09, 111.43, 112.15, 112.99, 113.25])),   # letter onsets + 0.09 (energy curve)
 ('fees',  146.2, 171.6, dict(buy=149.28, sell=150.14, bs=[151.2, 151.8, 152.28], fee=154.12, gas=155.42, visa=159.3, shop=161.52, vfee=163.16, dev=168.78, keep=170.06)),
 ('comm',  182.5, 200.5, dict(back=187.82, comm=189.1, move=190.94, people=193.76, updown=196.94, always=199.3)),
 ('tick',  214.6, 221.2, dict(t=[215.42, 216.4, 217.3, 218.73, 219.98], all=221.06)),
 ('assets',234.4, 243.1, dict(a=[236.12, 236.86, 237.84, 238.64, 240.76, 241.92])),
 ('drops', 256.5, 280.5, dict(daily=258.94, prorata=259.42, five=263.62, ex=266.28, ex2=267.2, roughly=268.9, more=277.46)),
 ('burn',  342.3, 359.6, dict(send=347.82, pct=350.29, wk=351.38, guar=352.64, great=356.2, burned=358.24)),
 ('wallet',360.2, 374.6, dict(nowhere=360.98, own=365.46, w=[366.9, 367.98, 368.82], control=372.98, only=373.74)),
 ('updown',396.6, 404.4, dict(down=396.92, buysell=398.84, sweep=400.44, drop=402.04)),
 ('sell',  457.0, 470.5, dict(a=[460.71, 462.44, 463.32, 464.2], sell=467.88, yours=468.52)),
 ('chain', 485.8, 514.4, dict(every=486.66, ledger=487.82, tg=490.86, sol=493.24, made=499.22, whole=501.94, who=503.7, sellg=508.94, trans=509.35)),
 ('start', 517.2, 536.1, dict(decide=519.18, wallet=523.56, friend=525.26, walk=534.22)),
 ('tell',  630.1, 641.3, dict(n=[630.60, 631.32, 632.12, 633.94], move=636.5)),
]
def mp(v): return [o(x) for x in v] if isinstance(v, list) else o(v)
GR = [dict(id=g, t0=round(o(a) - 0.08, 3), t1=round(o(b) + 0.05, 3), c={k: mp(v) for k, v in cu.items()}) for g, a, b, cu in G]
# ---- dissolves never run across a jump cut. Full cover starts at t0+0.26 and ends at t1-0.20 (comp.py: TIN 0.48, TOUT 0.42, lead 0.22).
log = []
for i, g in enumerate(GR):
    nxt = GR[i + 1] if i + 1 < len(GR) else None
    if nxt and nxt['t0'] - g['t1'] < 1.5:                       # two graphics close together: hand one straight to the other
        new = round(nxt['t0'] + 0.26 + 0.2 + 0.03, 3); log.append(f"  {g['id']} t1 {g['t1']} -> {new} (hands over to {nxt['id']})"); g['t1'] = new; g['to'] = nxt['id']
for _ in range(3):
    for g in GR:
        bad = [c for c in CUTS if g['t0'] - 0.22 - 0.25 <= c <= g['t0'] + 0.26 + 0.03 and abs(c - (g['t0'] - 0.22)) > 0.004]
        if bad:
            c = bad[-1]; new = round(c - 0.26 - 0.05, 3)
            if g['t0'] - new > 0.65: new = round(max(bad) + 0.22, 3)   # else the dissolve starts on the cut frame
            if abs(new - g['t0']) > 1e-3: log.append(f"  {g['id']} t0 {g['t0']} -> {new} (cut at {c:.3f})"); g['t0'] = new
        if g.get('to'): continue
        bad = [c for c in CUTS if g['t1'] - 0.2 - 0.03 <= c <= g['t1'] + 0.22 + 0.3]
        if bad:
            c = bad[-1]; new = round(c + 0.2 + 0.05, 3)
            if new - g['t1'] > 0.7: new = round(min(bad) - 0.22 - 0.3, 3)
            if abs(new - g['t1']) > 1e-3: log.append(f"  {g['id']} t1 {g['t1']} -> {new} (cut at {c:.3f})"); g['t1'] = new
for g in GR:
    for c in CUTS:
            assert not (g['t0'] - 0.215 < c < g['t0'] + 0.26) and (g.get('to') or not (g['t1'] - 0.2 < c < g['t1'] + 0.22 + 0.25)), (g['id'], c)
# ---- chapter titles (source time, title)
TT = [(1.2, {'l1': 'MoveMint', 'l2': 'Explained Simply', 'e': '🎓'}),
      (54.4, {'l1': 'Why Most Tokens', 'l2': 'Crash And Burn', 'e': '📉'}),
      (93.7, {'l1': 'How He Found', 'l2': 'MoveMint', 'e': '🔎'}),
      (131.7, {'l1': 'Why Is It', 'l2': 'Different?', 'e': '💡'}),
      (140.8, {'l1': "Why It's Called", 'l2': 'MoveMint', 'e': '🏃'}),
      (146.2, {'l1': 'Every Trade', 'l2': 'Pays A Fee', 'e': '💳'}),
      (164.1, {'l1': 'Usually The Developer', 'l2': 'Keeps The Fees', 'e': '🏦'}),
      (182.5, {'l1': 'MoveMint Gives Them', 'l2': 'Back To Holders', 'e': '🤝'}),
      (201.1, {'l1': 'Fees Buy', 'l2': 'Tokenized Stocks', 'e': '📈'}),
      (234.4, {'l1': 'Stocks, Gold, Silver', 'l2': 'And Stablecoins', 'e': '🪙'}),
      (250.7, {'l1': 'Dropped Daily', 'l2': 'Into Your Wallet', 'e': '🪂'}),
      (262.4, {'l1': 'Hold More,', 'l2': 'Receive More', 'e': '📊'}),
      (310.7, {'l1': 'Why People', 'l2': 'Hold It', 'e': '💎'}),
      (342.3, {'l1': 'Tired Of', 'l2': 'Getting Burned?', 'e': '🔥'}),
      (360.2, {'l1': 'Your Tokens Stay', 'l2': 'In Your Wallet', 'e': '🔐'}),
      (375.0, {'l1': 'Start With What', 'l2': 'Feels Comfortable', 'e': '🙂'}),
      (396.6, {'l1': 'Price Up Or Down?', 'l2': 'Trading Makes Fees', 'e': '↕️'}),
      (418.6, {'l1': 'You Hold', 'l2': 'Your Assets', 'e': '🔑'}),
      (451.4, {'l1': 'Sell Any Time,', 'l2': "They're Yours", 'e': '✅'}),
      (476.6, {'l1': 'Everything Is', 'l2': 'On The Blockchain', 'e': '🔍'}),
      (517.2, {'l1': 'How To', 'l2': 'Get Started', 'e': '🚀'}),
      (544.4, {'l1': 'No Promises', 'l2': 'Of Returns', 'e': '⚖️'}),
      (587.7, {'l1': 'Ask The Friend', 'l2': 'Who Shared This', 'e': '💬'}),
      (606.6, {'l1': 'Join The', 'l2': 'Community', 'e': '👥'}),
      (613.9, {'l1': 'Be Part Of', 'l2': 'The Movement', 'e': '✊'}),
      (630.1, {'l1': '10 Tell 10', 'l2': 'Tell 10', 'e': '📣'}),
      (655.8, {'l1': 'Every Video And', 'l2': 'The 4 Simple Steps', 'e': '👇'})]
TITLES = [[max(HOOK_END, o(s)), d] for s, d in TT]
TITLES[0][0] = HOOK_END
for tt in TITLES:                                         # a chapter that opens on a graphic: its title changes as the graphic comes in
    for g in GR:
        if 0.1 < tt[0] - g['t0'] < 0.8: log.append(f"  title {tt[1]['l1']} {tt[0]} -> {round(g['t0'] + 0.1, 3)} (with {g['id']})"); tt[0] = round(g['t0'] + 0.1, 3)
# ---- captions: 1 to 3 words per chunk, a new chunk at sentence ends and long gaps
FIX = {'MVMT': 'MOVEMINT'}
KEY = {'MOVEMINT', 'FEE', 'FEES', 'GAS', 'TOKENIZED', 'STOCK', 'STOCKS', 'GOLD', 'SILVER', 'BONDS', 'DAILY', 'WALLET', 'BURNED', 'GUARANTEED',
       'CONTROL', 'ASSETS', 'TRANSPARENCY', 'BLOCKCHAIN', 'HOLD', 'COMMUNITY', 'HYPE', 'PUMP', 'DUMPED', 'CLEVER', 'GUARANTEE',
       'PROMISES', 'COMFORTABLE', 'SELL', 'DROPS', 'DROPPED', 'STABLECOINS', 'NVIDIA', 'COINBASE', 'META', "MCDONALD'S", 'GAMESTOP', 'USDT', 'USDC', 'SOLANA'}
def disp(w, src=None):
    u = w.upper().strip()
    if u.rstrip(',.?!') == 'MOVEMENT': u = ('MOVEMINT' if w.strip()[0] == 'M' else 'MOVEMENT') + u[8:]   # Scott's "Movement" (the token) vs "movement"
    if src is not None and abs(src - 190.94) < 0.05: u = 'MOVEMENT,'                                     # "to create a movement, a global ... movement"
    if src is not None and abs(src - 176.88) < 0.05: u = 'MOVEMENT,'                                     # "we had the movement, right? It's being sold..."
    if u.startswith('-'): u = u[1:]
    core = u.rstrip(',.?!'); punct = u[len(core):]
    core = FIX.get(core, core)
    return core + ('?' if '?' in punct else '')
SP_W = [g for g in GR if g['id'] == 'spell'][0]
# whole amounts: whisper writes 5,000 as "5" ",000" and 1% as "1" "%": join them back into one word (first part's start, last part's end)
M = []
for w in WO:
    if M and (w[2].startswith((',', '%')) or w[2].lstrip('-').startswith('%')) and M[-1][2][-1:].isdigit():
        M[-1] = [M[-1][0], w[1], M[-1][2] + w[2].lstrip('-'), M[-1][3]]
    else: M.append(list(w))
WO = M
chunks, cur = [], []
for i, w in enumerate(WO):
    if w[0] < 0.2: continue
    if SP_W['t0'] - 0.3 <= w[0] <= SP_W['t1'] and len(disp(w[2]).strip('?')) == 1: continue   # the spelled letters: the graphic spells them
    cur.append(w)
    end_sent = w[2].rstrip().endswith(('.', '?', '!', ','))      # third QA round: a line breaks at every comma (a lone word is merged later)
    gap = (WO[i + 1][0] - w[1]) if i + 1 < len(WO) else 9
    amount_next = i + 1 < len(WO) and WO[i + 1][2].lstrip('$')[:1].isdigit() and len(cur) == 3     # "AND I'VE GOT 1,000" stays one line
    if (len(cur) >= 3 and not amount_next) or len(cur) >= 4 or end_sent or gap > 0.35:
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
CAP = []
for k, c in enumerate(chunks):
    nxt = chunks[k + 1][0][0] if k + 1 < len(chunks) else T
    PLAIN = {454.04}                                          # "you need money for gas" (fuel for a car): a plain word, not the key term
    CAP.append(dict(t0=c[0][0], t1=round(min(nxt, c[-1][1] + 0.45), 3), w=[[x[0], x[1], disp(x[2], x[3]), disp(x[2], x[3]).rstrip('?') in KEY and not any(abs(x[3] - p) < 0.05 for p in PLAIN), 2 if x[2].rstrip().endswith(('.', '?', '!')) else (1 if x[2].rstrip().endswith(',') else 0)] for x in c]))
json.dump(dict(T=T, hookEnd=HOOK_END, gr=GR, titles=TITLES, cap=CAP, cuts=CUTS), open('tl.json', 'w'), ensure_ascii=False)
for p in ('cut/tl.js', 'v2/g/tl.js'): open(p, 'w').write('window.TL=' + json.dumps(dict(T=T, gr=GR), ensure_ascii=False) + ';\n')
print('\n'.join(log))
print('snapped early', snapped[0], 'late', snapped[1]); print('T', T, 'graphics', len(GR), 'total', round(sum(g['t1'] - g['t0'] for g in GR), 1), 's; titles', len(TITLES), '; caption chunks', len(CAP))
for g in GR: print(f"  {g['id']:7s} {g['t0']:7.2f} {g['t1']:7.2f} {g['t1'] - g['t0']:5.1f}s")
