#!/bin/bash
# join.sh FRAMEDIR OUT.mp4 [LASTFRAME] : post in 8 pieces, 4 at a time, then the sound
set -e; cd "$(dirname "$0")/.."; PY=../.venv/bin/python; D=$1; O=$2; N=${3:-2172}; T=parts; mkdir -p $T; rm -f $T/p*.mp4 $T/l.txt
for k in 0 1 2 3 4 5 6 7; do echo "$D $T/p$k.mp4 $((N*k/8)) $((N*(k+1)/8))"; echo "file p$k.mp4" >> $T/l.txt; done | xargs -P 4 -L1 $PY film/bpost.py
ffmpeg -v error -y -f concat -safe 0 -i $T/l.txt -i audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart $O; ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 $O
