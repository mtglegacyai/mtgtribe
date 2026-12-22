import json, os, sys
W = os.path.dirname(os.path.abspath(__file__))
words = json.load(open(os.path.join(W, 'words.json')))
AVN = int(sys.argv[1]) if len(sys.argv) > 1 else 726
def at(i): return words[i][1]
def find(w, after=0):
    for i, x in enumerate(words):
        if x[1] >= after - 1e-6 and x[0].lower().strip('.,?!') == w.lower(): return i
    raise KeyError(w)
# caption groups: (first word index, last word index, overrides)
KEY = {'stocks', 'stocks?', 'movemint.', 'mint,', 'apple,', 'nvidia', 'coca-cola,', 'gold', 'silver,', 'wallet.', 'first', 'twenty'}
EM = {'stocks?': '📈', 'mint,': '🪙', 'wallet.': '👛', 'silver,': '✨'}
SHOW = {'twenty': '20', 'MTGTRIBE.COM/MINT': 'mtgtribe.com/mint'}
groups = [(0, 2), (3, 4), (5, 7), (8, 10), (11, 14), (15, 16), (17, 19), (20, 22), (23, 24), (25, 26), (27, 27), (28, 29),
          (30, 31), (32, 33), (34, 35), (36, 39), (46, 48), (56, 60)]
caps = []
for gi, (a, b) in enumerate(groups):
    nxt = words[groups[gi + 1][0]][1] if gi + 1 < len(groups) else words[b][2] + 0.6
    t1 = min(nxt, words[b][2] + 0.9)
    ws = [dict(w=SHOW.get(words[i][0].strip('.,?!'), words[i][0].strip('.,?!')), a=words[i][1], b=words[i][2],
               k=words[i][0].lower() in KEY, em=EM.get(words[i][0].lower(), '')) for i in range(a, b + 1)]
    caps.append(dict(t0=words[a][1] - 0.05, t1=t1, w=ws))
iApple = find('apple'); iNv = find('nvidia'); iKo = find('coca-cola'); iGold = find('gold'); iSil = find('silver')
iDrop = find('drop'); iNoth = find('nothing'); iSell = find('sell'); iFor = find('for'); iFirst = find('first')
iHold = find('holding'); iSee = find('see'); iMtg = len(words) - 1; iMeet = find('this'); iYou = find('you')
iTok = find('tokenized'); iTw = find('twenty'); iPlus = find('plus'); iMint = find('mint')
END_VO = words[-1][2]
cue = dict(hookOut=at(iMeet) - 0.3, coin0=at(iYou) - 0.1, coin1=at(iTok) - 0.15, pan0=at(iTok) - 0.15, pan1=at(iNoth) - 0.1,
           cnt=at(iTw), recv=at(iDrop) + 0.1, note1=at(iFor) - 0.2, ck1=at(iNoth), ck2=at(iSell), ck_out=at(iFor) - 0.15,
           first=at(iFirst), firstSub=at(iFirst) + 0.55, first1=at(iSee) - 0.15, cta=at(iSee) - 0.1,
           spell=[at(iMtg), at(iMtg) + 0.9, at(iMtg) + 1.3, at(iMtg) + 1.95], spellEnd=END_VO + 0.15,
           end=END_VO + 0.45, tap=END_VO + 1.25)
cue['spell'] = [19.569, 20.167, 20.551, 21.148]
T = cue['end'] + 2.3
def st(t0, t1, small, big): return dict(t0=t0, t1=t1, html=(f'<div class="sm">{small}</div>' if small else '') + f'<div class="bg">{big}</div>')
titles = [
    dict(t0=at(iMeet) - 0.1, t1=at(iYou) - 0.12, html='<div class="sm">This is</div><div class="row1"><img src="logo.webp"><div class="bg teal">MoveMint</div></div>'),
    st(at(iYou) - 0.1, at(iTok) - 0.15, 'You hold one coin', '<span class="gold">MINT</span><span class="e">🪙</span>'),
    st(at(iTok) - 0.15, at(iTw) - 0.1, 'Holders receive', 'Tokenized Stocks<span class="e">📈</span>'),
    st(at(iTw) - 0.1, at(iPlus) - 0.1, 'From', '<span class="gold">20+</span> Companies<span class="e">🏢</span>'),
    st(at(iPlus) - 0.1, at(iDrop) - 0.1, 'Plus', '<span class="gold">Gold</span> &amp; Silver<span class="e">✨</span>'),
    st(at(iDrop) - 0.1, at(iNoth) - 0.1, 'Straight into', 'Your Own Wallet<span class="e">👛</span>'),
    st(at(iNoth) - 0.1, at(iFor) - 0.15, 'Your stocks', 'Your Call<span class="e">🙌</span>'),
    st(at(iFor) - 0.1, at(iSee) - 0.15, 'For most people', 'It Is A First<span class="e">🎉</span>'),
    st(at(iSee) - 0.1, cue['end'] - 0.05, 'See how it works', 'Go To This Site<span class="e">👇</span>'),
]
tokens = [dict(t=at(iApple), sym='A', name='Apple', sub='Tokenized stock', bg='linear-gradient(180deg,#f4f6f8,#aeb6bf)', fg='#111'),
          dict(t=at(iNv), sym='N', name='Nvidia', sub='Tokenized stock', bg='linear-gradient(180deg,#9be22d,#5b9a00)', fg='#08140a'),
          dict(t=at(iKo), sym='KO', name='Coca-Cola', sub='Tokenized stock', bg='linear-gradient(180deg,#ff4a55,#b80f1c)', fg='#fff'),
          dict(t=at(iGold), sym='Au', name='Gold', sub='Tokenized metal', bg='linear-gradient(180deg,#fff0b8,#d9a53a)', fg='#3a2600'),
          dict(t=at(iSil), sym='Ag', name='Silver', sub='Tokenized metal', bg='linear-gradient(180deg,#ffffff,#9aa6b2)', fg='#1a2026')]
punch = [[0, 1.0], [at(iMeet) - 0.1, 1.06], [at(iTok) - 0.15, 1.0], [at(iNoth) - 0.1, 1.08], [at(iFor) - 0.1, 1.03], [at(iSee) - 0.1, 1.0]]
TLd = dict(fps=30, T=T, avN=AVN, cue=cue, caps=caps, titles=titles, tokens=tokens, punch=punch)
open(os.path.join(W, 'stage', 'timeline.js'), 'w').write('window.TL=' + json.dumps(TLd, ensure_ascii=False) + ';')
sfx = dict(whoosh=[cue['hookOut'], cue['pan0'], cue['pan1'], cue['ck_out'] + 0.05, cue['cta'], cue['end']],
           pop=[at(iMeet), at(iMint), at(iTw)] + [k['t'] for k in tokens] + [cue['ck1'], cue['ck2'], cue['first']],
           tick=[cue['recv'] + i * 0.16 for i in range(5)] + cue['spell'], click=[cue['tap']])
json.dump(dict(T=T, end_vo=END_VO, sfx=sfx), open(os.path.join(W, 'mixcues.json'), 'w'), indent=1)
print('T', round(T, 2), 'caps', len(caps))
