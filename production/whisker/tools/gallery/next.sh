#!/bin/bash
# start encoding the next 4 inbox episodes that have no local encode yet
cd /home/claude/reels
python3 ingest.py pending | while read e m; do [ -f $e.mp4 ] || echo "$m $e"; done | head -4 > bn.txt
(nohup xargs -P4 -n2 ./enc.sh < bn.txt 2>&1 | grep -v "^\[\|Last message" >> bn.log &)
cut -d' ' -f2 bn.txt | tr '\n' ' '
