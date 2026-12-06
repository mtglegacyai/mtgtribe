# Zola video 2, "3 Ways MoveMint Rewards You" (MTG, 4 Dec 2026): her word timings -> stage/timeline.js and mixcues.json.
# One single HeyGen take (precision lip sync patched onto the sharp take): no splices, no held frames.
import json, os, sys
W = os.path.dirname(os.path.abspath(__file__))
words = json.load(open(os.path.join(W, 'words.json')))
OFF = float(os.environ.get('VO_OFF', '0.023'))   # HeyGen places the voice 23 ms in; vo.wav carries the same pad
words = [[w[0], w[1] + OFF, w[2] + OFF] for w in words]
AVN = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
def at(i): return words[i][1]
def end(i): return words[i][2]
def find(w, after=0.0):
    for i, x in enumerate(words):
        if x[1] >= after - 1e-6 and x[0].lower().strip(".,?!:'") == w.lower(): return i
    raise KeyError(w)
assert words[0][0] == 'MoveMint' and words[160][0].startswith('MTG') and words[164][0].startswith('mint'), 'word list changed'
KEY = {'mint', 'movemint', 'three', 'fee', 'fees', 'yours', 'sol', 'stocks', 'share', 'link', 'points', 'approved', 'gold', 'silver',
       'cash', 'treasures', 'world', 'step-by-step', 'hold', '10%', '30%', '20%'}
EM = {'stocks': '📈', 'link': '🔗', 'treasures': '💎', 'points': '✨', 'approved': '✅', 'wallets': 'wallet', 'share': '📊', 'play': '👟',
      'yours': '🙌', 'fee': '💸', 'make': '♻️', 'collect': '🤝', 'video': '🎬'}
NUM = {'ten': '10', 'thirty': '30', 'twenty': '20'}
# caption groups by word index; the badges, the 10 SOL example, the bonus card and the address carry their own words
groups = [(0, 2), (3, 5), (6, 8), (13, 15), (16, 19), (20, 22), (23, 28), (29, 30), (31, 34), (35, 37), (38, 39), (40, 43), (44, 47),
          (48, 52), (53, 57), (58, 60), (61, 63), (64, 70), (71, 76), (77, 78), (79, 82), (83, 87), (107, 110),
          (118, 121), (122, 125), (126, 127), (128, 131), (132, 135), (136, 138), (139, 144), (145, 147), (148, 150), (155, 157)]
caps = []
for gi, (a, b) in enumerate(groups):
    nxt = words[groups[gi + 1][0]][1] if gi + 1 < len(groups) else end(b) + 0.6
    t1 = min(nxt, end(b) + 0.7)
    ws = []; i = a
    while i <= b:
        raw = words[i][0]; key = raw.lower().strip(".,?!:"); shown = raw.strip('.,?!'); bb = words[i][2]; last = i
        if key in NUM and i + 1 <= b and words[i + 1][0].lower().strip('.,') == 'percent':
            shown = NUM[key] + '%'; key = shown; bb = words[i + 1][2]; last = i + 1
        ws.append(dict(w=shown, a=words[i][1], b=bb, k=key in KEY, em=EM.get(key, '') if last == b else ''))
        i = last + 1
    caps.append(dict(t0=words[a][1] - 0.05, t1=t1, w=ws))
END_VO = words[-1][2]
iSee = 165
C = dict(
    hookOut=at(9) - 0.3,
    tri0=at(9) - 0.08, tri=[at(9), at(10), at(12)], tri1=at(13) - 0.15,
    # way 1: hold
    w1a0=at(13) - 0.05, trade=at(16), fee=at(22), feeEnd=at(29) - 0.2, part=at(24), items=[at(29), at(31), at(32), at(34)],
    drop=at(35), w1a1=at(40) - 0.15,
    w1b0=at(40) - 0.1, grow=at(41), bigger=at(45), sharelbl=at(47), w1b1=at(48) - 0.15,
    # way 2: share
    w2a0=at(48) - 0.05, typ=at(51), plane=at(53), buys=at(56), w2a1=at(64) - 0.15,
    w2b0=at(64) - 0.1, cut=at(68), yours30=at(72), sol=at(80), mint=at(82), every=at(84), w2b1=at(88) - 0.15,
    w2c0=at(88) - 0.1, ex=[at(93), at(98), at(101)], exY=at(106), w2c1=at(107) - 0.15,
    bo0=at(107) - 0.1, boCnt=at(112), boSub=at(116), bo1=at(118) - 0.15,
    # way 3: move
    w3a0=at(118) - 0.05, walk0=at(122), gem=at(127), pts=at(130), walk1=end(131) + 0.4, w3a1=at(132) - 0.15,
    w3b0=at(132) - 0.1, arrow=at(134), coin=at(136), stamp=at(137), w3b1=at(139) - 0.15,
    w3c0=at(139) - 0.1, pct=at(143), flow=at(145), w3c1=at(151) - 0.15,
    # recap, call to action, end
    rc0=at(151) - 0.1, rc=[at(151), at(152), at(154)], rc1=at(155) - 0.15,
    cta=at(155) - 0.1, spell=[at(160), at(160) + 0.42, at(161), at(163)], spellEnd=end(164) + 0.25,
    end=at(iSee) - 0.12, tap=end(164) + 0.02)
