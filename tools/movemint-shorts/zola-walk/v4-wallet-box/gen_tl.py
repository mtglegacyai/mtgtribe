# Video 4, "What Actually Lands In Your Wallet?" (MTG, 5 Dec 2026; arms swing, no gestures): his word timings -> stage/timeline.js and mixcues.json.
# One single HeyGen take (precision lip sync patched onto the sharp take): no splices, no held frames.
# words.json is HeyGen's word list shifted onto the audio with Whisper (fixwords.py).
import json, os, sys
W = os.path.dirname(os.path.abspath(__file__))
words = json.load(open(os.path.join(W, 'words.json')))
OFF = float(os.environ.get('VO_OFF', '0.023'))   # HeyGen places the voice 23 ms in; vo.wav carries the same pad
words = [[w[0], w[1] + OFF, w[2] + OFF] for w in words]
AVN = int(sys.argv[1]) if len(sys.argv) > 1 else 1150
def at(i): return words[i][1]
def end(i): return words[i][2]
assert len(words) == 130 and words[10][0] == 'Picture' and words[25][0] == 'Apple' and words[124][0] == 'MTG' and words[129][0] == 'mint', 'word list changed'
KEY = {'mint', 'wallet', 'box', 'round', 'shares', 'gold', 'silver', 'copper', 'dollars', 'bills', 'kind', 'claim', 'price', 'broker',
       'yours', 'sell', 'pick', 'trading'}
EM = {9: 'wallet', 13: '📦', 24: '📈', 30: '🍔', 35: '🥈', 40: '🟠', 43: '💵', 49: '🏛️', 54: '📦', 59: 'wallet', 62: '✔️', 72: '📈',
      81: '🏦', 91: '🔑', 98: '📦', 103: '❓', 109: '📊', 120: '🎬'}
DISP = {28: 'Coca-Cola'}           # "Coca" "Cola" read as one word on screen
SKIP = {29}
groups = [(0, 3), (4, 6), (7, 9), (10, 13), (14, 17), (18, 19), (20, 21), (22, 24), (25, 26), (27, 29), (30, 30), (31, 32), (33, 35),
          (36, 38), (39, 40), (41, 43), (44, 46), (47, 49), (50, 51), (52, 54), (55, 56), (57, 59), (60, 62), (63, 65), (66, 68),
          (69, 72), (73, 76), (77, 78), (79, 81), (82, 84), (85, 88), (89, 91), (92, 94), (95, 98), (99, 101), (102, 103), (104, 106),
          (107, 109), (110, 113), (114, 117), (118, 120), (121, 123)]
caps = []
for gi, (a, b) in enumerate(groups):
    nxt = words[groups[gi + 1][0]][1] if gi + 1 < len(groups) else end(b) + 0.6
    t1 = min(nxt, end(b) + 0.7)
    ws = []
    for i in range(a, b + 1):
        if i in SKIP: continue
        raw = DISP.get(i, words[i][0]); key = words[i][0].lower().strip(".,?!:'")
        last = b if b not in SKIP else b - 1
        ws.append(dict(w=raw.strip('.,?!:'), a=words[i][1], b=end(i + 1) if i in DISP else words[i][2], k=key in KEY,
                       em=EM.get(i, EM.get(b, '')) if i == last else ''))
    caps.append(dict(t0=words[a][1] - 0.05, t1=t1, w=ws))
END_VO = words[-1][2]
C = dict(
    hookOut=at(10) - 0.3,
    # the rounds panel: the delivery box, then round 1 (shares), round 2 (metals), round 3 (dollars, T-bills)
    sR0=at(10) - 0.1, box=at(13) - 0.25, arrives=at(15), every=at(16),
    r=[at(18), at(31), at(41)],                                    # each round's stamp
    drop=[at(13) - 0.25, at(31) - 0.05, at(41) - 0.05],            # each round's box lands
    open=[at(21) - 0.1, at(33) - 0.05, at(42) - 0.1],              # its lid opens
    items=[[at(25), at(26), at(27), at(28), at(30)], [at(34), at(35), at(38)], [at(42) + 0.1, at(46)]],
    sR1=at(50) - 0.15,
    # E: one kind per round, straight into your own wallet, nothing to claim
    sE0=at(50) - 0.1, kind=at(54), straight=at(55), own=at(59), claim=at(60), sE1=at(63) - 0.15,
    # F: a tokenized stock follows the price of the real shares; not broker shares; yours to keep or sell
    sF0=at(63) - 0.1, follows=at(66), real=at(71), notb=at(74), yours=at(84), sell=at(88), sF1=at(92) - 0.15,
    # G: the one difference: you don't pick what comes, how much depends on trading
    sG0=at(92) - 0.1, diff=at(94), pick=at(101), how=at(105), dep=at(107), sG1=at(110) - 0.15,
    # call to action, end
    cta=at(110) - 0.1, spell=[at(124), at(125), at(126), at(128)], spellEnd=end(129) + 0.25,
    end=end(129) + 0.35, tap=end(129) + 0.02)
