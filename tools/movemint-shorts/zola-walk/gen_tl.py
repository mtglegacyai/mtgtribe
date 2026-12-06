# Zola walking explainer (MTG, 4 Dec 2026): her word timings -> stage/timeline.js and mixcues.json.
# One single HeyGen take: no splices and no held frames, so her lips stay with her voice.
import json, os, sys
W = os.path.dirname(os.path.abspath(__file__))
words = json.load(open(os.path.join(W, 'words.json')))
OFF = float(os.environ.get('VO_OFF', '0.023'))   # HeyGen placed the voice 23 ms in; vo.wav carries the same pad
words = [[w[0], w[1] + OFF, w[2] + OFF] for w in words]
AVN = int(sys.argv[1]) if len(sys.argv) > 1 else 1241
def at(i): return words[i][1]
def find(w, after=0.0):
    for i, x in enumerate(words):
        if x[1] >= after - 1e-6 and x[0].lower().strip('.,?!') == w.lower(): return i
    raise KeyError(w)
KEY = {'stocks', 'movemint', 'mint', 'solana', 'twenty', 'wallet', 'real', 'keys', 'founder', 'information', 'step-by-step'}
EM = {'stocks': '📈', 'mint': '🪙', 'wallet': 'wallet', 'keys': '🔑', 'shares': '📊', 'trading': '', 'video': '🎬'}
SHOW = {'twenty': '20'}
# caption groups by word index (graphics carry the token list, the checks, the 1ST, the steps, the bonus and the address)
groups = [(0, 2), (3, 4), (5, 7), (8, 9), (10, 13), (14, 15), (16, 17), (18, 22),
          (61, 63), (64, 66), (67, 70), (71, 74), (75, 77), (78, 80),
          (89, 92), (93, 96), (97, 99), (100, 101), (102, 104), (105, 107), (127, 129), (130, 131), (132, 135)]
caps = []
for gi, (a, b) in enumerate(groups):
    nxt = words[groups[gi + 1][0]][1] if gi + 1 < len(groups) else words[b][2] + 0.6
    t1 = min(nxt, words[b][2] + 0.7)
    ws = []
    for i in range(a, b + 1):
        raw = words[i][0]; key = raw.lower().strip('.,?!')
        ws.append(dict(w=SHOW.get(raw, raw.strip('.,?!')), a=words[i][1], b=words[i][2],
                       k=key in KEY, em=EM.get(key, '') if i == b else ''))
    caps.append(dict(t0=words[a][1] - 0.05, t1=t1, w=ws))

iThis = find('meet'); iYou = find('you'); iSol = find('solana'); iAnd = find('and'); iTok = find('tokenized'); iTw = find('twenty')
iApple = find('apple'); iNv = find('nvidia'); iGoo = find('google'); iKo = find('coca'); iMc = find("mcdonald's")
iPlus = find('plus'); iGold = find('gold'); iSil = find('silver'); iDrop = find('drop'); iNoth = find('nothing')
iThey = find('they'); iKeep = find('keep'); iEach = find('each'); iAnd2 = find('and', at(find('shares'))); iFor = find('for')
iFirst = find('first'); iAnd3 = find('and', at(find('stocks', at(iFirst)))); iWal3 = find('wallet', at(iAnd3)); iNot = find('not')
iOnly = find('only'); iReady = find('ready'); iBuy = find('buy'); iIns = find('inside'); iInv = find('invite')
iAnd4 = find('and', at(iInv)); iTw2 = find('twenty', at(iInv)); iAppr = find('approved'); iFor2 = find('for', at(iAppr))
iMtg = find('mtg'); iTri = find('tribe'); iDot = find('dot'); iSl = find('slash'); iMint = find('mint', at(iSl)); iSee = find('see')
END_VO = words[-1][2]
cue = dict(hookOut=at(iThis) - 0.3,
           coin0=at(iYou) - 0.1, sol=at(iSol), coin1=at(iTok) - 0.15,
           pan0=at(iTok) - 0.15, cnt=at(iTw), recv=at(iDrop) + 0.1, pan1=at(iNoth) - 0.1,
           ck1=at(iNoth), ck2=at(iThey), ck3=at(iKeep), ck_out=at(iEach) - 0.15,
           ch0=at(iEach) - 0.15, chDraw=at(iEach) + 0.2, chFoot=at(iAnd2), ch1=at(iFor) - 0.15,
           first=at(iFirst), firstSub=at(iFirst) + 0.55, first1=at(iAnd3) - 0.15,
           lk0=at(iAnd3) - 0.1, lkShut=at(iWal3), lkNot=at(iNot), lkKey=at(iOnly), lk1=at(iReady) - 0.15,
           sp0=at(iReady) - 0.05, sr=[at(iBuy), at(iIns), at(iInv)], sp1=at(iTw2) - 0.2,
           bo0=at(iTw2) - 0.1, boSub=at(iAppr), bo1=at(iFor2) - 0.15,
           cta=at(iFor2) - 0.1, spell=[at(iMtg), at(iTri), at(iDot), at(iSl)], spellEnd=words[iMint][2] + 0.25,
           end=at(iSee) - 0.12, tap=words[iMint][2] + 0.02)
