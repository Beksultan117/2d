# single takes: python k3.py '[["af_heart","Uh oh...",1.0,"k/t/uo1.wav"]]'
import sys,numpy as np,os
from kok2 import mk,names,save,f0
import json
J=json.loads(sys.argv[1]); T={}
for (v,txt,sp,fn) in J:
    g=v[0]=='b'; T.setdefault(g,mk(g)); p=np.array(T[g].generate(txt,sid=names.index(v),speed=sp).samples,'f4'); F=f0(p); os.makedirs(os.path.dirname(fn),exist_ok=True); save(p,fn); print(fn,round(len(p)/24000,2),'f0 %.0f [%.0f-%.0f]'%(np.median(F),np.percentile(F,10),np.percentile(F,90)) if len(F) else '-', 'rms %.3f'%np.sqrt((p**2).mean()))
