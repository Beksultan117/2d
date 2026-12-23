# the comedian's own recording, untouched in speed, plus quiet cartoon effects between and under the words; no music
import numpy as np,subprocess,os
A=os.path.dirname(os.path.abspath(__file__))+'/'; F=A+'../../snow/sfxsrc/dl/'; SR=48000; END=93.3; N=int(SR*END)
def ld(f,a=0,d=None,af=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a)]+(['-t',str(d)] if d else [])+['-i',f]+(['-af',af] if af else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2).astype('f8')
def fade(x,i=.004,o=.03): x=x.copy(); a,b=int(i*SR),min(len(x),int(o*SR)); x[:a]*=np.linspace(0,1,a)[:len(x),None]; x[-b:]*=np.linspace(1,0,b)[:,None]; return x
vo=np.zeros((N,2)); v=ld(A+'voice.wav',af='highpass=f=70'); n=min(N,len(v)); vo[:n]=v[:n]; vo=fade(vo,.01,.25); vo*=.5/np.percentile(np.abs(vo),99.7)
fx=np.zeros((N+SR*3,2))
def s(f,t,g,pan=0,a=0,d=None,af=None,o=.04):
    x=ld(F+f,a,d,af); assert len(x),f; x=fade(x/np.abs(x).max(),.003,o)*10**(g/20)*np.array([min(1,1-pan),min(1,1+pan)]); i=max(0,int(t*SR)); x=x[:len(fx)-i]; fx[i:i+len(x)]+=x
wf,wm,ws='whoosh-fast-medium.wav','whoosh-medium-medium.wav','whoosh-slow-medium.wav'; P=['pop-small-bubble.wav','pop-medium-bubble.wav','pop-large-bubble.wav']; ST=['step-wood-%d.wav'%i for i in(1,2,3,4)]
s(wm,2.62,-17); s(ws,3.2,-22,.4); s(wf,4.55,-20)
for t,p in((7.6,.5),(7.95,-.5),(8.3,0)): s(P[1],t,-15,p)
s(wf,10.0,-19)
for i in range(5): s(['spring-1.wav','spring-3.wav'][i%2],10.35+.5*i,-30,(-.3,.3)[i%2])
s(wm,17.75,-21); s(wf,20.32,-20); s('pop-large-bubble.wav',20.95,-15)
s('SW_Fast_Drop.wav',23.36,-24); s('deep-bass-thump.wav',23.60,-10)
s('light-switch-click.wav',29.62,-17); s(P[2],30.42,-13); s('slime-blob-2.wav',30.72,-18)
s('plop-2.wav',35.75,-15); s('spring-1.wav',35.8,-20); s('cartoon-pop-up-appearance.wav',36.55,-24)
for i in range(9): s('step-carpet-%d.wav'%(i%3+1),37.55+.645*i,-17)
s('squish-1.wav',43.0,-19); s('squish-2.wav',44.3,-19); s('squish-3.wav',45.6,-20)
for i in range(9): s(P[i%3],52.20+.21*i,-19,(-.4,.4)[i%2]); s('step-wood-%d.wav'%(i%4+1),52.24+.21*i,-19)
s('pop-medium-bubble.wav',60.68,-17); s('light-switch-click.wav',64.02,-15); s(P[1],64.35,-13)
s(P[2],65.75,-13); s('plop-2.wav',66.45,-15); s('spring-3.wav',66.5,-20); s(wf,67.0,-20)
for i in range(int((73.6-67.1)*2.1)): s(ST[i%4],67.143+i/2.1,-15,(-.25,.25)[i%2]); s('step-carpet-1.wav',67.143+i/2.1+.238,-20)
s(wm,68.85,-18); s('magic-shimmer-burst.wav',67.1,-26); s(wm,72.3,-18); s('cartoon-pop-up-appearance.wav',73.75,-19); s(wf,79.85,-17); s(wf,82.45,-18)
s(P[2],85.45,-13); s('plop-2.wav',87.3,-17); s('foley-glass-touch.wav',89.78,-26); s('magic-shimmer-burst.wav',90.40,-20); s(wf,90.35,-17)
for i in range(6): s(ST[i%4],90.476+i/2.1,-14,(-.25,.25)[i%2])
s(wm,91.45,-18)
x=vo+fx[:N]*.8; x.astype('f4').tofile(A+'x.f32'); 
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',A+'x.f32','-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar','48000','-t',str(END),A+'mix.wav'],check=True); os.remove(A+'x.f32')
print(subprocess.run(['ffmpeg','-i',A+'mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr[-420:])
