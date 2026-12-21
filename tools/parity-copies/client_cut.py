"""The client cuts of MTG's two Parity tutorials (proof of payment, 2FA), for the copies of his Parity page (MTG, 20 Dec 2026: "on my
step-by-step tutorial videos, which are using my voice, I want you to remove my theme music ... remove my branding, like for instance,
introducing myself, to say hi ... the ending still should still be good as it is good right now, but just remove my Parity CTA text ...
They must contact the person who shared Parity with them ... It also mustn't have my signature at the end of the video, even though it
must still have a very compelling signature and all the popping icons, emojis at the end of the video").

    python3 client_cut.py KIT BUILD        KIT: tools/parity-proof or tools/parity-2fa

Starts from the published video's own timeline (KIT/stage/data.js) and keeps every paragraph's pace and every pause, with three changes:
  hi    out ("Hi, my name is MTG, Your Digital Architect. Thank you for taking the time to watch this video.": the video opens on its cover
        and goes straight to "Well done ...")
  cta   "Questions? Message me on WhatsApp, from mtgtribe.com/parity." becomes CTA_TEXT, MTG's voice (V3, one request, 20 Dec 2026,
        HeyGen library "Parity tutorials client CTA line", item ce8e8a14-1d68-480d-8258-aaf941f827b5)
  bye   "... You are the best. I'm MTG, Your Digital Architect, and I'll see you in the next one." loses "I'm MTG, Your Digital Architect,"
Everything else (We learn best, It pays to pay attention, every pop and emoji) stays. The stage plays it with window.NEUTRAL (make_data.py
with NEUTRAL=1): no name in the header, no address, no socials, no signature, a popping end card. mix.py gets "none" for the music.

BUILD holds the takes (each kit's own takes as <take>.wav: new.wav, and the deposit kit's more.wav): proof.wav and proof.json (the proof of payment take, R2 prenet-media parity-proof/2026-12-15-voice.*), new.wav (the
2FA new lines, HeyGen library item 3fb4a433-ebb6-4851-a368-14327a8c6856; their word times are in tools/parity-2fa/stage/data.js), cta.wav
and cta.json (the client line). Writes BUILD/<kit>/timeline_c.json and BUILD/<kit>/voice_c.wav. No em or en dashes."""
import json, os, re, subprocess, sys, wave
import numpy as np

KIT, B = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
sys.path.insert(0, KIT)
from script import spoken  # noqa: E402  (the kit's own spoken forms)
OUT = os.path.join(B, os.path.basename(KIT)); os.makedirs(OUT, exist_ok=True)
SR, LEAD, TAIL, PART_GAP = 48000, 1.2, 4.4, 0.32
CTA_TEXT = "Questions? Message the person who shared Parity with you, on WhatsApp. They'll help you, step by step."
BYE_TEXT = "Thank you for watching to the end. You are the best, and I'll see you in the next one."
BYE_KEEP = [(0, 11), (16, 24)]          # the words kept from the original goodbye: "Thank you ... the best." and "and I'll see you in the next one."
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())

TL = json.loads(re.search(r'window\.TL=(\{.*?\});\n', open(os.path.join(KIT, 'stage', 'data.js')).read()).group(1))


def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                        capture_output=True, check=True).stdout, np.float32).copy()


X = {'proof': load(os.path.join(B, 'proof.wav')), 'x': load(os.path.join(B, 'cta.wav'))}
W = {'proof': json.load(open(os.path.join(B, 'proof.json')))['words'], 'x': json.load(open(os.path.join(B, 'cta.json')))['words']}
for tk in sorted({p.get('take', 'proof') for p in TL['paras']} - set(X)):     # the kit's own takes: new.wav, and more.wav (the deposit kit, 21 Dec 2026)
    X[tk] = load(os.path.join(B, tk + '.wav'))
    W[tk] = [[w['w'], w['src'][0], w['src'][1]] for p in TL['paras'] if p.get('take') == tk for w in p['words']]


def idx(take, s0):
    for i, w in enumerate(W[take]):
        if abs(w[1] - s0) < 2e-3: return i
    raise KeyError((take, s0))


