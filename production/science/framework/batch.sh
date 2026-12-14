#!/bin/bash
# Re-caption every finished Science episode: bash batch.sh 2 3 4 ...   (outputs in /tmp/sci/out, copies to project files)
cd /home/claude/fw2
P=/mnt/project-files/science-safe-zones/out
mkdir -p $P/clean /tmp/sci/out
for n in "$@"; do
  nn=$(printf %02d $((10#$n)))
  [ -s /tmp/sci/out/wos$nn.mp4 ] && { echo "wos$nn already done"; continue; }
  st=$(grep -l '^EP *=' stories/ep${nn}_*.py | head -1)
  python3 splice.py $st /tmp/sci/src/wos$nn.mp4 /tmp/sci/out 4 2>&1 | grep --line-buffered -v -i parselmouth
  [ -s /tmp/sci/out/wos$nn.mp4 ] && cp /tmp/sci/out/wos$nn.mp4 $P/ && cp /tmp/sci/out/clean/wos$nn.mp4 $P/clean/ && echo "saved wos$nn"
done
