"""The narrated soundtrack of "Everybody Sees The Game": python3 tools/parity-game/mix.py WORK
WORK holds voice.wav (MTG Master Voice V3, one request, pitch -1.5) and timeline.json (from timeline.py), a.mp4, c.mp4, d.mp4 (Kling 4.5 with
their own arena sound), snd/ (HeyGen catalog: m_b1923.wav, the epic orchestral sports track, and the effects). Writes WORK/mix.wav at
-15 LUFS, true peak -1 dB. No theme song (MTG: "no need for my theme music").

Three buses: the voice (warmth, presence, gentle compression), the bed (music, crowd, the shots' own sound) which ducks under the voice
by itself (sidechain), and the accents (buzzer, booms, pops, swish, clank) on top. The music: the track's build from MUSIC_OFF so its
silence lands on the freeze and its hit on "But not everybody sees the market"; then its build again, loop by loop on its own beat grid
(18.2 s, 28 beats at 92.3 bpm); its calm part under Papi's popcorn; and for the finale the same silence and hit again, so "Everybody sees
the game" sits in the silence and "Now, you see the market" lands on the hit. It plays on under the call to action to the last frame."""
import json, os, subprocess, sys

W = os.path.abspath(sys.argv[1]); S = os.path.join(W, 'snd')
SUF = '-' + os.environ['VARIANT'] if os.environ.get('VARIANT') else ''          # VARIANT=mtg: MTG's own cut (timeline-mtg.json -> mix-mtg.wav)
TLJ = json.load(open(os.path.join(W, f'timeline{SUF}.json'))); T = TLJ['T']; TOTAL = T['TOTAL']
buses = {'voice': [], 'bed': [], 'fx': []}
ins = []

def add(bus, path, at, gain=1.0, ss=0.0, dur=None, fin=0.0, fout=0.0, tempo=None):
    i = len(ins); ins.append(path)
    f = f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo'
    if ss or dur: f += f',atrim=start={ss:.3f}' + (f':duration={dur:.3f}' if dur else '') + ',asetpts=PTS-STARTPTS'
    if tempo: f += f',atempo={tempo}'
    if fin: f += f',afade=t=in:d={fin}'
    if fout and dur: f += f',afade=t=out:st={max(0, (dur / (tempo or 1)) - fout):.3f}:d={fout}'
    f += f',volume={gain},adelay={int(max(0, at) * 1000)}:all=1[s{i}]'
    buses[bus].append(f)

# the narration, line by line, where timeline.py put it
VT = json.load(open(os.path.join(W, 'mix.json'))).get('voice', 1.0) if os.path.exists(os.path.join(W, 'mix.json')) else 1.0   # a take's own
# level (Leo's take is about 2.5 dB hotter than MTG's: WORK/mix.json {"voice": 0.74} keeps the approved voice-to-arena balance)
for v in TLJ['voice']:
    v = dict(v, g=v.get('g', 1.0) * VT)
    add('voice', os.path.join(W, v.get('file', 'voice.wav')), v['at'], v.get('g', 1.0), ss=v['src'], dur=v['dur'], fin=0.02, fout=v.get('fo', 0.08))
    if v.get('lift') is not None:                   # the last sounds of a line ("ket" of market, "tion" of invitation) +5 dB, eased in over 60 ms
        buses['voice'][-1] = buses['voice'][-1].replace(f",volume={v.get('g', 1.0)},", f",volume={v.get('g', 1.0)}*(1+0.78*clip((t-{v['lift']})/0.06\\,0\\,1)):eval=frame,", 1)

# the music
m = os.path.join(S, 'm_b1923.wav'); OFF = T['MUSIC_OFF']; BEAT = 28.43        # a beat of the track near its calm part
G = T.get('MUSIC_GAP', 0.0)                                                     # the quiet break held longer, so the line before the hit is heard in full
if G > 0.01:
    b_at = T['HIT'] - (22.43 - 21.45)                                           # the second half starts inside the break's soft tail (-34 dB) ...
    if b_at + 0.3 <= 22.3 - OFF:                                                # a short hold: the first half runs into it (MTG's takes)
        add('bed', m, 0.0, 0.78, ss=OFF, dur=b_at + 0.3, fin=0.2, fout=0.3)
    else:                                                                       # a long hold (Leo, 1.55 s): the first half stops in the soft
        a_len = 21.9 - OFF; add('bed', m, 0.0, 0.78, ss=OFF, dur=a_len, fin=0.2, fout=0.3)   # tail, never on the hit, and soft
        t_ = a_len - 0.3                                                        # pieces of that tail bridge the gap, each crossfaded
        while t_ < b_at:
            add('bed', m, t_, 0.78, ss=21.0, dur=0.9, fin=0.3, fout=0.3); t_ += 0.6
    add('bed', m, b_at, 0.78, ss=21.45, dur=BEAT - 21.45 + 0.3, fin=0.3, fout=0.5)   # ... crossfaded, the hit on T['HIT']
