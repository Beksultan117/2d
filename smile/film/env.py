# word times (from the recogniser) + loudness of the voice -> mouth opening, 100 values a second
import numpy as np,wave,json,re,os,sys,subprocess
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
W=json.load(open(B+'audio/words.json')); a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',B+'audio/voice.wav','-af','highpass=f=200,lowpass=f=3500','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,'f4')
n=len(a)//160; r=np.sqrt((a[:n*160].reshape(n,160)**2).mean(1)); on=np.zeros(n)
for i,(t,w) in enumerate(W): nx=W[i+1][0] if i+1<len(W) else t+.5; e=min(nx,t+.16+.075*len(w)); on[int((t-.04)*100):int(e*100)]=1
k=np.hanning(9); k/=k.sum(); r=np.convolve(r*on,k,'same'); g=np.percentile(r[r>.004],85); json.dump([round(float(v),3) for v in np.clip(r/g,0,1.1)**.8*np.clip(np.convolve(on,k,'same'),0,1)],open(B+'film/env.json','w')); print(n,g)
