# times of the attacks: python audio_onsets.py FILE@FROM-TO ...
import numpy as np,subprocess,sys
from scipy.signal import stft,find_peaks
sr=22050
for a in sys.argv[1:]:
    f,s,e=a.split('@')[0],*map(float,a.split('@')[1].split('-')); x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-t',str(e-s),'-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'f4'); F,T,Z=stft(x,sr,nperseg=1024,noverlap=1024-110); S=np.log1p(300*np.abs(Z)); fl=np.maximum(0,S[:,2:]-S[:,:-2]).sum(0); fl/=fl.max(); lo=np.maximum(0,S[:12,2:]-S[:12,:-2]).sum(0); lo/=lo.max(); p,_=find_peaks(fl,height=.28,distance=12); print(f,'ALL',[(round(T[i+1]+s,2),round(fl[i],2)) for i in p][:60]); p,_=find_peaks(lo,height=.45,distance=20); print('   LOW',[(round(T[i+1]+s,2),round(lo[i],2)) for i in p][:50])
