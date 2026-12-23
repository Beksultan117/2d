#!/bin/bash
# stills.sh NAME WIDTH COLS frame frame ...   contact sheet test/NAME.jpg, 4 processes
cd "$(dirname "$0")/.."; N=$1; W=$2; K=$3; shift 3; rm -rf "test/$N"; mkdir -p "test/$N"; A=("$@")
for p in 0 1 2 3; do s=""; for ((i=p;i<${#A[@]};i+=4)); do s="$s,${A[i]}"; done; [ -n "$s" ] && (timeout 280 ${PY:-../.venv/bin/python} -W ignore film/main.py "test/$N" "${s:1}" $W ${SPP:-6} 1 > "test/$N.$p.log" 2>&1 &) ; done
sleep 2; while pgrep -f "film/main.py test/$N " >/dev/null; do sleep .5; done
grep -hE "^F|Error|line [0-9]+, in s" test/$N.?.log | grep -v "EGL\|CUEW\|library" | sort -k3; ffmpeg -v error -y -pattern_type glob -i "test/$N/*.png" -vf "tile=${K}x$(( (${#A[@]}+K-1)/K ))" -frames:v 1 -q:v 2 test/$N.jpg
