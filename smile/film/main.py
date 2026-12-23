# python main.py OUT "frames" WIDTH SPP THREADS     frames: 0:100:4, 57 or s05@.5
import sys,os,time
out,fr,W,spp,th=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
import shots as Z
from sets import *
t0=time.time(); Z.build(); setup(W,W*16//9,spp,th,bloom=.25,exposure=.35); print('build',round(time.time()-t0,1),flush=True); os.makedirs(out,exist_ok=True); F=[]
for p in fr.split(','):
    if ':' in p: a,b,s=(p.split(':')+['1'])[:3]; F+=list(range(int(a),int(b),int(s)))
    elif p[0]=='s': n,q=p.split('@'); a,b=Z.C[n],Z.C[Z.ORDER[Z.ORDER.index(n)+1]]; F.append(int(round((a+(b-a)*float(q))*Z.FPS)))
    else: F.append(int(p))
for f in F:
    fn=f'{out}/{f:04d}.png'
    if os.path.exists(fn): continue
    t=f/Z.FPS+1e-4; n=Z.shot_at(t); t1=time.time(); Z.SHOT[n](t); t2=time.time(); render(fn[:-4]+'.tmp.png'); os.replace(fn[:-4]+'.tmp.png',fn); print('F',f,n,'pose',round(t2-t1,2),'render',round(time.time()-t2,1),flush=True)
