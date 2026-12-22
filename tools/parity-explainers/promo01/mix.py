"""Parity promo 1: the soundtrack. python3 mix.py WORK VARIANT  ->  WORK/mix-VARIANT.wav (-14 LUFS, true peak -1.5 dB)
Leo and Papi over explainer 1's music (m_2143f.wav, every Parity video), ducked under both voices, its own ending on the last frame. A soft sound
for each thing that appears; the crowd's cheer and the usher's rain come from the two cinema clips themselves. No MTG theme song, no MTG voice."""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
W = os.path.abspath(sys.argv[1]); VAR = sys.argv[2]; S = os.path.join(W, 'snd')
TJ = json.load(open(os.path.join(W, f'timeline-{VAR}.json'))); C = TJ['C']; TOTAL = TJ['T']
buses = {'voice': [], 'bed': [], 'fx': []}; ins = []
def add(bus, path, at, gain=1.0, ss=0.0, dur=None, fin=0.0, fout=0.0, pre='', tempo=1.0):
    i = len(ins); ins.append(path)
    f = f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo'
    if ss or dur: f += f',atrim=start={ss:.3f}' + (f':duration={dur:.3f}' if dur else '') + ',asetpts=PTS-STARTPTS'
    if abs(tempo - 1) > 1e-6: f += f',apad=pad_dur=0.4,rubberband=tempo={tempo:.4f},atrim=duration={dur / tempo:.3f},asetpts=PTS-STARTPTS'   # padded: the filter drops the last instants of a short piece
    if pre: f += ',' + pre
    od = dur / tempo if dur else None
    if fin: f += f',afade=t=in:d={fin}'
    if fout and od: f += f',afade=t=out:st={max(0, od - fout):.3f}:d={fout}'
    f += f',volume={gain:.4f},adelay={int(round(max(0, at) * 1000))}:all=1[s{i}]'
    buses[bus].append(f)
def speech_db(path):
    y, r = sf.read(path); y = y.mean(1) if y.ndim > 1 else y; h = int(r * 0.02); m = len(y) // h
    e = np.sqrt((y[:m * h].reshape(m, -1) ** 2).mean(1)); db = 20 * np.log10(e + 1e-9)
    return 20 * np.log10(np.sqrt((e[db > -35] ** 2).mean()) + 1e-9)
LEO = speech_db(os.path.join(W, 'voice-take.wav'))
for v in TJ['voice']:
    g = 1.0 if v['kind'] == 'N' else 10 ** ((LEO + .3 - speech_db(os.path.join(W, v['file']))) / 20)
    add('voice', os.path.join(W, v['file']), v['at'], g, ss=v['src'], dur=v['dur'], fin=.012, fout=.03, tempo=v['tempo'], pre='' if v['kind'] == 'N' else 'equalizer=f=3500:t=q:w=1.4:g=1.5')
M = os.path.join(S, 'm_2143f.wav'); MG = .5; OUT0, OUT1 = 78.0, 97.0
o = TOTAL - (OUT1 - OUT0)
BEAT = .71982; ST = 6.6 + ((78.0 - o - 6.6) % BEAT)             # start on the beat grid the ending lands on
add('bed', M, 0, MG, ss=ST, dur=o + .75, fin=.15, fout=.75); add('bed', M, o, MG, ss=OUT0, dur=OUT1 - OUT0, fin=.75, fout=1.0)
fx = lambda n, at, g, **k: add('fx', os.path.join(S, n), at, g, **k)
for d in TJ['papi']: fx('s_boing.mp3', d['at'] - .05, .26)
for k in ('THREE', 'TWO', 'ONE'): fx('s_beep.mp3', C[k] - .02, .2)
fx('s_ding.mp3', C['PRICE'], .24)
for k in ('SAME', 'PLAT', 'PRICES', 'YES', 'NO', 'C46', 'C52', 'C98', 'COSTS', 'THOUS', 'PRE', 'PERS', 'MIN', 'GUAR', 'CLAIM', 'BTN'): fx('s_pop.mp3', C[k] - .03, .22)
for k in ('GAPQ', 'P2', 'P3', 'TC', 'NOW4', 'P5', 'P6', 'PRE', 'P7', 'CTA'): fx('s_whoosh.mp3', C[k] - .22, .22)
for k in ('GAP1', 'DOLLAR', 'NOBODY', 'K1', 'LEARN', 'DECIDE'): fx('s_boom.mp3', C[k] - .04, .17)
for k in ('FIND', 'CHECK', 'ACT'): fx('s_ding.mp3', C[k], .2)
fx('s_zip.mp3', C['TOG'] - .05, .2); fx('s_zip.mp3', C['GAP4'] - .1, .22); fx('s_sweep.mp3', C['AI'] - .2, .16); fx('s_swish.mp3', C['STEP'] - .1, .2)
fx('s_ding.mp3', C['DOLLAR'] + .05, .2)
for j in range(4): fx('s_pop.mp3', C['BTN'] + .35 + j * .07, .14)
add('fx', os.path.join(W, 'clips', 'cinema.mp4'), 0, .3, dur=6.4, fin=.05, fout=1.2)
add('fx', os.path.join(W, 'clips', 'record.mp4'), C['REC'] - .1, .22, dur=C['TC'] - C['REC'], fin=.05, fout=.6)
def busmix(name, extra=''):
    labs = [f.rsplit('[', 1)[1][:-1] for f in buses[name]]
    return ';'.join(buses[name]) + ';' + ''.join(f'[{l}]' for l in labs) + f'amix=inputs={len(labs)}:normalize=0:duration=longest{extra}[{name}]'
fc = ';'.join([
    busmix('voice', ',highpass=f=70,equalizer=f=150:t=q:w=1:g=2,equalizer=f=400:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.5:g=2,acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=2'),
    busmix('bed'), busmix('fx'), '[voice]asplit=2[vo][k0]', f'[k0]apad=whole_dur={TOTAL}[key]',
    '[bed][key]sidechaincompress=threshold=0.03:ratio=3.5:attack=15:release=350:knee=4:makeup=1[bedd]',
    f'[vo][bedd][fx]amix=inputs=3:normalize=0:duration=longest,apad=whole_dur={TOTAL},atrim=0:{TOTAL},asetpts=PTS-STARTPTS[pre]'])
cmd = ['ffmpeg', '-v', 'error', '-y']
for p in ins: cmd += ['-i', p]
tmp = os.path.join(W, f'mix-pre-{VAR}.wav')
subprocess.run(cmd + ['-filter_complex', fc, '-map', '[pre]', '-ac', '2', '-ar', '48000', tmp], check=True)
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', ln, '-ar', '48000', os.path.join(W, f'mix-{VAR}.wav')], check=True)
print(f'mix-{VAR}.wav', len(ins), 'layers; before', j['input_i'], 'LUFS, peak', j['input_tp'])
