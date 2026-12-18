"""The soundtrack of "Everybody Sees The Game" (no voice, no theme song): python3 tools/parity-game/mix.py WORK
WORK holds a.mp4, c.mp4, d.mp4 (Kling 4.5, with their own arena sound), snd/ (HeyGen catalog: m_b1923.wav, the epic orchestral
sports track, and the effects) and full/sfx.json (the stage's timeline). Writes WORK/mix.wav at -15 LUFS, true peak -1 dB.

The music starts 13.75 s into the track, so its one second of silence lands on the freeze (7.0) and its big hit on "Not everybody
sees the market." (8.68). Its calm part is played again from 29.2 s (a 1 s crossfade at 23.5) so it lasts to the end card, where
it fades out by itself."""
import json, os, subprocess, sys

W = os.path.abspath(sys.argv[1]); S = os.path.join(W, 'snd')
T = json.load(open(os.path.join(W, 'full', 'sfx.json')))['T']
TOTAL = T['TOTAL']
ins, parts = [], []

def add(path, at, gain=1.0, ss=0.0, dur=None, fin=0.0, fout=0.0, rate=None):
    """place path (from ss, for dur seconds) at timeline time at"""
    i = len(ins); ins.append(path)
    f = f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo'
    if rate: f += f',asetrate={int(48000 * rate)},aresample=48000'
    if ss or dur: f += f',atrim=start={ss}' + (f':duration={dur}' if dur else '') + ',asetpts=PTS-STARTPTS'
    if fin: f += f',afade=t=in:d={fin}'
    if fout and dur: f += f',afade=t=out:st={max(0, dur - fout)}:d={fout}'
    f += f',volume={gain},adelay={int(at * 1000)}:all=1'
    parts.append(f + f'[s{i}]')

m = os.path.join(S, 'm_b1923.wav')
add(m, 0.0, 0.5, ss=13.75, dur=24.5, fin=0.25, fout=1.0)                  # build, break, hit, calm
add(m, 23.5, 0.62, ss=29.2, dur=TOTAL - 23.5, fin=1.0)                    # the calm part again, to the end card
# 1. live
add(os.path.join(W, 'a.mp4'), 0.0, 1.0, dur=T['B'] + 0.12, fout=0.25)       # Kling's arena: the crowd rising
add(os.path.join(S, 's_stadium.mp3'), 0.0, 0.32, ss=2.0, dur=T['FZ'], fin=0.3, fout=0.2)
add(os.path.join(S, 's_buzzer.mp3'), 4.10, 0.5)                            # the shot clock hits 0.0
add(os.path.join(S, 's_whoomp.mp3'), T['FZ'] - 2.405, 0.62)                 # time slows into the freeze
# 2. the freeze and the market
add(os.path.join(S, 's_boom.mp3'), T['FZ'], 0.5)
for at in (T['BA'], T['BB'], T['S1'], T['S2']):
    add(os.path.join(S, 's_pop.mp3'), at, 0.45)
add(os.path.join(S, 's_beep.mp3'), T['S3'], 0.4)
# 3. the endings
add(os.path.join(W, 'c.mp4'), T['IN'], 1.1, ss=0.2, dur=T['F'] - T['IN'], fout=0.1)
add(os.path.join(S, 's_swish.mp3'), T['IN'] + 1.35, 0.45)
add(os.path.join(S, 's_burst.mp3'), T['F'] - 0.1, 0.7)
add(os.path.join(S, 's_cheer.mp3'), T['F'], 0.55, ss=1.2, dur=T['REW'] - T['F'], fin=0.1, fout=0.08)
add(os.path.join(S, 's_rewind.mp3'), T['REW'], 0.55, ss=1.1, dur=T['MISS'] - T['REW'], fout=0.05)
add(os.path.join(W, 'd.mp4'), T['MISS'], 1.1, ss=0.2, dur=T['SPLIT'] - T['MISS'], fout=0.2)
add(os.path.join(S, 's_clank.mp3'), T['MISS'] + 0.83, 0.4)
# 4. both at once, then calm
add(os.path.join(W, 'c.mp4'), T['SPLIT'], 0.55, ss=1.0, dur=T['DIM'] - T['SPLIT'] + 0.6, fout=0.6)
add(os.path.join(W, 'd.mp4'), T['SPLIT'], 0.55, ss=0.7, dur=T['DIM'] - T['SPLIT'] + 0.6, fout=0.6)
add(os.path.join(S, 's_cheer.mp3'), T['M1'], 0.18, ss=3.0, dur=T['M2'] - T['M1'], fin=0.4, fout=0.5)   # the fans celebrate, quietly
add(os.path.join(S, 's_sweep.mp3'), T['M2'] + 0.85, 0.3)                   # the scan finds the gap
add(os.path.join(S, 's_beep.mp3'), T['M2'] + 1.58, 0.45)
add(os.path.join(S, 's_pop.mp3'), T['M2'] + 1.8, 0.4)
add(os.path.join(S, 's_stadium.mp3'), T['E'], 0.14, ss=6.0, dur=T['END'] - T['E'] + 0.4, fin=0.4, fout=0.5)
# 5. the end card
add(os.path.join(S, 's_boom.mp3'), T['END'], 0.36)
for i in range(4):
    add(os.path.join(S, 's_pop.mp3'), T['END'] + 0.15 + i * 0.08, 0.25)
add(os.path.join(S, 's_pop.mp3'), T['END'] + 1.28, 0.45)

n = len(parts)
fc = ';'.join(parts) + ';' + ''.join(f'[s{i}]' for i in range(n)) + f'amix=inputs={n}:normalize=0:duration=longest,atrim=0:{TOTAL},asetpts=PTS-STARTPTS[pre]'
tmp = os.path.join(W, 'mix-pre.wav')
cmd = ['ffmpeg', '-v', 'error', '-y']
for p in ins: cmd += ['-i', p]
subprocess.run(cmd + ['-filter_complex', fc, '-map', '[pre]', '-ac', '2', '-ar', '48000', tmp], check=True)
# two-pass loudness to -15 LUFS, true peak -1 dB
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', tmp, '-af', 'loudnorm=I=-15:TP=-1:LRA=11:print_format=json', '-f', 'null', '-'],
                   capture_output=True, text=True).stderr
j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
ln = (f"loudnorm=I=-15:TP=-1:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
      f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', ln, '-ar', '48000', os.path.join(W, 'mix.wav')], check=True)
print('mix.wav', n, 'layers; before:', j['input_i'], 'LUFS, peak', j['input_tp'])
