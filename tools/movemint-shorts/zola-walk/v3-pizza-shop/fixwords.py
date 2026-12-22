# HeyGen's TTS word stamps drift up to ~0.3 s early against its own audio; shift them by a rolling median of Whisper's offsets.
import json, difflib, re, numpy as np, sys
# fixwords.py [tts_words.json whisper_words.json]: video 3's final voice is the calm reading (words_tts_calm.json, words_whisper_calm.json)
TA, WA = (sys.argv[1:3] if len(sys.argv) > 2 else ('s/words_tts.json', 's/words_whisper.json'))
t = json.load(open(TA)); w = json.load(open(WA))
n = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
sm = difflib.SequenceMatcher(None, [n(x[0]) for x in t], [n(x[0]) for x in w], autojunk=False); m = {}
for a, b, k in sm.get_matching_blocks():
    for j in range(k): m[a + j] = b + j
idx = sorted(i for i in m if 0 < i < len(t) - 2)          # Whisper clamps the first word and is loose on the last ones
rs = np.array([w[m[i]][1] - t[i][1] for i in idx]); re_ = np.array([w[m[i]][2] - t[i][2] for i in idx])
def roll(x, k=11): return np.array([np.median(x[max(0, j - k // 2):j + k // 2 + 1]) for j in range(len(x))])
off = roll((rs + re_) / 2)
o = np.interp(np.arange(len(t)), idx, off)
out = [[x[0], round(x[1] + o[i], 3), round(x[2] + o[i], 3)] for i, x in enumerate(t)]
json.dump(out, open('kit/words.json', 'w'))
print('offset at 0/15/30/45/55 s:', [round(float(np.interp(s, [x[1] for x in t], o)), 3) for s in (0, 15, 30, 45, 55)])
