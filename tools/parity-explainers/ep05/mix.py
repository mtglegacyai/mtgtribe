"""Parity explainer 5 (This Is Not Crypto Trading): the soundtrack. python3 mix.py WORK VARIANT  ->  WORK/mix-VARIANT.wav (-15 LUFS, true peak -1 dB)

WORK: voice-take.wav (Leo), papi/<line>.wav (Papi's two lines in his own voice), timeline-VARIANT.json (gen_tl.py: every voice piece, Leo's tempo,
Papi's clips), snd/ (HeyGen catalog). The music is explainer 1's own track (MTG, 19 Dec 2026: "stick with the background music you used in the
previous video ... Let's be consistent"): m_2143f.wav "calm, curious, upbeat explainer ambient with light electronic pulses", looped on its beat
grid exactly as in explainer 1. No MTG theme song and no MTG voice. The music ducks under both voices by itself (sidechain, key heard 0.3 s late).
Papi's lines are brought to Leo's loudness (measured on the speech only) so the two voices sit side by side. A cartoon boing each time Papi
appears, and one soft sound for each thing that appears."""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
W = os.path.abspath(sys.argv[1]); VAR = sys.argv[2]; S = os.path.join(W, 'snd')
TJ = json.load(open(os.path.join(W, f'timeline-{VAR}.json'))); C = TJ['C']; TOTAL = TJ['T']
buses = {'voice': [], 'bed': [], 'fx': []}; ins = []

def add(bus, path, at, gain=1.0, ss=0.0, dur=None, fin=0.0, fout=0.0, pre='', tempo=1.0):
    i = len(ins); ins.append(path)
    f = f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo'
    if ss or dur: f += f',atrim=start={ss:.3f}' + (f':duration={dur:.3f}' if dur else '') + ',asetpts=PTS-STARTPTS'
    if abs(tempo - 1) > 1e-6: f += f',atempo={tempo:.4f}'
    if pre: f += ',' + pre
    od = dur / tempo if dur else None
    if fin: f += f',afade=t=in:d={fin}'
    if fout and od: f += f',afade=t=out:st={max(0, od - fout):.3f}:d={fout}'
    f += f',volume={gain:.4f},adelay={int(max(0, at) * 1000)}:all=1[s{i}]'
    buses[bus].append(f)

def speech_db(path):                      # loudness of the speech only (frames above -40 dB), in dB
    y, r = sf.read(path); y = y.mean(1) if y.ndim > 1 else y; h = int(r * 0.02); m = len(y) // h
    e = np.sqrt((y[:m * h].reshape(m, -1) ** 2).mean(1)); db = 20 * np.log10(e + 1e-9)
    return 20 * np.log10(np.sqrt((e[db > -40] ** 2).mean()) + 1e-9)
LEO = speech_db(os.path.join(W, 'voice-take.wav'))
LG = {'voice-take.wav': 1.0}
PG = {}
for v in TJ['voice']:
    if v['kind'] == 'P' and v['k'] not in PG: PG[v['k']] = 10 ** ((LEO + 0.5 - speech_db(os.path.join(W, v['file']))) / 20)
for v in TJ['voice']:
    g = LG[v['file']] if v['kind'] == 'N' else PG[v['k']]
    add('voice', os.path.join(W, v['file']), v['at'], g, ss=v['src'], dur=v['dur'], fin=0.02, fout=0.06, tempo=v.get('tempo', 1.0),
        pre='' if v['kind'] == 'N' else 'equalizer=f=3500:t=q:w=1.4:g=1.5')

# the music: explainer 1's track, from its start, then its body looped on its own beat grid (30.72 s + 83 beats), its own ending on the last frame
M = os.path.join(S, 'm_2143f.wav'); MG = 0.42; START = 6.6
LA, LB = 30.72, 30.72 + 83 * 0.71982
OUTRO = (78.0, 97.0)
add('bed', M, 0.0, MG, ss=START, dur=LB - START + 0.75, fin=0.3, fout=0.75)
t = LB - START; out_at = TOTAL - (OUTRO[1] - OUTRO[0])
while t < out_at - 0.5:
    d = min(LB - LA, out_at - t + 0.75)
    add('bed', M, t, MG, ss=LA, dur=d + 0.75, fin=0.75, fout=0.75); t += LB - LA
add('bed', M, out_at, MG, ss=OUTRO[0], dur=OUTRO[1] - OUTRO[0], fin=0.75, fout=1.2)

# the accents
fx = lambda name, at, g: add('fx', os.path.join(S, name), at, g)
for d in TJ['papi']:                                          # Papi appears: a cartoon boing (not into his hammock: he is relaxing)
    if d['name'] != 'hammock': fx('s_boing.mp3', d['at'] + 0.05, 0.28)
G = lambda k: C.get(k)
POP = ['CRYSTAL1', 'TAPE1', 'GUESSES', 'MEASURES', 'UP', 'DOWN', 'HOPE', 'CHARTS', 'NEWS', 'HYPE', 'FEAR', 'GREED', 'WILL7', 'YES7', 'NO7',
       'PA', 'PB', 'TOGETHER', 'END8', 'OPENS', 'NOT10', 'SETTLES10', 'COSTS', 'LIQ', 'SAME14', 'EXEC', 'BALL15', 'TAPE15', 'PUTS',
       'CRYSTALP', 'TAPEP', 'COMMENTS', 'SEND', 'URL', 'PERSON', 'JOIN', 'EXPL', 'LEARN']
