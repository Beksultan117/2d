#!/bin/bash
# join.sh FRAMEDIR OUT.mp4      4 pieces side by side (split at the cuts), then one file with the sound
cd "$(dirname "$0")/.."; PY=${PY:-../.venv/bin/python}; P=(0 193 476 720 1043); mkdir -p test/p; : > test/p/l.txt
for k in 0 1 2 3; do $PY film/post.py $1 test/p/$k.mp4 ${P[k]} ${P[k+1]} > test/p/$k.log 2>&1 & echo "file '$k.mp4'" >> test/p/l.txt; done; wait; grep -h "Error" test/p/?.log
ffmpeg -v error -y -f concat -safe 0 -i test/p/l.txt -i audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart -t 43.4583 $2 && ls -la $2
