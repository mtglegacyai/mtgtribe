set -e
W=/tmp/claude-0/-home-user/2f6306cd-148f-5a9e-a7cd-2330982fe3a7/scratchpad/p3; D=/home/user/mtgtribe/tools/youtube-thumbnails/prenet-official
for x in teaser:prenet-teaser-1080p.mp4:Teaser intro:prenet-intro-1080p.mp4:Intro how:prenet-how-it-works.mp4:How-It-Works; do
  k=${x%%:*}; r=${x#*:}; f=${r%%:*}; n=${r#*:}; src=$W/src/$f
  # the vertical post: the frame, the wide video in its band
  ffmpeg -v error -y -loop 1 -i $D/$k/frame-9x16.png -i $src -filter_complex "[1:v]scale=1080:608:flags=lanczos,setsar=1[v];[0:v][v]overlay=0:700:shortest=1,format=yuv420p[o]" -map "[o]" -map 1:a -c:v libx264 -preset medium -crf 20 -r 30 -c:a aac -b:a 160k -movflags +faststart $W/out/PRENET-$n-9x16.mp4
  # the 59 second status cut: the opening, then the last 5 seconds (the ending), joined with a short fade
  d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $W/out/PRENET-$n-9x16.mp4); b=$(python3 -c "print(round($d-5,3))")
  ffmpeg -v error -y -t 54.5 -i $W/out/PRENET-$n-9x16.mp4 -ss $b -i $W/out/PRENET-$n-9x16.mp4 -filter_complex "[0:v]setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[a][b]xfade=transition=fade:duration=0.5:offset=54[v];[0:a]asetpts=PTS-STARTPTS[x];[1:a]asetpts=PTS-STARTPTS[y];[x][y]acrossfade=d=0.5[au]" -map "[v]" -map "[au]" -c:v libx264 -preset medium -crf 21 -c:a aac -b:a 160k -movflags +faststart $W/out/PRENET-$n-Status-59s.mp4
done
for f in $W/out/*.mp4; do printf "%s " $(basename $f); ffprobe -v error -show_entries format=duration,size -of csv=p=0 $f; done
