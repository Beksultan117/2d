#!/bin/bash
# renders the film on 4 cores, one process per core; frames that already exist are skipped
# usage: anim.sh OUT WIDTH SAMPLES STEP FIRST END     final: ./anim.sh ../frames 810 6 1 0 658
cd "$(dirname "$0")"; PY=${PY:-../../.venv/bin/python}
for k in 0 1 2 3; do $PY -W ignore main.py $1 "$(( $5 + k*$4 )):$6:$(( 4*$4 ))" $2 $3 1 > $1.log$k 2>&1 & done; wait; echo finished
