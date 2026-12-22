# one line per file: length, peak, brightness, attacks, loudness curve: python audio_summary.py a.wav b.ogg ...
import numpy as np,subprocess,sys,os
sr=24000
for f in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'f4')
    if len(x)<200: print(f,'EMPTY'); continue
    pk=np.abs(x).max(); n=int(.01*sr); e=np.sqrt(np.add.reduceat(x[:len(x)//n*n]**2,np.arange(0,len(x)//n*n,n))/n)+1e-9; on=[]; a=e/e.max()
    for i in range(1,len(a)):
        if a[i]>.25 and a[max(0,i-6):i].min()<.4*a[i] and (not on or i-on[-1]>8): on.append(i)
    S=np.abs(np.fft.rfft(x*np.hanning(len(x)))); F=np.fft.rfftfreq(len(x),1/sr); c=(S*F).sum()/S.sum(); lo=(S[F<250]**2).sum()/(S**2).sum(); b=np.array_split(e,14); print('%-46s %5.2fs pk%.2f cen%5.0f lo%.2f on%s  %s'%(os.path.basename(f)[:46],len(x)/sr,pk,c,lo,[round(i*.01,2) for i in on[:9]],' '.join('%d'%max(-60,20*np.log10(q.max())) for q in b if len(q))))