C['bursts'] = [C['exY'], C['gem']]
T = round(END_VO + 2.6, 3)
def st(t0, t1, small, big): return dict(t0=t0, t1=t1, html=(f'<div class="sm">{small}</div>' if small else '') + f'<div class="bg">{big}</div>')
titles = [
    st(at(9) - 0.1, at(13) - 0.15, 'MoveMint rewards you', 'In <span class="gold">3</span> Ways<span class="e">🎁</span>'),
    st(at(13) - 0.1, at(40) - 0.15, 'Way 1', 'Hold <span class="gold">MINT</span><span class="e">🪙</span>'),
    st(at(40) - 0.1, at(48) - 0.15, 'Hold more', 'Bigger <span class="gold">Share</span><span class="e">📊</span>'),
    st(at(48) - 0.1, at(64) - 0.15, 'Way 2', 'Share Your <span class="gold">Link</span><span class="e">🔗</span>'),
    st(at(64) - 0.1, at(88) - 0.15, 'On every buy', '<span class="gold">30%</span> Of The Fee<span class="e">💸</span>'),
    st(at(88) - 0.1, at(107) - 0.15, "Example from MoveMint's video", 'A <span class="gold">10 SOL</span> Buy<span class="e">🧮</span>'),
    st(at(107) - 0.1, at(118) - 0.15, 'Your friend gets', 'A <span class="gold">Bonus</span> Too<span class="e">🎁</span>'),
    st(at(118) - 0.1, at(132) - 0.15, 'Way 3', 'Walk &amp; <span class="gold">Play</span><span class="e">👟</span>'),
    st(at(132) - 0.1, at(139) - 0.15, 'Mint Points', 'Into <span class="gold">MINT</span><span class="e">🪙</span>'),
    st(at(139) - 0.1, at(151) - 0.15, 'Plus 10% of the points', 'Your Friends Earn<span class="e">🤝</span>'),
    st(at(151) - 0.1, at(155) - 0.15, 'Three ways', 'Hold, Share, <span class="gold">Move</span>'),
    st(at(155) - 0.1, C['end'] - 0.05, 'Every step by step video', 'Free, Right Here<span class="e">👇</span>'),
]
punch = [[0, 1.0], [at(9) - 0.1, 1.04], [at(13) - 0.1, 1.0], [at(40) - 0.1, 1.05], [at(48) - 0.1, 1.0], [at(88) - 0.1, 1.05],
         [at(107) - 0.1, 1.0], [at(118) - 0.1, 1.05], [at(139) - 0.1, 1.0], [at(151) - 0.1, 1.04], [at(155) - 0.1, 1.0]]
TLd = dict(fps=25, T=T, avN=AVN, cue=C, caps=caps, titles=titles, punch=punch)
open(os.path.join(W, 'stage', 'timeline.js'), 'w').write('window.TL=' + json.dumps(TLd, ensure_ascii=False) + ';')
feeDrops = [C['fee'] + 0.05 + 0.42 * k for k in range(int((C['feeEnd'] - C['fee']) / 0.42) + 1)]
sfx = dict(whoosh=[C['w1a0'], C['w1b0'], C['w2a0'], C['w2b0'], C['w2c0'], C['w3a0'], C['w3b0'], C['w3c0'], C['rc0'], C['cta'], C['end'], C['drop'], C['plane'], C['cut']],
           pop=C['tri'] + C['items'] + [C['buys'], C['yours30'], C['sol'], C['mint'], C['every']] + C['ex'] + [C['boCnt'], C['gem'], C['coin'], C['stamp'], C['pct']] + C['rc'],
           tick=feeDrops[:6] + [C['pts'] + 0.4 * k for k in range(4)] + [C['typ'] + 0.1 * k for k in range(5)],
           click=[C['tap']])
def clear(t):   # no sound on the first 150 ms of a key word (sounds on the address hid its consonants in video 1)
    for w in words:
        if w[1] - 0.12 <= t <= w[1] + 0.15 and w[0].strip(".,?!:").lower() in ('movemint', 'mint', 'mtg-tribe', 'dot', 'com', 'slash', 'sol', 'ten', 'thirty', 'zero', 'one', 'twenty', 'three'): return False
    return True
sfx = {k: [t for t in v if clear(t)] for k, v in sfx.items()}
json.dump(dict(T=T, end_vo=END_VO, sfx=sfx, spell=C['spell']), open(os.path.join(W, 'mixcues.json'), 'w'), indent=1)
print('T', T, 'caps', len(caps), 'end_vo', round(END_VO, 2), {k: len(v) for k, v in sfx.items()})
