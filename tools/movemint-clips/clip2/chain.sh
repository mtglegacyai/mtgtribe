#!/bin/bash
cd /tmp/claude-0/-home-user/00b6983c-e0d0-5204-be7b-036a9f362b07/scratchpad/clips/c2
until grep -q -E "UPDONE|Traceback" up.log; do sleep 5; done
python3 up.py > up2.log 2>&1                      # frames added by the re-cut
echo "card $(ls card | wc -l) raw $(ls raw | wc -l)"
python3 mix.py | tail -1
bash build.sh > build.log 2>&1; echo BUILD_EXIT $? >> build.log
python3 qa.py > qa.log 2>&1; echo QA_DONE >> qa.log
