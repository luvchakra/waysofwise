#!/bin/bash
# Caption-safe re-render of finished Ways of Science episodes (thread "Fix captions cut off on the left").
# usage: bash run.sh 9 10 11      -> writes /mnt/project-files/ways-of-science/caption-fix/out/wosNN.mp4
# Fresh container: unpacks the patched framework to /home/claude/fw and runs setup.sh once.
set -eo pipefail
P=/mnt/project-files/ways-of-science
if [ ! -d /home/claude/fw ]; then
  mkdir -p /home/claude && tar xzf $P/caption-fix/fw.tgz -C /home/claude
  (cd /home/claude/fw && bash setup.sh && pip install -q praat-parselmouth)
fi
cp $P/caption-fix/fix_ep.py /home/claude/fix_ep.py
cp $P/caption-fix/edge_all/*.mp3 /home/claude/fw/edge_cache/ 2>/dev/null || true   # Tara clips fetched for eps 12,13,14,21,24,29
mkdir -p $P/caption-fix/out /home/claude/fixed
cd /home/claude/fw
for n in "$@"; do
  nn=$(printf %02d $((10#$n)))
  [ -s $P/caption-fix/out/wos$nn.mp4 ] && { echo "wos$nn already done"; continue; }
  st=$(grep -l '^EP *=' stories/ep${nn}_*.py | head -1)
  python3 /home/claude/fix_ep.py $st $P/ep$nn/wos$nn.mp4 /home/claude/fixed/wos$nn.mp4 $(nproc) 2>&1 | grep --line-buffered -v parselmouth
  cp /home/claude/fixed/wos$nn.mp4 $P/caption-fix/out/wos$nn.mp4.part && mv $P/caption-fix/out/wos$nn.mp4.part $P/caption-fix/out/wos$nn.mp4
  echo "saved wos$nn"
done
