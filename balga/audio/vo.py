# cuts the three takes into the film's voice track (speed untouched) and writes the mouth curve of each speaker
import numpy as np,subprocess,os,sys,json
A=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,A+'../film'); from bclock import *; SR=48000
T={n:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',A+f'voice/{n}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').astype('f8') for n in('damir','ake','apke')}
G={n:.12/np.sqrt((x[np.abs(x)>.02]**2).mean()) for n,x in T.items()}; N=int(END*SR); V={n:np.zeros(N) for n in T}
for n,a,b,t in PIECES:
    x=T[n][int(a*SR):int(b*SR)].copy()*G[n]; f=int(.012*SR); x[:f]*=np.linspace(0,1,f); x[-2*f:]*=np.linspace(1,0,2*f); i=int(t*SR); V[n][i:i+len(x)]+=x
env={}
for n,x in V.items(): h=SR//FPS; e=np.array([np.sqrt((x[i*h:(i+1)*h]**2).mean()) for i in range(N//h)]); env[n]=[round(float(v),3) for v in np.clip(e/np.percentile(e[e>.01],85),0,1.3)]
json.dump(env,open(A+'mouth.json','w')); np.stack([V[n] for n in T]).astype('f4').tofile(A+'vo.f32'); print({n:round(g,2) for n,g in G.items()},'ok')
