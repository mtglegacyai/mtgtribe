#!/bin/bash
# finish.sh FILM NAME: join the frames with the sound (Full HD and a smaller file), then the checks. WORK is outside the repo.
cd "$(dirname "$0")/.."; F=$1; N=$2; W=/tmp/claude-0/s/959322630844/scratchpad/rm/$F; set -e
python3 kit3d/mix.py $F join $W site $W/fr $W/$N-1080p.mp4
ffmpeg -v error -y -i $W/$N-1080p.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -preset medium -crf 23 -c:a aac -b:a 128k -movflags +faststart $W/$N.mp4
ls -la $W/*.mp4; ffprobe -v error -show_entries stream=codec_type,duration,nb_frames -of csv=p=0 $W/$N-1080p.mp4
ffmpeg -hide_banner -i $W/$N-1080p.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):" & ffmpeg -hide_banner -i $W/$N.mp4 -vf "blackdetect=d=0.1:pix_th=0.05,freezedetect=n=0.0003:d=0.6" -an -f null - 2>&1 | grep -E "black_start|freeze_start" || true; wait
