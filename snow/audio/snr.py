# voice level against everything else, line by line (run after mix.py)
import numpy as np,json,os,subprocess
SR=48000
def ld(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2)
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; m=ld(B+'audio/mix.wav'); vo=ld(B+'audio/st_vo.wav')+ld(B+'audio/st_sv.wav'); T=json.load(open(B+'film/timing.json')); J=json.load(open(B+'audio/vo.json'))
# estimate the voice gain inside the mix, line by line, then voice/background ratio
for t,f in list(zip(T['L'],J['files']))+list(zip(T['S'],J['sfiles'])):
    d=len(ld(B+f))/SR; a,b=int(t*SR),int((t+d)*SR); x=vo[a:b].mean(1); y=m[a:b].mean(1); g=(x*y).sum()/(x*x).sum(); r=y-g*x; act=np.abs(np.convolve(np.abs(x),np.ones(960)/960,'same'))>.01
    print('%5.2f-%5.2f %-26s voice %.1f dB  background %.1f dB  ratio %.1f'%(t,t+d,f[-22:],20*np.log10(np.sqrt((g*x[act])**2).mean()),20*np.log10(np.sqrt((r[act]**2).mean())),20*np.log10(np.sqrt(((g*x[act])**2).mean()/(r[act]**2).mean()))))
q=SR//4; print(' '.join('%.2f:%d'%(i*.25,20*np.log10(np.sqrt((m[i*q:(i+1)*q]**2).mean())+1e-6)) for i in range(len(m)//q)))