C['bursts'] = [C['claim'], C['yours']]
for c in caps:   # the pill flies up through the caption band at the call to action
    if c['t0'] < C['cta'] < c['t1']: c['t1'] = C['cta']
    elif C['cta'] <= c['t0'] < C['cta'] + 0.35: c['t0'] = C['cta'] + 0.35
T = round(END_VO + 2.6, 3)
def st(t0, t1, small, big): return dict(t0=t0, t1=t1, html=(f'<div class="sm">{small}</div>' if small else '') + f'<div class="bg">{big}</div>')
WL = '<img class="ewl" src="wallet.svg" alt="">'
titles = [
    st(C['sR0'], C['r'][0] - 0.15, 'Picture a', 'Delivery <span class="gold">Box</span><span class="e">📦</span>'),
    st(C['r'][0] - 0.1, C['r'][1] - 0.15, 'One round', 'Company <span class="gold">Shares</span><span class="e">📈</span>'),
    st(C['r'][1] - 0.1, C['r'][2] - 0.15, 'Another round', '<span class="gold">Gold</span>, Silver, Copper'),
    st(C['r'][2] - 0.1, at(44) - 0.15, 'Or', 'Digital <span class="gold">Dollars</span><span class="e">💵</span>'),
    st(at(44) - 0.1, C['sR1'], 'And even', 'US <span class="gold">T-Bills</span><span class="e">🏛️</span>'),
    st(C['sE0'], at(55) - 0.15, 'Each round brings', 'One <span class="gold">Kind</span><span class="e">📦</span>'),
    st(at(55) - 0.1, C['sE1'], 'Straight into', 'Your <span class="gold">Wallet</span>' + WL),
    st(C['sF0'], at(73) - 0.15, 'A tokenized stock', 'Follows The <span class="gold">Price</span><span class="e">📈</span>'),
    st(at(73) - 0.1, at(82) - 0.15, 'Not the same as', 'Shares At A <span class="gold">Broker</span>'),
    st(at(82) - 0.1, C['sF1'], 'But it is', '<span class="gold">Yours</span> To Keep<span class="e">🔑</span>'),
    st(C['sG0'], at(99) - 0.15, 'The one difference', 'From A Real <span class="gold">Delivery</span>'),
    st(at(99) - 0.1, C['sG1'], 'You don\'t pick', 'What <span class="gold">Comes</span><span class="e">❓</span>'),
    st(C['cta'], C['end'] - 0.05, 'Every step by step video', 'Free, Right Here<span class="e">👇</span>'),
]
# one continuous take (no edits): a slow 3 % camera drift on each scene change, eased over 1.2 s in the stage, never a punch
pts = [C['sR0'], C['r'][1], C['r'][2], C['sE0'], C['sF0'], C['sG0'], C['cta']]
punch = [[0, 1.0]] + [[round(t, 3), 1.03 if k % 2 == 0 else 1.0] for k, t in enumerate(pts)]
TLd = dict(fps=25, T=T, avN=AVN, cue=C, caps=caps, titles=titles, punch=punch)
open(os.path.join(W, 'stage', 'timeline.js'), 'w').write('window.TL=' + json.dumps(TLd, ensure_ascii=False) + ';')
items = [t for r in C['items'] for t in r]
sfx = dict(whoosh=[C['sR0'], C['sE0'], C['sF0'], C['sG0'], C['cta'], C['end']] + C['drop'][1:],
           pop=C['r'] + [C['box'] + 0.2, C['every']] + C['open'] + items + [C['kind'], C['straight'], C['claim'], C['follows'], C['notb'],
                C['yours'], C['pick'], C['dep']],
           tick=[t + 0.62 for t in items] + [C['follows'] + 0.25 * k for k in range(1, 5)],
           click=[C['tap']])
def clear(t):   # no sound on the first 150 ms of a key word (sounds on the address hid its consonants in video 1)
    for w in words:
        if w[1] - 0.12 <= t <= w[1] + 0.15 and w[0].strip(".,?!:").lower() in ('mint', 'mtg', 'tribe', 'dot', 'com', 'slash', 'wallet', 'box'): return False
    return True
sfx = {k: [t for t in v if clear(t)] for k, v in sfx.items()}
json.dump(dict(T=T, end_vo=END_VO, sfx=sfx, spell=C['spell']), open(os.path.join(W, 'mixcues.json'), 'w'), indent=1)
print('T', T, 'caps', len(caps), 'end_vo', round(END_VO, 2), {k: len(v) for k, v in sfx.items()})
