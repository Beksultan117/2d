#!/bin/bash
# anim.sh OUT WIDTH SAMPLES STEP FIRST END     final: film/anim.sh frames 720 3 1 0 1043   (finished frames are skipped)
cd "$(dirname "$0")/.."; PY=${PY:-../.venv/bin/python}
for k in 0 1 2 3; do $PY -W ignore film/main.py $1 "$(( $5 + k*$4 )):$6:$(( 4*$4 ))" $2 $3 1 > $1.log$k 2>&1 & done; wait; echo finished