else:
    add('bed', m, 0.0, 0.78, ss=OFF, dur=BEAT - OFF + 0.3, fin=0.2, fout=0.5)
a_end = BEAT - OFF + G
LOOP = (0.12, 18.32); t = a_end; calm_at = T['E'] - 2.0
while t < calm_at:
    d = min(LOOP[1] - LOOP[0], calm_at - t + 0.8)
    add('bed', m, t, 0.7, ss=LOOP[0], dur=d + 0.3, fin=0.3, fout=0.6)
    t += LOOP[1] - LOOP[0]
add('bed', m, calm_at, 0.95, ss=28.2, dur=T['END'] - calm_at + 0.6, fin=0.8, fout=0.6)
X = 22.43 - (T['NOW'] - T['END'])                                               # the finale: its hit on "Now"
if X + (TOTAL - T['END']) <= 37.6:
    add('bed', m, T['END'], 0.85, ss=X, dur=TOTAL - T['END'], fin=0.4, fout=1.6)
else:                                              # a longer ending (the cut on his page, 19 Dec 2026): the track fades out by itself at 38 s,
    a_len = 37.0 - X                                # so the finale runs to 37.0 s and its calm bars (29.2 to 37.0 s, 12 beats) carry on, crossfaded,
    add('bed', m, T['END'], 0.85, ss=X, dur=a_len + 0.6, fin=0.4, fout=0.6)   # to the last frame
    t_ = T['END'] + a_len
    while t_ < TOTAL - 0.05:
        last = t_ + 7.8 >= TOTAL
        add('bed', m, t_, 0.85, ss=29.2, dur=(TOTAL - t_) if last else 8.4, fin=0.6, fout=1.6 if last else 0.6); t_ += 7.8

# the crowd and the shots' own sound
add('bed', os.path.join(W, 'a.mp4'), 0.0, 1.0, dur=4.83, tempo=T['A_RATE'], fout=0.3)
add('bed', os.path.join(S, 's_stadium.mp3'), 0.0, 0.5, dur=T['FZ'], fin=0.3, fout=0.3)
add('bed', os.path.join(W, 'c.mp4'), T['IN'], 1.1, ss=0.2, dur=T['F'] - T['IN'], fout=0.1)
add('bed', os.path.join(S, 's_cheer.mp3'), T['F'], 0.55, ss=1.2, dur=T['REW'] - T['F'], fin=0.1, fout=0.08)
add('bed', os.path.join(W, 'd.mp4'), T['MISS'], 1.1, ss=0.2, dur=T['SPLIT'] - T['MISS'], fout=0.2)
add('bed', os.path.join(W, 'c.mp4'), T['SPLIT'], 0.55, ss=1.0, dur=T['DIM'] - T['SPLIT'] + 0.6, fout=0.6)
add('bed', os.path.join(W, 'd.mp4'), T['SPLIT'], 0.55, ss=0.7, dur=T['DIM'] - T['SPLIT'] + 0.6, fout=0.6)
add('bed', os.path.join(S, 's_cheer.mp3'), T['M1'], 0.2, ss=3.0, dur=T['M2'] - T['M1'], fin=0.4, fout=0.5)
add('bed', os.path.join(S, 's_stadium.mp3'), T['E'], 0.16, ss=4.0, dur=T['END'] - T['E'] + 0.4, fin=0.4, fout=0.5)

