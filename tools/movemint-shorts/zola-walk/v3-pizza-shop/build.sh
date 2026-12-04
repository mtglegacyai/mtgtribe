set -e
cd "$(dirname "$0")"
rm -rf frames
python3 stage/build_stage.py
AVN=$(ls stage/av/ | wc -l); python3 gen_tl.py $AVN; python3 mix.py
N=$(python3 -c "import json;print(int(round(json.load(open('mixcues.json'))['T']*25)))")
curl -s -o /dev/null 127.0.0.1:8801/ || (python3 -m http.server 8801 --bind 127.0.0.1 >/dev/null 2>&1 &) ; sleep 1
export NODE_PATH=$(npm root -g)
for i in 0 1 2 3; do a=$((i*N/4)); b=$(((i+1)*N/4)); node render.js range $a $b $PWD/frames > r$i.log 2>&1 & done; wait
cat r*.log
ffmpeg -v error -y -framerate 25 -i frames/f%05d.jpg -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -profile:v high -movflags +faststart -c:a aac -b:a 192k -shortest MoveMint-Zola-Pizza-Shop.mp4
ffprobe -v error -show_entries format=duration,size -of compact MoveMint-Zola-Pizza-Shop.mp4
