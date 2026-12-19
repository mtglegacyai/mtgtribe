"""Parity explainer 2 (One Question, Two Prices, with Papi): the soundtrack (from explainer 1). python3 mix.py WORK VARIANT  ->  WORK/mix-VARIANT.wav (-15 LUFS, true peak -1 dB)

WORK: voice-take.wav and fix10.wav (Leo), timeline-VARIANT.json (gen_tl.py), snd/ (HeyGen catalog: m_b996.wav "light upbeat playful explainer
music, bouncy ukulele and soft percussion", 136 bpm; s_boing (Papi's pop-in), s_pop, s_ding, s_whoosh, s_swish, s_boom, s_beep, s_sweep). No MTG theme song
and no MTG voice (MTG, 19 Dec 2026). The music ducks under Leo by itself (sidechain, with a key that hears the voice 0.3 s late, so a soft
word ending is never covered) and plays to the last frame of the held end card. One soft sound for each thing that appears."""
import json, os, subprocess, sys
W = os.path.abspath(sys.argv[1]); VAR = sys.argv[2]; S = os.path.join(W, 'snd')
TJ = json.load(open(os.path.join(W, f'timeline-{VAR}.json'))); C = TJ['C']; TOTAL = TJ['T']
buses = {'voice': [], 'bed': [], 'fx': []}; ins = []

def add(bus, path, at, gain=1.0, ss=0.0, dur=None, fin=0.0, fout=0.0, pre=''):
    i = len(ins); ins.append(path)
    f = f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo'
    if ss or dur: f += f',atrim=start={ss:.3f}' + (f':duration={dur:.3f}' if dur else '') + ',asetpts=PTS-STARTPTS'
    if pre: f += ',' + pre
    if fin: f += f',afade=t=in:d={fin}'
    if fout and dur: f += f',afade=t=out:st={max(0, dur - fout):.3f}:d={fout}'
    f += f',volume={gain},adelay={int(max(0, at) * 1000)}:all=1[s{i}]'
    buses[bus].append(f)

# Leo, paragraph by paragraph, where gen_tl.py put him
for v in TJ['voice']:
    add('voice', os.path.join(W, v['file']), v['at'], 1.0, ss=v['src'], dur=v['dur'], fin=0.02, fout=0.06)

# the music: the track from its start, its body looped on its own beat grid (8.02 s + 145 beats of 0.44118 s), its own ending on the last frame
M = os.path.join(S, 'm_b996.wav'); MG = 0.5
LA, LB = 8.0225, 8.0225 + 145 * 0.44118
OUTRO = (57.5, 75.8)                                    # the track fades by itself after 76 s: its last full bars land on the last frame
add('bed', M, 0.0, MG, ss=0.0, dur=LB + 0.6, fout=0.6)
t = LB; out_at = TOTAL - (OUTRO[1] - OUTRO[0])
while t < out_at - 0.5:
    d = min(LB - LA, out_at - t + 0.6)
    add('bed', M, t, MG, ss=LA, dur=d + 0.6, fin=0.6, fout=0.6); t += LB - LA
add('bed', M, out_at, MG, ss=OUTRO[0], dur=OUTRO[1] - OUTRO[0], fin=0.6, fout=1.2)

# the accents: Papi's boing each time he pops in, one soft sound for each thing that appears
fx = lambda name, at, g: add('fx', os.path.join(S, name), at, g)
for k, off in (('P1', -.05), ('SAMEB', -.1), ('WEATHER', -.2), ('NOPERSON', -.15), ('WATCH', -.05), ('FAST', -.05), ('P17', -.1), ('CTA', .5)):
    fx('s_boing.mp3', C[k] + off, 0.28)
POP = ['YES2', 'NO2', 'RIGHT', 'PLUS', 'SIXTY', 'FORTY', 'BAL', 'NOBODY', 'CROWD', 'BREAD', 'SAMEB', 'DIFF', 'MOMENT', 'A41', 'B55', 'S96', 'FULL',
       'HOLD', 'RAIN', 'SHINE', 'CATCH', 'MS', 'THOUS', 'FOUR', 'RULES', 'FEES', 'THIN', 'DIFFR', 'BOTH', 'NOTG', 'NOTC', 'TWOPR', 'PAPIW', 'URL']
for k in POP: fx('s_pop.mp3', C[k], 0.22)
for i in range(4): fx('s_pop.mp3', C['MANY'] + i * .14, 0.16)
for k in ('ST1', 'ST2', 'ST3', 'ST4'): fx('s_beep.mp3', C[k], 0.22)
for k in ('P2', 'P3', 'P4', 'P5', 'P7', 'P10', 'P11', 'P16', 'P17'): fx('s_whoosh.mp3', C[k] - 0.25, 0.2)
for k in ('TWO', 'GAPW', 'PARITY'): fx('s_boom.mp3', C[k], 0.15)
for k in ('ZERO', 'SUM3', 'SWALLOW'): fx('s_ding.mp3', C[k] + (0.25 if k == 'SWALLOW' else 0), 0.26)
fx('s_sweep.mp3', C['WATCH'], 0.16); fx('s_swish.mp3', C['CLOSES'], 0.3)
fx('s_boom.mp3', C['NOW'], 0.3)
fx('s_whoosh.mp3', C['CTA'] - 0.35, 0.26)
for j in range(4): fx('s_pop.mp3', C['URL'] + 0.3 + j * 0.07, 0.16)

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
for p in ins: cmd += (['-f', 'lavfi', '-i', p] if p.startswith('anoisesrc') else ['-i', p])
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
print(f'mix-{VAR}.wav', len(ins), 'layers; before:', j['input_i'], 'LUFS, peak', j['input_tp'])
