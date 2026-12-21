"""The narrated cut's timeline: python3 tools/parity-game/timeline.py WORK
Reads WORK/voice.json (HeyGen create_speech with word timestamps, MTG Master Voice V3, pitch -1.5, one request) and writes
stage/timeline.js (window.TT: every cue of the picture) and WORK/timeline.json (the same, plus where each narration line sits, for mix.py).

The first 9.4 s stay locked to the music (the freeze on its silence, the big hit on "But not everybody sees the market"); after the hit
the narration leads: each board, total, ending, message and the call to action appears on the word that names it."""
import json, os, re, sys
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(sys.argv[1])
PARAS = [  # the script without its delivery tags, one line per narration paragraph (v2, MTG 18 Dec 2026: Parity's own story, Papi named)
    'Panama City. Final second. Number eleven rises, and lets it fly!',
    'The clock hits zero! The ball is in the air. Thousands of fans, all hoping for one outcome.',
    'And Papi? Papi is cheering for Panama.',
    "But there's another game being played, entirely.",
    'Everybody sees the game.',
    'But not everybody, sees the market.',
    "On a prediction market, people buy YES or NO on real events. The price is the crowd's best guess. And the side that turns out right, pays one dollar.",
    'But across prediction markets, the same event can be priced differently. On one platform, YES costs forty one cents. On another, NO costs fifty five cents.',
    "Together, that's ninety six cents. And one of them pays a full dollar. That's the gap.",
    'Shot goes in? YES pays one dollar.',
    'Shot misses? NO pays one dollar.',
    "If both positions are executed, and the contracts settle as expected, it doesn't matter whether the shot goes in, or misses.",
    'The opportunity lies in the difference between the prices. Not in the outcome of the game.',
    "But gaps like this can close in milliseconds. Finding them, filtering out the false ones, and executing with speed and precision. That's where Parity's technology comes into play.",
    'So let the fans predict the outcome. Let the AI find the inefficiencies.',
    'And Papi? Papi can enjoy the game.',
    'Same event. Two prices. Parity finds the gap. Ask the person who shared this video for your invitation.',
    'Everybody sees the game. Now, you see the market.',
]
TAGS = {'excited', 'deep', 'voice', 'serious', 'warm'}
norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower())
CTA_PARAS = [  # MTG's own page only (18 Dec 2026: "put my URL ... on the CTA button ... the commentator says the strongest call to action"):
    'Your invitation is waiting!',   # a second V3 request, voice-cta.wav / voice-cta.json, the same delivery and pitch
    'Go to MTG tribe dot com slash Parity, and claim your place today!',
]
CTA_SITE = [  # MTG's page itself (19 Dec 2026: "tell the person who is already on my website ... click the button ... register and create their account
    'Your invitation is right here, on this page!',          # ... they need to fund their account with a minimum of $1,000"): voice-cta-site.wav / .json,
    'Tap any gold Join button, register, and create your account.',      # one Leo request, the same delivery tags
    'Then fund it with a minimum of one thousand dollars, and claim your place today!',
]
VARIANT = os.environ.get('VARIANT', '')            # '' = the neutral cut for everyone; 'mtg' = MTG's own, his address and the spoken call to action;
if VARIANT == 'tiktok': sys.exit("retired: never 'Link in bio' (MTG, 19 Dec 2026); TikTok gets VARIANT=mtg")
                                                   # 'tiktok' = MTG's own without his address (Link In Bio), for TikTok