for k in POP:
    if G(k) is not None: fx('s_pop.mp3', C[k], 0.2)
for k in ('P1', 'P2', 'P4', 'P5', 'P6', 'P7', 'P8', 'P10', 'P11', 'P12', 'P13', 'P15', 'P16', 'P17'): fx('s_whoosh.mp3', C[k] - 0.25, 0.2)
for k in ('NO0', 'UNDER', 'ISNT', 'NOGO', 'GONE'): fx('s_boom.mp3', C[k], 0.2)
for k in ('GUESSQ', 'THREE', 'MEASURED', 'MATHS', 'ALREADY', 'INEFF'): fx('s_ding.mp3', C[k], 0.22)
for k in ('CHK1', 'CHK2', 'CHK3', 'CHK4'): fx('s_ding.mp3', C[k], 0.16)                  # each box ticked
for k in ('SELLS', 'BUYS'): fx('s_pop.mp3', C[k], 0.26)                                   # the stamps
fx('s_whoosh.mp3', C['HEADLINE'] - 0.3, 0.24); fx('s_boom.mp3', C['HEADLINE'] - 0.05, 0.14)  # the breaking banner
add('fx', os.path.join(S, 's_splash.mp3'), C['HEADLINE'] + 0.45, 0.16, dur=2.4, fout=0.8)  # the water rises
fx('s_swish.mp3', C['DOWN6'] - 0.05, 0.22)                                               # the crystal ball goes down
add('fx', os.path.join(S, 's_zip.mp3'), C['TAPE1'] - 0.55, 0.2)                          # the tape runs out
add('fx', os.path.join(S, 's_zip.mp3'), C['TAPE6'] - 0.75, 0.24)
add('fx', os.path.join(S, 's_zip.mp3'), C['THREE'] - 0.7, 0.18)                          # the gap is measured
fx('s_sweep.mp3', C['MILLI'] + 0.05, 0.18)                                                # the gap closes
fx('s_beep.mp3', C['GONE'] - 0.1, 0.1)
fx('s_sweep.mp3', C['TECH'] - 0.1, 0.14)                                                  # around the clock
fx('s_whoosh.mp3', C['CTA'] - 0.35, 0.26)
ACT = G('URL') or G('JOIN') or C['ACT']
fx('s_pop.mp3', ACT, 0.34)
for j in range(4): fx('s_pop.mp3', ACT + 0.35 + j * 0.07, 0.16)

def busmix(name, extra=''):
    labs = [f.rsplit('[', 1)[1][:-1] for f in buses[name]]
    return ';'.join(buses[name]) + ';' + ''.join(f'[{l}]' for l in labs) + f'amix=inputs={len(labs)}:normalize=0:duration=longest{extra}[{name}]'
fc = ';'.join([
    busmix('voice', ',highpass=f=70,equalizer=f=150:t=q:w=1:g=2,equalizer=f=400:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.5:g=2,'
                    'acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=2'),
    busmix('bed'), busmix('fx'),
    '[voice]asplit=3[vo][k0][k1]', '[k1]adelay=300:all=1,volume=0.8[k2]',
    f'[k0][k2]amix=inputs=2:normalize=0:duration=longest,apad=whole_dur={TOTAL}[key]',
    '[bed][key]sidechaincompress=threshold=0.03:ratio=3:attack=15:release=450:knee=4:makeup=1[bedd]',
    f'[vo][bedd][fx]amix=inputs=3:normalize=0:duration=longest,apad=whole_dur={TOTAL},atrim=0:{TOTAL},asetpts=PTS-STARTPTS[pre]'])
cmd = ['ffmpeg', '-v', 'error', '-y']
for p in ins: cmd += ['-i', p]
if os.environ.get('STEMS'):
    stem = fc.replace('[vo][bedd][fx]amix', '[vo]asplit=2[vo1][vo2];[bedd]asplit=2[bd1][bd2];[vo1][bd1][fx]amix') + ';[vo2]anull[vs];[bd2]anull[bs]'
    subprocess.run(cmd + ['-filter_complex', stem, '-map', '[vs]', os.path.join(W, f'stem-voice-{VAR}.wav'), '-map', '[bs]', os.path.join(W, f'stem-bed-{VAR}.wav'),
                          '-map', '[pre]', os.path.join(W, f'stem-pre-{VAR}.wav')], check=True)
tmp = os.path.join(W, f'mix-pre-{VAR}.wav')
subprocess.run(cmd + ['-filter_complex', fc, '-map', '[pre]', '-ac', '2', '-ar', '48000', tmp], check=True)
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', tmp, '-af', 'loudnorm=I=-15:TP=-1:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
ln = (f"loudnorm=I=-15:TP=-1:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
      f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', ln, '-ar', '48000', os.path.join(W, f'mix-{VAR}.wav')], check=True)
print(f'mix-{VAR}.wav', len(ins), 'layers; before:', j['input_i'], 'LUFS, peak', j['input_tp'], '; Papi gains', {k: round(20 * np.log10(v), 1) for k, v in PG.items()})
