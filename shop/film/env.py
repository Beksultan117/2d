# mouth openness of the shop assistant, 100 values a second, from the clip's own sound (the bleep is replaced by a shout)
import numpy as np,subprocess,json,os
B=os.path.dirname(os.path.abspath(__file__))+'/../'; a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',B+'audio/orig.wav','-af','highpass=f=250,lowpass=f=4000','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,'f4')
n=len(a)//160; e=np.array([np.sqrt((a[max(0,i*160-160):i*160+320]**2).mean()) for i in range(n)]); W=[(.06,1.72,1),(2.15,2.68,1),(3.1,4.02,0),(4.02,4.42,1),(5.33,6.12,1),(6.42,6.98,1)]; o=np.zeros(n)
for s,b,k in W:
    i,j=int(s*100),int(b*100); q=e[i:j]; o[i:j]=np.clip(q/np.percentile(q,88),0,1)**.7 if k else .62+.30*np.sin(np.arange(j-i)*.33)
o=np.convolve(np.pad(o,3,'edge'),np.ones(7)/7,'valid'); json.dump([round(float(x),3) for x in o],open(B+'film/env.json','w')); print(n,o.max())
