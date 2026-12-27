#!/bin/bash
# bash farm.sh PAGE SECONDS OUT_DIR : every picture of a page's film, wide and tall, and its cover loop, by 3 workers. About 2 hours for 90 seconds in both shapes. Safe to start again: finished pictures are skipped
P=$1; N=$(python3 -c "print(int($2*30))"); F=$3; cd "$(dirname "$0")"; J=$F/jobs.txt; mkdir -p "$F"
{ echo "$P:COVER wide .83333 0 210 cov_wide"; echo "$P:COVER tall 1 0 210 cov_tall"; for s in "wide .83333 full_wide" "tall 1 full_tall"; do set -- $s; for ((a=0;a<N;a+=80)); do b=$((a+80)); ((b>N))&&b=$N; echo "$P $1 $2 $a $b $3"; done; done; } > "$J"
xargs -P 3 -L 1 bash -c 'nice -n 5 node render.js $0 $1 $2 range $3 $4 '"$F"'/$5 || nice -n 5 node render.js $0 $1 $2 range $3 $4 '"$F"'/$5' < "$J" && echo done > "$F/farm.done"
