#!/bin/bash
# one.sh epNN : add source card to the master, save new master, then make the gallery encode
ep=$1; cd /home/claude/retro
m=$(ls /mnt/project-files/whisker-reels/${ep}-*.mp4 | head -1)
base=$(basename "$m" .mp4); base=${base%-v2}
[ -f out/$ep.mp4 ] || python3 retro.py $ep "$m" out/$ep.tmp.mp4 > log/$ep.txt 2>&1 && mv out/$ep.tmp.mp4 out/$ep.mp4
grep -q OK log/$ep.txt || { echo "$ep RETRO FAILED"; exit 1; }
true
cd /home/claude/reels/g2 && [ -f $ep.mp4 ] || /home/claude/reels/enc.sh /home/claude/retro/out/$ep.mp4 $ep > /dev/null 2>&1
[ -f /home/claude/reels/g2/$ep.mp4 ] && echo "$ep done $(cat /home/claude/retro/log/$ep.txt)" || echo "$ep ENC FAILED"