# Where the voice really stops. HeyGen's end time for the last word before a pause runs 0.2 to 0.6 s early (it marks "mar" of
# "market"): cut there, MTG heard "market" and "invitation" clipped (18 Dec 2026: "every word ... pronounced in full ... to the last
# letter"). So every word's end is measured in the take itself: the last 10 ms above -50 dB before the next word starts.
def load(wav, js, paras):
    words = json.load(open(os.path.join(W, js)))['original_words'][4:]          # the first four are "like a sports commentator"
    words = [w for w in words if norm(w['text']) not in TAGS]
    x, sr = sf.read(os.path.join(W, wav)); x = x.mean(1) if x.ndim > 1 else x
    nf = len(x) // int(sr * 0.01)
    env = 20 * np.log10(np.sqrt((x[:nf * int(sr * 0.01)].reshape(nf, -1) ** 2).mean(1)) + 1e-9)
    def real_end(e, nxt):
        a, b = int(e * 100), int((nxt - 0.05) * 100)
        act = np.where(env[a:b] > -50)[0]
        return max(e, (a + act[-1] + 1) / 100) if len(act) else e
    out_p, i = [], 0
    for line in paras:
        out = []
        for want in line.split():
            w = words[i]; i += 1
            assert norm(w['text']) == norm(want), (want, w['text'])
            nxt = words[i]['start_time'] if i < len(words) else len(x) / sr
            out.append((w['start_time'], real_end(w['end_time'], nxt), norm(want), nxt, w['end_time']))
        out_p.append(out)
    assert i == len(words), ('unmatched narration words', js)
    return out_p

P = load('voice.wav', 'voice.json', PARAS)
PC = (load('voice-cta.wav', 'voice-cta.json', CTA_PARAS) if VARIANT == 'mtg' else
      load('voice-cta-site.wav', 'voice-cta-site.json', CTA_SITE) if VARIANT == 'site' else None)
start = lambda p, tk=None: (tk or P)[p][0][0]
end = lambda p, tk=None: (tk or P)[p][-1][1]
rel = lambda p, word, n=1, tk=None: [s for s, e, x, *_ in (tk or P)[p] if x == word][n - 1] - start(p, tk)   # a word's time inside its line
dur = lambda p, tk=None: end(p, tk) - start(p, tk)

V, T = [], {}
def put(p, at, a=None, b=None, g=1.0, tk=None, f='voice.wav'):   # place line p (or words a..b of it) at timeline time `at`
    L = (tk or P)[p]; s = L[a or 0][0]; _, e, _, nxt, he = L[(b if b is not None else len(L)) - 1]
    stop = min(e + 0.12, nxt - 0.03)                # the whole word and its natural fade, never the next word's start
    V.append({'src': round(s - 0.08, 3), 'dur': round(stop - s + 0.08, 3), 'at': round(at - 0.08, 3), 'fo': round(max(0.02, min(0.08, stop - e)), 3),
              'heard': round(at + e - s, 3), 'lift': round(he - s + 0.06, 3) if e - he > 0.1 else None, 'g': g, 'file': f})   # mix.py: the soft ending, +5 dB
    return at + (e - s)

_first = 0.25 + (P[0][1][1] - P[0][0][0]) + 0.18 + (P[0][3][1] - P[0][2][0]) + 0.18 + (P[0][-1][1] - P[0][4][0])   # where "fly!" ends
RATE_A = min(0.80, 4.10 / (_first + 0.1))          # the release in gentle slow motion (0.866 before 18 Dec: the first line in full needs 0.4 s more);
                                                   # slower still when a voice needs it, so "lets it fly!" always ends before the buzzer (Leo: 0.74)
