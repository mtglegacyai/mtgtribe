#!/bin/bash
cd /tmp/claude-0/-home-user/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/fv
N=$(python3 -c "import json;print(int(round(json.load(open('edl.json'))['T']*30)))")
A=$((N/3)); B=$((2*N/3))
THREADS=1 python3 v3/card3.py run 0 $A > v3/card_0.log 2>&1 &
THREADS=1 python3 v3/card3.py run $A $B > v3/card_1.log 2>&1 &
THREADS=1 python3 v3/card3.py run $B $N > v3/card_2.log 2>&1 &
wait
echo ALLCARD $(ls v3/card | wc -l)
