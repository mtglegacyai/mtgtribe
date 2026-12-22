# A (new, 0 to 18.0 s) + B (full render, 18.0 to 36.8 s) + C (new, 36.8 to 43.72 s) + D (full render, 43.72 to 49.72 s) + E (new, the last line)
# Each piece gets its own virtual camera; the joins fall on scene changes. Output: ../mmshort3/stage/av/fNNNNN.jpg at 25 fps.
set -e
cd /tmp/claude-0/-home-user/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/mmshort4
cut() { ffmpeg -v error -y -i "$1" -vf "select='between(n\,$2\,$3)',setpts=N/25/TB" -an -c:v libx264 -crf 10 -preset fast "$4"; }
cut A.mp4 0 449 pA.mp4
cut full.mp4 450 919 pB.mp4
cut C.mp4 0 172 pC.mp4
cut full.mp4 1093 1242 pD.mp4
cut E.mp4 0 99999 pE.mp4
rm -rf seq && mkdir seq; n=0
for p in pA pB pC pD pE; do rm -rf r_$p; python3 reframe.py $p.mp4 r_$p 230 670 2>&1 | grep -v WARN; for f in $(ls r_$p | sort); do n=$((n+1)); mv r_$p/$f seq/$(printf 'f%05d.jpg' $n); done; done
echo total $n
rm -rf ../mmshort3/stage/av && mv seq ../mmshort3/stage/av