T['A_RATE'] = RATE_A; T['BUZZ'] = 4.10 / RATE_A; T['B'] = 4.83 / RATE_A
e = put(0, 0.25, 0, 2); e = put(0, e + 0.18, 2, 4); e = put(0, e + 0.18, 4, None)    # "Panama City." "Final second." "Number eleven ..."
assert e < T['BUZZ'] + 0.05, ('the first line runs into the buzzer', e)
t2 = T['BUZZ'] + 0.12; put(1, t2)                   # the clock hits zero (shot a), the ball is in the air (s1), thousands of fans (b)
T['S1C'] = T['B']; T['BC'] = t2 + rel(1, 'thousands') - 0.15
T['P3'] = t2 + dur(1) + 0.35; put(2, T['P3']); T['PAPI1'] = T['P3'] + rel(2, 'papi', 2) - 0.1
T['C'] = T['P3'] + dur(2) + 0.35; put(3, T['C'] + 0.1)   # the ball slows into the freeze under "another game being played, entirely"
T['FZ'] = round(T['C'] + 0.1 + dur(3) + 0.35, 3)
T['MUSIC_OFF'] = 20.75 - T['FZ']                    # the music: its quiet break at 20.75, the hit at 22.43 (1.68 s later)
put(4, T['FZ'] + 0.1)
T['MUSIC_GAP'] = max(0.0, T['FZ'] + 0.1 + dur(4) + 0.12 - (T['FZ'] + 1.68))   # "Everybody sees the game." in full before the hit: mix.py
T['HIT'] = T['FZ'] + 1.68 + T['MUSIC_GAP']          # holds the quiet break this much longer
T['T2A'] = T['HIT'] + 0.05; put(5, T['T2A'], g=1.33); T['T2B'] = T['T2A'] + rel(5, 'sees')   # line 6 on the music's big hit: +2.5 dB
T['PM'] = T['T2A'] + dur(5) + 0.45; put(6, T['PM'])     # what a prediction market is
T['PM1'] = T['PM'] + rel(6, 'people'); T['PM2'] = T['PM'] + rel(6, 'price'); T['PM3'] = T['PM'] + rel(6, 'side')
T['BD'] = T['PM'] + dur(6) + 0.45; put(7, T['BD']); T['BA'] = T['BD'] + rel(7, 'on', 1); T['BB'] = T['BD'] + rel(7, 'on', 2)
T['S1'] = T['BD'] + dur(7) + 0.35; put(8, T['S1']); T['S2'] = T['S1'] + rel(8, 'and'); T['S3'] = T['S1'] + rel(8, "that's", 2)
T['IN'] = T['S1'] + dur(8) + 0.55
put(9, T['IN'] + 0.4); T['PAYIN'] = T['IN'] + 0.4 + rel(9, 'yes')
T['F'] = T['IN'] + 1.75
T['REW'] = max(T['F'] + 0.58, T['IN'] + 0.4 + dur(9) + 0.15)
T['MISS'] = T['REW'] + 0.55
put(10, T['MISS'] + 0.45); T['PAYMISS'] = T['MISS'] + 0.45 + rel(10, 'no')
T['SPLIT'] = T['MISS'] + 0.45 + dur(10) + 0.3
T['DIM'] = T['SPLIT'] + 1.2
put(11, T['DIM'] + 0.1)
T['M1'] = T['DIM'] + 0.1 + dur(11) + 0.45; put(12, T['M1'] + 0.15); T['M1B'] = T['M1'] + 0.15 + rel(12, 'not')
T['M2'] = T['M1'] + 0.15 + dur(12) + 0.45; put(13, T['M2'] + 0.15); m2 = T['M2'] + 0.15
T['M2B'] = m2 + rel(13, "that's"); T['STEP1'] = m2 + rel(13, 'finding'); T['STEP2'] = m2 + rel(13, 'filtering'); T['STEP3'] = m2 + rel(13, 'executing')
T['SCAN'] = T['STEP1']; T['FOUND'] = T['STEP1'] + 0.7; T['CLOSE'] = T['STEP3'] + 1.1
T['E'] = m2 + dur(13) + 0.45; put(14, T['E'] + 0.2); T['M3B'] = T['E'] + 0.2 + rel(14, 'let', 2)
T['M4'] = T['E'] + 0.2 + dur(14) + 0.4; put(15, T['M4']); T['PAPI2'] = T['M4'] + rel(15, 'papi', 2) - 0.1
T['END'] = T['M4'] + dur(15) + 0.5
T['TAG'] = T['END'] + 0.55; T['TAG2'] = T['TAG'] + rel(16, 'parity')
if VARIANT == 'site':
    # the cut on MTG's own page: the viewer is already there, so no address: the pill on "invitation", the four fingers fly in on "Tap",
    # the button (Join Parity Now, like the page's own) punches on "Join", Register And Create Your Account on "register", the minimum on "minimum"
    e16 = put(16, T['TAG'], 0, 8); T['CTA'] = e16 + 0.2
    T['FIN'] = e16 + 0.5; put(17, T['FIN'], g=1.33); T['NOW'] = T['FIN'] + rel(17, 'now')
    T['C1'] = T['FIN'] + dur(17) + 0.5; e = put(0, T['C1'], tk=PC, f='voice-cta-site.wav', g=1.25); T['INV'] = T['C1'] + rel(0, 'invitation', tk=PC)
    T['GO'] = e + 0.35; e = put(1, T['GO'], tk=PC, f='voice-cta-site.wav', g=1.25)
    T['URL'] = T['GO'] + rel(1, 'join', tk=PC); T['WHO'] = T['GO'] + rel(1, 'register', tk=PC)
    T['C3'] = e + 0.35; put(2, T['C3'], tk=PC, f='voice-cta-site.wav', g=1.25); T['MIN'] = T['C3'] + rel(2, 'minimum', tk=PC)
    T['TOTAL'] = round(T['C3'] + dur(2, PC) + 3.6, 2)   # the button, the minimum and the fingers stay on screen after the last word
