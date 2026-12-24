# the clip's own voice, untouched in speed, plus quiet effects ; no music
import numpy as np,subprocess,os
A=os.path.dirname(os.path.abspath(__file__))+'/'; F=A+'../../snow/sfxsrc/dl/'; SR=48000; END=251/24; N=int(SR*END)
def ld(f,af=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f]+(['-af',af] if af else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2).astype('f8')
fx=np.zeros((N+SR*4,2))
def s(f,t,g,af=None,pan=0,d=None):
    x=ld(F+f,af); assert len(x),f; x=x[:int(d*SR)].copy() if d else x.copy(); x/=np.abs(x).max(); b=min(len(x),int(.03*SR)); x[-b:]*=np.linspace(1,0,b)[:,None]; x*=10**(g/20)*np.array([min(1,1-pan),min(1,1+pan)]); i=int(t*SR); x=x[:len(fx)-i]; fx[i:i+len(x)]+=x
W=['step-wood-%d.wav'%i for i in(1,2,3,4)]
for i in range(9): s(W[i%4],.12+.29*i,-22+.8*i)
s('pop-medium-bubble.wav',2.06,-20); s('deep-bass-thump.wav',2.17,-13); s('whoosh-fast-medium.wav',2.12,-20)
s('cinematic-slam-big.wav',3.12,-21,d=.6); s('breath-whoosh.wav',3.2,-20); s('spring-1.wav',3.13,-24); s('spring-3.wav',4.06,-24); s('whoosh-fast-medium.wav',4.0,-20); s('spring-1.wav',5.38,-25)
for i in range(15): s(W[i%4],5.5+.155*i,-17-.5*i*(i>9),pan=-.2)
for i in range(6): s(W[(i+2)%4],5.85+.31*i,-19,pan=.2)
s('Plastic_Clatter_1.wav',6.97,-13,d=.6); s('slide-1.wav',8.85,-24); s('whoosh-fast-hard.wav',9.36,-13); s('foley-glass-touch.wav',9.66,-16); s('pop-small-bubble.wav',9.66,-15); s('magical-sparkle-shimmer.wav',9.95,-25,d=.5)
v=ld(A+'orig.wav','highpass=f=70'); o=np.zeros((N,2)); n=min(N,len(v)); o[:n]=v[:n]; o*=.5/np.percentile(np.abs(o),99.3)
t=np.arange(N)/SR; bp=((t>3.24)&(t<3.99))[:,None]; o=np.where(bp,o*.45,o)      # the bleep is much louder than the voice
x=(o+fx[:N]*.75)*np.clip((END-t)/.1,0,1)[:,None]; x.astype('f4').tofile(A+'x.f32'); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',A+'x.f32','-af','loudnorm=I=-14:TP=-1.3:LRA=11','-ar','48000','-t',str(END),A+'mix.wav'],check=True); os.remove(A+'x.f32'); print(subprocess.run(['ffmpeg','-i',A+'mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr[-330:])
