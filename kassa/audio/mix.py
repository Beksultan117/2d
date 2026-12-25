# the clip's own sound, untouched in speed, plus quiet effects ; no music added
import numpy as np,subprocess,os
A=os.path.dirname(os.path.abspath(__file__))+'/'; F=A+'../../snow/sfxsrc/dl/'; SR=48000; END=1043/24; N=int(SR*END)
def ld(f,af=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f]+(['-af',af] if af else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2).astype('f8')
fx=np.zeros((N+SR*4,2))
def s(f,t,g,pan=0,d=None):
    x=ld(F+f); assert len(x),f; x=x[:int(d*SR)].copy() if d else x.copy(); x/=np.abs(x).max(); b=min(len(x),int(.03*SR)); x[-b:]*=np.linspace(1,0,b)[:,None]; x*=10**(g/20)*np.array([min(1,1-pan),min(1,1+pan)]); i=int(t*SR); x=x[:len(fx)-i]; fx[i:i+len(x)]+=x
W=['step-wood-%d.wav'%i for i in(1,2,3,4)]
for i in range(5): s(W[i%4],1.2+.24*i,-24-i,pan=.2)
for i in range(5): s(W[(i+1)%4],2.5+.25*i,-26+i,pan=.3)
s('whoosh-slow-medium.wav',4.2,-28); s('step-carpet-2.wav',5.3,-20); s('pop-small-bubble.wav',8.3,-24); s('pop-small-bubble.wav',12.42,-24); s('step-carpet-1.wav',17.7,-24)
s('popping-squeak.wav',23.4,-28,d=.4); [s('pop-small-bubble.wav',q,-24) for q in(24.7,24.95,25.2,26.05)]; [s('pop-small-bubble.wav',q,-24) for q in(28.9,29.25)]
s('spring-1.wav',32.5,-25); s('whoosh-fast-medium.wav',33.2,-24); s('whoosh-medium-medium.wav',35.5,-24); s('deep-bass-thump.wav',37.3,-18); s('step-carpet-3.wav',37.3,-17)
s('whoosh-fast-medium.wav',41.15,-22); s('whoosh-fast-hard.wav',41.55,-16); s('step-carpet-2.wav',41.74,-10); s('deep-bass-thump.wav',41.75,-14); s('spring-3.wav',41.85,-24); s('magical-sparkle-shimmer.wav',42.95,-27,d=.4)
v=ld(A+'orig.wav','highpass=f=70') if 0 else ld(A+'orig.wav'); o=np.zeros((N,2)); n=min(N,len(v)); o[:n]=v[:n]; o*=.5/np.percentile(np.abs(o),99.3); t=np.arange(N)/SR
x=(o+fx[:N]*.75)*np.clip((END-t)/.12,0,1)[:,None]; x.astype('f4').tofile(A+'x.f32'); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',A+'x.f32','-af','loudnorm=I=-14:TP=-1.3:LRA=11','-ar','48000','-t',str(END),A+'mix.wav'],check=True); os.remove(A+'x.f32')
