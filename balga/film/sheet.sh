#!/bin/bash
# sheet.sh NAME PER WIDTH SPP SHOT...   PER evenly spaced small frames of every shot -> test/an/NAME.jpg (4 at a time)
cd "$(dirname "$0")/.."; N=$1; K=$2; W=$3; S=$4; shift 4; PY=../.venv/bin/python; rm -rf test/an/$N; mkdir -p test/an/$N
for s in "$@"; do read a b < <($PY -c "import sys;sys.path.insert(0,'film');from bclock import *;print(*shot('$s'))"); st=$(( (b-a-1)/(K-1) )); [ $st -lt 1 ] && st=1; echo "$s $a $((a+st*(K-1)+1)) $st"; done | xargs -P 4 -L1 sh -c "$PY -W ignore film/film.py \$0 \$1 \$2 \$3 $W $S test/an/$N/\$0 > test/an/$N/\$0.log 2>&1"
grep -hE "^[A-Za-z]*Error|line [0-9]+, in" test/an/$N/*.log
$PY - $N $K "$@" <<'P'
import sys,glob; from PIL import Image,ImageDraw
n,k,S=sys.argv[1],int(sys.argv[2]),sys.argv[3:]; F=[sorted(glob.glob(f'test/an/{n}/{s}/[0-9]*.png')) for s in S]; F=[f for f in F if f]
if F:
    w,h=Image.open(F[0][0]).size; two=len(F)>3; C=2 if two else 1; R=-(-len(F)//C); im=Image.new('RGB',(C*k*(w+3)+(C-1)*12,R*(h+3)))
    for r,f in enumerate(F):
        for c,p in enumerate(f[:k]): q=Image.open(p).convert('RGB'); ImageDraw.Draw(q).text((4,4),p.split('/')[-2]+' '+p[-8:-4],fill='white'); im.paste(q,((r%C)*(k*(w+3)+12)+c*(w+3),(r//C)*(h+3)))
    im.save(f'test/an/{n}.jpg',quality=90); print(im.size)
P