# the accents
fx = lambda name, at, g: add('fx', os.path.join(S, name), at, g)
fx('s_buzzer.mp3', T['BUZZ'], 0.5)
fx('s_whoomp.mp3', T['FZ'] - 2.405, 0.62)
fx('s_boom.mp3', T['FZ'], 0.5)
for k_ in ('PM1', 'PM2', 'PM3'): fx('s_pop.mp3', T[k_], 0.32)
for k_ in ('BA', 'BB', 'S1', 'S2'): fx('s_pop.mp3', T[k_], 0.42)
fx('s_beep.mp3', T['S3'], 0.4)
fx('s_swish.mp3', T['IN'] + 1.35, 0.45)
fx('s_burst.mp3', T['F'] - 0.1, 0.7)
add('fx', os.path.join(S, 's_rewind.mp3'), T['REW'], 0.55, ss=1.1, dur=T['MISS'] - T['REW'], fout=0.05)
fx('s_clank.mp3', T['MISS'] + 0.83, 0.4)
fx('s_sweep.mp3', T['SCAN'], 0.28); fx('s_beep.mp3', T['FOUND'], 0.42)
for k_ in ('STEP2', 'STEP3'): fx('s_pop.mp3', T[k_], 0.36)
fx('s_pop.mp3', T['CLOSE'], 0.32)
fx('s_boom.mp3', T['END'], 0.36)
for i in range(4): fx('s_pop.mp3', T['END'] + 0.15 + i * 0.08, 0.25)
fx('s_pop.mp3', T['CTA'], 0.45)
if 'GO' in T:                                       # MTG's cut: the four fingers fly in on "Go", each one lands with a soft pop
    fx('s_swish.mp3', T['GO'] - 0.05, 0.4)
    for i in range(4): fx('s_pop.mp3', T['GO'] + 0.3 + i * 0.07, 0.2)
if 'INV' in T: fx('s_pop.mp3', T['INV'] + 0.05, 0.3)                          # BY INVITATION ONLY stamps in on "invitation"
if 'MIN' in T: fx('s_pop.mp3', T['MIN'] + 0.05, 0.3)                          # the cut on his page: the minimum pops in on "minimum"
fx('s_boom.mp3', T['NOW'], 0.42)

def busmix(name, extra=''):
    labs = [f.rsplit('[', 1)[1][:-1] for f in buses[name]]
    return ';'.join(buses[name]) + ';' + ''.join(f'[{l}]' for l in labs) + f'amix=inputs={len(labs)}:normalize=0:duration=longest{extra}[{name}]'
fc = ';'.join([
    busmix('voice', ',highpass=f=70,equalizer=f=140:t=q:w=1:g=2.5,equalizer=f=400:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.5:g=2,'
                    'acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=2,volume=1.25'),
    busmix('bed', ',volume=1.25'), busmix('fx'),         # +2 dB: the arena as loud as the approved cut, now that the ducking holds through word endings
    '[voice]asplit=3[vo][k0][k1]',                      # the ducking also hears the voice 0.3 s late: it holds through a soft ending, then lets go
    '[k1]adelay=300:all=1,volume=0.8[k2]', f'[k0][k2]amix=inputs=2:normalize=0:duration=longest,apad=whole_dur={TOTAL}[key]',   # the key lasts to the end: the ducked bed
    # stopped with the last word before (18 Dec 2026: the music cut out about 3 s early, under the held end card)
    '[bed][key]sidechaincompress=threshold=0.025:ratio=4.5:attack=12:release=420:knee=4:makeup=1[bedd]',
    f'[vo][bedd][fx]amix=inputs=3:normalize=0:duration=longest,atrim=0:{TOTAL},asetpts=PTS-STARTPTS[pre]'])
if os.environ.get('STEMS'):                         # STEMS=1: also write the voice and the ducked bed alone, to check the balance
    stem = fc.replace('[vo][bedd][fx]amix', '[vo]asplit=2[vo1][vo2];[bedd]asplit=2[bd1][bd2];[vo1][bd1][fx]amix') + ';[vo2]anull[vs];[bd2]anull[bs]'
    cmd0 = ['ffmpeg', '-v', 'error', '-y']
    for p_ in ins: cmd0 += ['-i', p_]
    subprocess.run(cmd0 + ['-filter_complex', stem, '-map', '[vs]', os.path.join(W, f'stem-voice{SUF}.wav'), '-map', '[bs]', os.path.join(W, f'stem-bed{SUF}.wav'),
                           '-map', '[pre]', os.path.join(W, f'stem-pre{SUF}.wav')], check=True)
tmp = os.path.join(W, f'mix-pre{SUF}.wav')
cmd = ['ffmpeg', '-v', 'error', '-y']
for p in ins: cmd += ['-i', p]
subprocess.run(cmd + ['-filter_complex', fc, '-map', '[pre]', '-ac', '2', '-ar', '48000', tmp], check=True)
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', tmp, '-af', 'loudnorm=I=-15:TP=-1:LRA=11:print_format=json', '-f', 'null', '-'],
                   capture_output=True, text=True).stderr
j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
ln = (f"loudnorm=I=-15:TP=-1:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
      f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', ln, '-ar', '48000', os.path.join(W, f'mix{SUF}.wav')], check=True)
print(f'mix{SUF}.wav', len(ins), 'layers; before:', j['input_i'], 'LUFS, peak', j['input_tp'])