cue['bursts'] = [cue['first'], cue['bo0'] + 0.1]
T = round(END_VO + 2.6, 3)
def st(t0, t1, small, big): return dict(t0=t0, t1=t1, html=(f'<div class="sm">{small}</div>' if small else '') + f'<div class="bg">{big}</div>')
titles = [
    dict(t0=at(iThis) - 0.1, t1=at(iYou) - 0.12, html='<div class="sm">Meet</div><div class="row1"><img src="logo.webp"><div class="bg teal">MoveMint</div></div>'),
    st(at(iYou) - 0.1, at(iTok) - 0.15, 'You hold one coin', '<span class="gold">MINT</span><span class="e">🪙</span>'),
    st(at(iTok) - 0.15, at(iTw) - 0.1, 'Holders receive', 'Tokenized Stocks<span class="e">📈</span>'),
    st(at(iTw) - 0.1, at(iPlus) - 0.1, 'From', '<span class="gold">20+</span> Companies<span class="e">🏢</span>'),
    st(at(iPlus) - 0.1, at(iDrop) - 0.1, 'Plus', '<span class="gold">Gold</span> &amp; Silver<span class="e">✨</span>'),
    st(at(iDrop) - 0.1, at(iNoth) - 0.1, 'Straight into', 'Your Own Wallet<img class="ewl" src="wallet.svg" alt="">'),
    st(at(iNoth) - 0.1, at(iEach) - 0.15, 'Your stocks', 'Your Call<span class="e">🙌</span>'),
    st(at(iEach) - 0.15, at(iFor) - 0.15, 'Tokenized stocks follow', 'The <span class="gold">Real</span> Price<span class="e">📊</span>'),
    st(at(iFor) - 0.1, at(iAnd3) - 0.15, 'For most people', 'It Is A First<span class="e">🎉</span>'),
    st(at(iAnd3) - 0.1, at(iReady) - 0.15, 'Your wallet', 'Your <span class="gold">Keys</span><span class="e">🔐</span>'),
    st(at(iReady) - 0.1, at(iAnd4) - 0.1, 'Ready to start?', 'Here Is How<span class="e">👇</span>'),
    st(at(iAnd4) - 0.1, at(iFor2) - 0.15, 'With an invite', 'Get A <span class="gold">Bonus</span><span class="e">🎁</span>'),
    st(at(iFor2) - 0.1, cue['end'] - 0.05, 'For more information', 'Go To This Site<span class="e">👇</span>'),
]
TK = lambda t, sym, name, sub, bg, fg: dict(t=t, sym=sym, name=name, sub=sub, bg=bg, fg=fg)
tokens = [TK(at(iApple), 'A', 'Apple', 'Tokenized stock', 'linear-gradient(180deg,#f4f6f8,#aeb6bf)', '#111'),
          TK(at(iNv), 'N', 'Nvidia', 'Tokenized stock', 'linear-gradient(180deg,#9be22d,#5b9a00)', '#08140a'),
          TK(at(iGoo), 'G', 'Google', 'Tokenized stock', 'linear-gradient(180deg,#6fa8ff,#2a62d8)', '#fff'),
          TK(at(iKo), 'KO', 'Coca-Cola', 'Tokenized stock', 'linear-gradient(180deg,#ff4a55,#b80f1c)', '#fff'),
          TK(at(iMc), 'M', "McDonald's", 'Tokenized stock', 'linear-gradient(180deg,#ffd84a,#e0a100)', '#7a0d0d'),
          TK(at(iGold), 'Au', 'Gold', 'Tokenized metal', 'linear-gradient(180deg,#fff0b8,#d9a53a)', '#3a2600'),
          TK(at(iSil), 'Ag', 'Silver', 'Tokenized metal', 'linear-gradient(180deg,#ffffff,#9aa6b2)', '#1a2026')]
punch = [[0, 1.0], [at(iThis) - 0.1, 1.05], [at(iTok) - 0.15, 1.0], [at(iNoth) - 0.1, 1.06], [at(iEach) - 0.15, 1.0],
         [at(iFor) - 0.1, 1.04], [at(iAnd3) - 0.1, 1.0], [at(iReady) - 0.1, 1.05], [at(iFor2) - 0.1, 1.0]]
TLd = dict(fps=25, T=T, avN=AVN, cue=cue, caps=caps, titles=titles, tokens=tokens, punch=punch)
open(os.path.join(W, 'stage', 'timeline.js'), 'w').write('window.TL=' + json.dumps(TLd, ensure_ascii=False) + ';')
sfx = dict(whoosh=[cue['pan0'], cue['pan1'], cue['ch0'], cue['ch1'], cue['lk0'], cue['sp0'], cue['cta'], cue['end']],
           pop=[at(iThis), at(iSol), at(iTw)] + [k['t'] for k in tokens] + [cue['ck1'], cue['ck2'], cue['ck3'], cue['first'],
                cue['lkKey']] + cue['sr'] + [cue['bo0'] + 0.1],
           tick=[cue['recv'] + i * 0.14 for i in range(len(tokens))] + [cue['lkShut']], click=[cue['tap']])
# no sound may land on a spoken word's first 150 ms (a whoosh on "Meet" made it "Eat"; ticks on the address hid its consonants)
def clear(t):
    for w in words:
        if w[1] - 0.12 <= t <= w[1] + 0.15 and w[0].strip('.,?!').lower() in ('meet', 'movemint', 'mtg', 'tribe', 'dot', 'com', 'slash', 'mint'): return False
    return True
sfx = {k: [t for t in v if clear(t)] for k, v in sfx.items()}
json.dump(dict(T=T, end_vo=END_VO, sfx=sfx, spell=cue['spell']), open(os.path.join(W, 'mixcues.json'), 'w'), indent=1)
print('T', T, 'caps', len(caps), 'end_vo', END_VO)
