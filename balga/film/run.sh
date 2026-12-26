#!/bin/bash
# run.sh OUT WIDTH SPP [SHOT ...]    renders the film (or some shots) in pieces, 4 at a time ; finished frames are skipped, so it can be restarted
cd "$(dirname "$0")/.."; PY=../.venv/bin/python; O=$1; W=$2; S=$3; shift 3; mkdir -p $O
$PY - "$@" <<'P' | xargs -P 4 -L1 sh -c "$PY -W ignore film/film.py \$0 \$1 \$2 1 $W $S $O >> $O/\$0.log 2>&1"
import sys; sys.path.insert(0,'film'); from bclock import *
for n,_ in SHOTS:
    if len(sys.argv)>1 and n not in sys.argv[1:]: continue
    a,b=shot(n); k=max(1,round((b-a)/34)); [print(n,a+(b-a)*i//k,a+(b-a)*(i+1)//k) for i in range(k)]
P
echo finished
