# loudness every 50 ms: python audio_levels.py FILE@FROM-TO ...
import numpy as np,subprocess,sys
sr=16000
for a in sys.argv[1:]:
    f,s,e=a.split('@')[0],*map(float,a.split('@')[1].split('-')); x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-t',str(e-s),'-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'f4'); n=sr//20; m=len(x)//n; r=np.sqrt((x[:m*n].reshape(m,n)**2).mean(1))
    print(f.split('/')[-1]); print(' '.join('%.2f:%d'%(s+i*.05,20*np.log10(v+1e-6)) for i,v in enumerate(r)))
