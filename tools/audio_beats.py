# beat strength (low band, mid band) every 50 ms, to find the downbeats: python audio_beats.py FILE FROM TO
import numpy as np,subprocess,sys
from scipy.signal import stft
f,s,e=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); sr=22050
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-t',str(e-s),'-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'f4')
F,T,Z=stft(x,sr,nperseg=2048,noverlap=2048-220); S=np.abs(Z); lo=S[(F>45)&(F<160)].sum(0); mi=S[(F>300)&(F<2500)].sum(0)
st=int(.05/(T[1]-T[0])); print('t   low mid (dB)')
for i in range(0,len(T),st): print('%.2f %3d %3d'%(s+T[i],20*np.log10(lo[i]+1e-6),20*np.log10(mi[i]+1e-6)),end=' | ' if (i//st)%8!=7 else '\n')
