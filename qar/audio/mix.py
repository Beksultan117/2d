# python mix.py : mix.wav = the clip's own sound + quiet effects ; mix_fx.wav = effects only (no song)
import numpy as np,subprocess,os
A=os.path.dirname(os.path.abspath(__file__))+'/'; F=A+'../../snow/sfxsrc/dl/'; SR=48000; END=171/24; N=int(SR*END)
def ld(f,af=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f]+(['-af',af] if af else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2).astype('f8')
fx=np.zeros((N+SR*4,2))
def s(f,t,g,af=None,pan=0,d=None):
    x=ld(F+f,af); assert len(x),f; x=x[:int(d*SR)].copy() if d else x.copy(); x/=np.abs(x).max(); b=min(len(x),int(.03*SR)); x[-b:]*=np.linspace(1,0,b)[:,None]; x*=10**(g/20)*np.array([min(1,1-pan),min(1,1+pan)]); i=int(t*SR); x=x[:len(fx)-i]; fx[i:i+len(x)]+=x
SN=['step-snow-%d.wav'%i for i in(1,2,3)]
for i,t in enumerate((.10,.38,.66,.93)): s(SN[i%3],t,-13,'highpass=f=500',-.3)
for i,t in enumerate((1.62,2.02,2.42,2.82,3.20)): s(SN[i%3],t,-10)
for i in range(8): s('squish-%d.wav'%(i%3+1),1.72+.21*i,-24,'highpass=f=900')
s('gasp.ogg',3.62,-22); s('whoosh-medium-medium.wav',3.36,-18); s('whoosh-fast-hard.wav',3.93,-7)
s('step-snow-2.wav',4.16,-1); s('squish-2.wav',4.17,-5); s('deep-bass-thump.wav',4.15,-4); s('cinematic-slam-big.wav',4.16,-12,d=.7)
s('step-snow-1.wav',4.62,-4,'lowpass=f=1800'); s('deep-bass-thump.wav',4.60,-9)
s('step-snow-3.wav',5.05,-6); s('slide-1.wav',5.02,-15); s('step-snow-1.wav',5.60,-6); s('slide-3.wav',5.56,-15); s('pop-medium-bubble.wav',6.15,-12); s('whoosh-fast-medium.wav',6.28,-17)
w=ld(F+'wind-loop-1.wav'); w=np.resize(w,(N,2))/np.abs(w).max(); m=ld(A+'orig.wav'); o=np.zeros((N,2)); n=min(N,len(m)); o[:n]=m[:n]
t=np.arange(N)/SR; fade=np.clip((END-t)/.12,0,1)[:,None]; k=int(6.80*SR); 
def out(x,nm):
    (x*fade).astype('f4').tofile(A+'x.f32'); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',A+'x.f32','-af','loudnorm=I=-14:TP=-1.3:LRA=11','-ar','48000','-t',str(END),A+nm],check=True); os.remove(A+'x.f32'); print(nm,subprocess.run(['ffmpeg','-i',A+nm,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1].split()[1:4])
o[:k]*=np.clip((6.80-t[:k])/.08,0,1)[:,None]
out(o*.5/np.percentile(np.abs(o),99.5)+fx[:N]*.62+w*.02,'mix.wav'); out(fx[:N]+w*.10,'mix_fx.wav')
