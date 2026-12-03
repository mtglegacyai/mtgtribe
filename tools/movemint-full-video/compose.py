import json, subprocess
TL = json.load(open('tl.json')); T = TL['T']; G = TL['gr']; TT = TL['titles']; HE = TL['hookEnd']
PL = json.load(open('ov/pill.json'))['left']
ins = ['-i', 'talk.mov', '-i', 'main_mix.wav', '-f', 'lavfi', '-i', f'color=c=0x05211b:s=1080x1920:r=30:d={T}',
       '-loop', '1', '-i', 'ov/frame.png', '-loop', '1', '-t', f'{HE + 0.4}', '-i', 'ov/hook.png', '-loop', '1', '-i', 'ov/pill.png', '-loop', '1', '-i', 'ov/hand.png']
k = 7; f = ['[2:v][0:v]overlay=124:372:shortest=1[v0]']; last = 'v0'
for i, g in enumerate(G):
    D = g['t1'] - g['t0']; ins += ['-i', f"cut/{g['id']}.mp4"]
    f.append(f"[{k}:v]format=yuva420p,fade=t=in:st=0:d=0.2:alpha=1,fade=t=out:st={D - 0.2:.3f}:d=0.2:alpha=1,setpts=PTS-STARTPTS+{g['t0']:.3f}/TB[g{i}]")
    f.append(f"[{last}][g{i}]overlay=124:372:enable='between(t,{g['t0']:.3f},{g['t1']:.3f})':eof_action=pass[vg{i}]"); last = f'vg{i}'; k += 1
f.append(f"[{last}][3:v]overlay=0:0:format=auto[vf]"); last = 'vf'
for i, (s, d) in enumerate(TT):
    e = TT[i + 1][0] if i + 1 < len(TT) else T; D = e - s + 0.05; ins += ['-loop', '1', '-t', f'{D:.3f}', '-i', f'ov/t{i:02d}.png']
    f.append(f"[{k}:v]format=rgba,fade=t=in:st=0:d=0.22:alpha=1,fade=t=out:st={max(0.3, D - 0.18):.3f}:d=0.18:alpha=1,setpts=PTS-STARTPTS+{s:.3f}/TB[t{i}]")
    f.append(f"[{last}][t{i}]overlay=0:60:enable='between(t,{s:.3f},{e + 0.05:.3f})':eof_action=pass[vt{i}]"); last = f'vt{i}'; k += 1
f.append(f"[4:v]format=rgba,fade=t=out:st={HE - 0.3:.3f}:d=0.4:alpha=1[hk]")
f.append(f"[{last}][hk]overlay=0:0:enable='between(t,0,{HE + 0.4:.3f})':eof_action=pass[vh]")
f.append("[vh][5:v]overlay=0:250[vp]")
f.append(f"[vp][6:v]overlay=x='{PL - 100}+16*(0.5-0.5*cos(2*PI*t/0.8))':y=259:eval=frame[vhand]")
f.append("[vhand]subtitles=captions.ass:fontsdir=fonts,format=yuv420p[vout]")
open('compose_filter.txt', 'w').write(';\n'.join(f))
cmd = ['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex_script', 'compose_filter.txt', '-map', '[vout]', '-map', '1:a', '-t', f'{T:.3f}',
       '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', 'main.mp4']
json.dump(cmd, open('compose_cmd.json', 'w')); print('inputs', k, 'filter lines', len(f))
