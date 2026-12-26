#!/bin/bash
# stills.sh WIDTH SPP A B C ...    preview pictures test/s_X.png, four at a time
cd "$(dirname "$0")/.."; W=$1; N=$2; shift 2; printf "%s\n" "$@" | xargs -P 4 -I{} sh -c "timeout 550 ../.venv/bin/python -W ignore film/sets.py {} $W $N 1 > test/s_{}.log 2>&1"
for k in "$@"; do grep -hE "^S |^[A-Za-z]*Error|line [0-9]+, in s[A-Z]|line [0-9]+, in hall" test/s_$k.log; done
