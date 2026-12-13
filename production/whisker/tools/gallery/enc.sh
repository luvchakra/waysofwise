#!/bin/bash
# usage: enc.sh master.mp4 out_name   -> out_name.mp4 (1080x1920, <=30 MB), out_name.jpg poster
src=$1; out=$2
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$src")
br=$(python3 -c "print(min(2600, int(23*8*1024/$dur - 140)))")
vf="hqdn3d=3:3:6:6"
ffmpeg -y -loglevel error -i "$src" -vf $vf -c:v libx264 -preset medium -b:v ${br}k -pass 1 -passlogfile $out -an -f mp4 /dev/null
ffmpeg -y -loglevel error -i "$src" -vf $vf -c:v libx264 -preset medium -b:v ${br}k -pass 2 -passlogfile $out -c:a aac -b:a 128k -movflags +faststart $out.mp4
rm -f $out-0.log*
echo "$out $dur ${br}k $(stat -c %s $out.mp4)"
od=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $out.mp4)
python3 -c "import sys; sys.exit(0 if abs($od-$dur)<0.5 else 1)" || { echo "TRUNCATED $out $od vs $dur"; mv $out.mp4 $out.bad.mp4; exit 1; }
