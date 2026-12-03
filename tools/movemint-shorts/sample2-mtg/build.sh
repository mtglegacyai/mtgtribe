set -e
cd /tmp/claude-0/-home-user/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/mmshort3
rm -rf stage/av frames && mkdir -p stage/av
ffmpeg -v error -y -i avatar.mp4 -q:v 2 stage/av/f%05d.jpg
AVN=$(ls stage/av | wc -l); python3 gen_tl.py $AVN; python3 mix.py
N=$(python3 -c "import json;print(int(round(json.load(open('mixcues.json'))['T']*25)))")
curl -s -o /dev/null 127.0.0.1:8798/ || (python3 -m http.server 8798 --bind 127.0.0.1 >/dev/null 2>&1 &) ; sleep 1
export NODE_PATH=$(npm root -g)
for i in 0 1 2 3; do a=$((i*N/4)); b=$(((i+1)*N/4)); node render.js range $a $b $PWD/frames > r$i.log 2>&1 & done; wait
cat r*.log
ffmpeg -v error -y -framerate 25 -i frames/f%05d.jpg -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -profile:v high -movflags +faststart -c:a aac -b:a 192k -shortest MoveMint-Short-Sample-2-MTG.mp4
ffprobe -v error -show_entries format=duration,size -of compact MoveMint-Short-Sample-2-MTG.mp4