def quietest(x, a, b):
    i0, i1, w = int(a * SR), int(b * SR), int(0.02 * SR)
    if i1 - i0 <= w: return (a + b) / 2
    e = np.convolve(x[i0:i1] ** 2, np.ones(w), 'valid'); return (i0 + int(np.argmin(e)) + w // 2) / SR


def cut_before(take, i):
    ww, x = W[take], X[take]
    if i == 0: return max(0.0, ww[0][1] - 0.12)
    return quietest(x, min(ww[i - 1][2] + 0.04, ww[i][1] - 0.03), ww[i][1] - 0.01)


def cut_after(take, i):
    ww, x = W[take], X[take]
    if i + 1 >= len(ww): return min(len(x) / SR, ww[i][2] + 0.35)
    return quietest(x, ww[i][2] + 0.04, max(ww[i][2] + 0.06, ww[i + 1][1] - 0.02))


paras, delta = [], None
for p in TL['paras']:
    if p['id'] == 'hi': continue
    take = p.get('take', 'proof')
    if delta is None: delta = LEAD - p['t0']
    if p['id'] == 'cta':
        t0 = p['t0'] + delta; ws = W['x']; s0 = ws[0][1]; sw = spoken(CTA_TEXT).split()
        assert [norm(a) for a in sw] == [norm(w[0]) for w in ws], 'the client line does not match its words'
        words = [{'w': d, 't0': round(t0 + a - s0, 3), 't1': round(t0 + b - s0, 3), 'src': [a, b]} for d, (_, a, b) in zip(sw, ws)]
        q = {'id': 'cta', 'take': 'x', 'text': CTA_TEXT, 'words': words, 'parts': [[0, 0, len(ws)]]}
        delta += (words[-1]['t1'] - words[0]['t0']) - (p['t1'] - p['t0'])
    elif p['id'] == 'bye':
        old = p['words']; assert len(old) == 24, len(old)
        i0 = idx(take, old[0]['src'][0]); words, parts, t = [], [], None
        for (a, b) in BYE_KEEP:
            sh = delta if t is None else (t + PART_GAP) - old[a]['t0']
            parts.append([len(words), i0 + a, i0 + b])
            for w in old[a:b]: words.append({'w': w['w'], 't0': round(w['t0'] + sh, 3), 't1': round(w['t1'] + sh, 3), 'src': w['src']})
            t = words[-1]['t1']
        sw = spoken(BYE_TEXT).split(); assert [norm(a) for a in sw] == [norm(w['w']) for w in words], 'the goodbye does not match'
        for w, d in zip(words, sw): w['w'] = d
        q = {'id': 'bye', 'take': take, 'text': BYE_TEXT, 'words': words, 'parts': parts}
    else:
        i0 = idx(take, p['words'][0]['src'][0])
        words = [{**w, 't0': round(w['t0'] + delta, 3), 't1': round(w['t1'] + delta, 3)} for w in p['words']]
        q = {'id': p['id'], 'take': take, 'text': p['text'], 'words': words, 'parts': [[0, i0, i0 + len(words)]]}
    q['t0'], q['t1'] = q['words'][0]['t0'], q['words'][-1]['t1']
    if q['take'] == 'x': q['parts'] = [[0, 0, len(W['x'])]]
    paras.append(q)
total = round(paras[-1]['t1'] + TAIL, 3)
json.dump({'mode': 'client', 'lead': LEAD, 'tail': TAIL, 'total': total, 'paras': paras}, open(os.path.join(OUT, 'timeline_c.json'), 'w'), indent=1)

# the voice: each kept run of words cut from its own take at the quietest 20 ms around it (8 ms fades), placed at its new time
N = int(round(total * SR)); out = np.zeros(N, np.float32); F = int(0.008 * SR)
for q in paras:
    for (j, a, b) in q['parts']:
        c0, c1 = cut_before(q['take'], a), cut_after(q['take'], b - 1)
        seg = X[q['take']][int(c0 * SR):int(c1 * SR)].copy(); seg[:F] *= np.linspace(0, 1, F); seg[-F:] *= np.linspace(1, 0, F)
        at = int(round((q['words'][j]['t0'] - (W[q['take']][a][1] - c0)) * SR))
        if at < 0: seg = seg[-at:]; at = 0
        n = max(0, min(len(seg), N - at)); out[at:at + n] += seg[:n]
with wave.open(os.path.join(OUT, 'voice_c.wav'), 'wb') as wv:
    wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
old_total = TL['total']
print(os.path.basename(KIT), 'client cut', total, 's =', f'{int(total // 60)}:{total % 60:04.1f}', f'(published {int(old_total // 60)}:{old_total % 60:04.1f});',
      len(paras), 'paragraphs:', ' '.join(q['id'] for q in paras))