elif VARIANT == 'mtg':
    # MTG's own: "Same event. Two prices. Parity finds the gap." (the line about the person who shared it is left out), his address on the
    # button right after it, "Everybody sees the game. Now, you see the market." on the music's hit, then the spoken call to action last:
    # the pill on "invitation", the four fingers fly in on "Go", the button punches on "MTG", "Claim your invitation today" on "claim"
    e16 = put(16, T['TAG'], 0, 8); T['CTA'] = e16 + 0.2
    T['FIN'] = e16 + 0.5; put(17, T['FIN'], g=1.33); T['NOW'] = T['FIN'] + rel(17, 'now')
    T['C1'] = T['FIN'] + dur(17) + 0.5; e = put(0, T['C1'], tk=PC, f='voice-cta.wav', g=1.25); T['INV'] = T['C1'] + rel(0, 'invitation', tk=PC)
    if VARIANT == 'mtg':
        T['GO'] = e + 0.35; put(1, T['GO'], tk=PC, f='voice-cta.wav', g=1.25)
        T['URL'] = T['GO'] + rel(1, 'mtg', tk=PC); T['WHO'] = T['GO'] + rel(1, 'claim', tk=PC)
        T['TOTAL'] = round(T['GO'] + dur(1, PC) + 3.6, 2)  # the button, his address and the fingers stay on screen after the last word
    else:   # the TikTok cut (tools/prenet-shorts/README.md: "links only as 'link in bio'", in the voice and on screen): the spoken address is
        # left out, the button reads Link In Bio, the fingers fly in right after "Your invitation is waiting!"
        T['GO'] = e + 0.15; T['URL'] = T['GO'] + 0.45; T['WHO'] = T['GO'] + 0.9; T['TOTAL'] = round(T['GO'] + 4.6, 2)
else:
    put(16, T['TAG']); T['CTA'] = T['TAG'] + rel(16, 'ask')
    T['WHO'] = T['TAG'] + rel(16, 'person'); T['INV'] = T['TAG'] + rel(16, 'invitation')
    T['FIN'] = T['TAG'] + dur(16) + 0.45; put(17, T['FIN'], g=1.33); T['NOW'] = T['FIN'] + rel(17, 'now')
    T['TOTAL'] = round(T['FIN'] + dur(17) + 3.6, 2)  # the call to action stays on screen after the last word (MTG, 18 Dec 2026)
T = {k: round(v, 3) for k, v in T.items()}
vs = sorted(V, key=lambda v: v['at'])
for a_, b_ in zip(vs, vs[1:]):                      # no line's last sound may run under the next line's first word
    assert a_['heard'] + 0.08 < b_['at'] + 0.08, ('lines overlap', a_, b_)
SUF = '-' + VARIANT if VARIANT else ''
open(os.path.join(HERE, 'stage', f'timeline{SUF}.js'), 'w').write(f'window.TT{SUF.replace("-", "_").upper()} = ' + json.dumps(T) + ';\n')
json.dump({'T': T, 'voice': V}, open(os.path.join(W, f'timeline{SUF}.json'), 'w'), indent=1)
print(json.dumps(T))
