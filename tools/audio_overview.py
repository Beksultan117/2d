# spectrogram and loudness of several files in one picture: python audio_overview.py OUT.png a.mp3 b.wav ...
import numpy as np,subprocess,sys
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.signal import stft
def load(f,sr=22050): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'f4'),sr
fs=sys.argv[2:]; fig,ax=plt.subplots(len(fs)*2,1,figsize=(22,5.2*len(fs)))
for i,f in enumerate(fs):
    x,sr=load(f); F,T,Z=stft(x,sr,nperseg=1024,noverlap=1024-256); S=np.log1p(200*np.abs(Z)); fl=np.maximum(0,np.diff(S,axis=1)).sum(0); r=np.sqrt(np.convolve(x**2,np.ones(1024)/1024,'same'))[::256]
    ax[2*i].imshow(S[:300,:],origin='lower',aspect='auto',extent=[0,len(x)/sr,0,300*sr/1024]); ax[2*i].set_title(f.split('/')[-1]); ax[2*i].set_xticks(np.arange(0,len(x)/sr,2 if len(x)/sr<120 else 5)); ax[2*i+1].plot(T[1:],fl/fl.max(),lw=.5); ax[2*i+1].plot(np.arange(len(r))*256/sr,r/r.max(),'r'); ax[2*i+1].set_xlim(0,len(x)/sr); ax[2*i+1].set_xticks(np.arange(0,len(x)/sr,2 if len(x)/sr<120 else 5)); ax[2*i+1].grid(alpha=.4)
plt.tight_layout(); plt.savefig(sys.argv[1],dpi=62)
