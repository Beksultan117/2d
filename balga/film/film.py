# film.py SHOT FIRST END STEP WIDTH SAMPLES OUTDIR : renders frames FIRST..END (film frames) of one shot ; finished frames are skipped
import sys,os,time,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from film1 import *
from bclock import *
try: from film2 import *
except ImportError as e: print('no film2',e)
if __name__=='__main__':
    n=sys.argv[1]; a,b,st,W,spp=map(int,sys.argv[2:7]); D=sys.argv[7]; os.makedirs(D,exist_ok=True); lo,hi=shot(n); a=max(a,lo); b=min(b,hi); fr=[i for i in range(a,b,st) if not os.path.exists(f'{D}/{i:04d}.png')]
    if not fr: sys.exit()
    t0=time.time(); f=globals()['s_'+n](); setup(W,W*16//9,spp,1,bloom=.35,exposure=.35); sc.cycles.denoising_quality='FAST'; cd.clip_end=400; t1=time.time(); print(n,'build',round(t1-t0,1),flush=True)
    for i in fr:
        t=time.time(); u=(i-lo)/FPS; cd.dof.use_dof=True; f(u,i/FPS); aim(); fn=f'{D}/{i:04d}.png'; tmp=f'{D}/_{i:04d}.png'; render(tmp); os.replace(tmp,fn); print(n,i,round(time.time()-t,1),flush=True)
