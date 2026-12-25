# mouth openness per speaker (S assistant, H customer), 100 values a second, from the clip's own sound
import numpy as np,subprocess,json,os
B=os.path.dirname(os.path.abspath(__file__))+'/../'; a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',B+'audio/orig.wav','-af','highpass=f=250,lowpass=f=4000','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,'f4')
n=len(a)//160; e=np.array([np.sqrt((a[max(0,i*160-160):i*160+320]**2).mean()) for i in range(n)]); D={}
W=dict(S=[(.1,2.08),(4.38,5.5),(6.38,8.0),(8.28,8.68),(10.18,11.62),(12.45,12.85),(16.2,18.4),(21.95,23.05),(24.1,25.65),(26.05,26.4),(28.88,29.45),(30.35,31.35),(33.25,35.65),(35.68,37.02),(41.35,42.85)],
 H=[(3.0,4.05),(5.75,6.32),(9.28,9.95),(13.68,14.2),(14.98,15.7),(18.6,19.75),(20.28,21.35),(26.7,27.0),(31.35,32.05),(32.12,33.23),(37.25,38.25),(39.1,40.5)])
for k,w in W.items():
    o=np.zeros(n)
    for s,b in w: i,j=int(s*100),int(b*100); q=e[i:j]; o[i:j]=np.clip(q/np.percentile(q,88),0,1)**.7
    D[k]=[round(float(x),3) for x in np.convolve(np.pad(o,3,'edge'),np.ones(7)/7,'valid')]
json.dump(D,open(B+'film/env.json','w')); print(n)
