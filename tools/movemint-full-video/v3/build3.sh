#!/bin/bash
# v2 build, QA rounds (30 Nov 2026). Steps: card | gfx | comp | join | wa | all.  Run from anywhere.
#   card: frames hidden under a graphic point at the last real frame; temporal denoise only (no spatial smoothing, so skin keeps its texture)
#   gfx:  every graphic, 2 workers each (GFX="a b" for some)
#   comp: the main part in 3 pieces at once (video only), joined without re-encoding
#   join: main part + MTG's approved signature ending: the main part has already faded to a bare background, so the ending fades in
#         over nothing (QA round 2); its first word at full level (only the main side fades), AAC without TNS (no codec clicks),
#         the ending's colours converted through RGB (exact), level 4.1 / 4 refs for older phones, even keyframe quality (no 2 s pulse);
#         sound from v3/main_mix.wav (encoded once), the ending's last hit faded and its end card held 0.5 s; BT.709, a keyframe every 2 s;
#         QA round 3: the crossfade sits on the frame grid (picture and sound start the ending together), keyframes barely differ
set -e
cd /tmp/claude-0/-home-user/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/fv
export NODE_PATH=$(npm root -g)
step=${1:-all}
T=$(python3 -c "import json;print(json.load(open('tl.json'))['T'])")
if [[ $step == all || $step == card ]]; then
  python3 - <<'PY'
import json, os, math
E = json.load(open('edl.json')); N = int(round(E['T'] * 30)); last = None; linked = 0
for n in range(N):
    p = f'v3/card/c{n:05d}.jpg'
    if os.path.exists(p): last = p; continue
    if last is None: raise SystemExit('first card frame missing')
    os.link(last, p); linked += 1
print('card frames', N, 'linked under graphics', linked)
PY
  ffmpeg -v error -y -framerate 30 -i v3/card/c%05d.jpg -vf "hqdn3d=0:0:2.2:2.2" -c:v libx264 -preset medium -crf 11 -pix_fmt yuv444p v3/card_talk.mp4
  echo "card $(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 v3/card_talk.mp4) frames"
fi
if [[ $step == all || $step == gfx ]]; then
  mkdir -p v2/g/out
  for s in ${GFX:-pump spell fees comm tick assets drops burn wallet updown sell chain start tell}; do
    rm -rf v2/g/fr_$s; for w in 0 1; do node v2/g/r.js $s frames v2/g/fr_$s $w 2 > v2/g/r_${s}_$w.log 2>&1 & done; wait
    ffmpeg -v error -y -framerate 30 -i v2/g/fr_$s/f%05d.jpg -c:v libx264 -preset medium -crf 12 -pix_fmt yuv444p v2/g/out/$s.mp4 && echo "gfx $s $(ls v2/g/fr_$s | wc -l)"
    rm -rf v2/g/fr_$s
  done
fi
if [[ $step == all || $step == comp ]]; then
  A=$(python3 -c "print(round(int($T*30/3)/30,4))"); B=$(python3 -c "print(round(int(2*$T*30/3)/30,4))")
  rm -f v3/main_p0.mp4 v3/main_p1.mp4 v3/main_p2.mp4                         # never join an old part (QA round 3)
  python3 v3/comp3.py 0 $A v3/main_p0.mp4 > v3/comp_p0.log 2>&1 & P0=$!
  python3 v3/comp3.py $A $B v3/main_p1.mp4 > v3/comp_p1.log 2>&1 & P1=$!
  python3 v3/comp3.py $B $T v3/main_p2.mp4 > v3/comp_p2.log 2>&1 & P2=$!
  wait $P0 && wait $P1 && wait $P2 || { echo "a compositor part failed: see v3/comp_p*.log"; exit 1; }
  printf "file 'main_p0.mp4'\nfile 'main_p1.mp4'\nfile 'main_p2.mp4'\n" > v3/parts.txt
  ffmpeg -v error -y -f concat -safe 0 -i v3/parts.txt -map 0:v -c copy -movflags +faststart v3/main.mp4
  NM=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 v3/main.mp4); NW=$(python3 -c "print(int(round($T*30)))")
  echo "main $NM frames (want $NW)"; [[ $NM == $NW ]] || exit 1
fi
if [[ $step == all || $step == join ]]; then
  TF=$(python3 -c "print(round(round($T*30)/30,4))")                         # the main part's real length on the frame grid (QA round 3)
  OFF=$(python3 -c "print(round($TF-0.35,4))"); ED=$(ffprobe -v error -show_entries format=duration -of csv=p=0 ending.mp4)
  FO=$(python3 -c "print(round($ED-0.26,3))")
  ffmpeg -v error -y -i v3/main.mp4 -i ending.mp4 -i v3/main_mix.wav -filter_complex \
    "[1:v]scale=in_color_matrix=bt601:in_range=tv,format=gbrp,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,tpad=stop_mode=clone:stop_duration=0.5,setpts=PTS-STARTPTS[e];\
     [0:v]format=yuv420p,setpts=PTS-STARTPTS[m];[m][e]xfade=transition=fade:duration=0.35:offset=$OFF,format=yuv420p[v];\
     [2:a]atrim=end=$TF,asetpts=PTS-STARTPTS[ma];[1:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.02,afade=t=out:st=$FO:d=0.26,apad=pad_dur=0.5[ea];\
     [ma][ea]acrossfade=d=0.35:c1=tri:c2=nofade[a]" \
    -map "[v]" -map "[a]" -c:v libx264 -preset slow -crf 17 -r 30 -g 60 -keyint_min 30 -refs 4 -level:v 4.1 -x264-params ipratio=1.05:pbratio=1.10 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
    -c:a aac -aac_tns 0 -b:a 256k -ar 48000 -movflags +faststart v2/MoveMint-Explained-Full-Video-MTG-v2.mp4
  ffprobe -v error -show_entries format=duration,size -of csv=p=0 v2/MoveMint-Explained-Full-Video-MTG-v2.mp4
fi
if [[ $step == all || $step == wa ]]; then                                   # a WhatsApp-sized edition (720 x 1280, under about 100 MB)
  ffmpeg -v error -y -i v2/MoveMint-Explained-Full-Video-MTG-v2.mp4 -vf "scale=720:1280:flags=lanczos" -c:v libx264 -preset slow -crf 23 \
    -maxrate 1.3M -bufsize 2.6M -profile:v high -level:v 3.1 -pix_fmt yuv420p -g 60 -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
    -color_range tv -c:a aac -aac_tns 0 -b:a 128k -ar 48000 -movflags +faststart v2/MoveMint-Explained-Full-Video-MTG-v2-WhatsApp.mp4
  ffprobe -v error -show_entries format=duration,size -of csv=p=0 v2/MoveMint-Explained-Full-Video-MTG-v2-WhatsApp.mp4
fi
echo BUILD_DONE $step
