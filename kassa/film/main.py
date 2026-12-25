# python main.py OUT "frames" WIDTH SPP THREADS     frames: 0:1043:4 or 57
import sys,os,time
out,fr,W,spp,th=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
import kassa as Z
from kassa import *
Z.build(); setup(W,W*16//9,spp,th,bloom=.22,exposure=.30); os.makedirs(out,exist_ok=True); F=[]
for p in fr.split(','):
    if ':' in p: a,b,s=(p.split(':')+['1'])[:3]; F+=list(range(int(a),int(b),int(s)))
    else: F.append(int(p))
for f in F:
    fn=f'{out}/{f:04d}.png'
    if os.path.exists(fn): continue
    t2=time.time(); Z.shot(f/FPS+1e-4); render(fn[:-4]+'.tmp.png'); os.replace(fn[:-4]+'.tmp.png',fn); print('F',f,'render',round(time.time()-t2,1),flush=True)
