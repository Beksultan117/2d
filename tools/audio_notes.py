# which notes sound when (piano-roll picture): python audio_notes.py FILE FROM TO OUT.png
import numpy as np,subprocess,sys
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.signal import stft
f,a,b,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; sr=22050
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'f4')
F,T,Z=stft(x,sr,nperseg=4096,noverlap=4096-512); M=np.abs(Z); mid=np.arange(36,97); P=np.array([M[(F>440*2**((m-69-.5)/12))&(F<440*2**((m-69+.5)/12))].max(0) if ((F>440*2**((m-69-.5)/12))&(F<440*2**((m-69+.5)/12))).any() else np.zeros(M.shape[1]) for m in mid]); P=np.log1p(P*300)
fig,ax=plt.subplots(2,1,figsize=(24,12),gridspec_kw=dict(height_ratios=[4,1])); ax[0].imshow(P,origin='lower',aspect='auto',extent=[a,b,35.5,96.5],cmap='magma'); ax[0].set_yticks(range(36,97,4)); n='C C# D D# E F F# G G# A A# B'.split(); ax[0].set_yticklabels([n[m%12]+str(m//12-1) for m in range(36,97,4)]); ax[0].set_xticks(np.arange(a,b,1 if b-a<70 else 5)); ax[0].grid(alpha=.25)
F2,T2,Z2=stft(x,sr,nperseg=1024,noverlap=768); S=np.log1p(200*np.abs(Z2)); fl=np.maximum(0,np.diff(S,axis=1)).sum(0); ax[1].plot(T2[1:]+a,fl/fl.max(),lw=.7); r=np.sqrt(np.convolve(x**2,np.ones(2205)/2205,'same')); ax[1].plot(a+np.arange(0,len(r),256)/sr,r[::256]/r.max(),'r'); ax[1].set_xlim(a,b); ax[1].set_xticks(np.arange(a,b,1 if b-a<70 else 5)); ax[1].grid(alpha=.4); plt.tight_layout(); plt.savefig(out,dpi=58)
