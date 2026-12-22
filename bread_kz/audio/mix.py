import numpy as np, subprocess, wave, os
from scipy.signal import butter, sosfilt
A=os.path.dirname(os.path.abspath(__file__))+'/'
SR=48000
vo=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',A+'vo.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32)
D=48.5; N=int(D*SR); vo=np.pad(vo,(0,max(0,N-len(vo))))[:N]
R=np.random.default_rng(7); t=np.arange(N)/SR
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
Lc=np.zeros(N); Rc=np.zeros(N)
def put(s,at,g=1,pan=0):
    i=int(at*SR); s=s[:max(0,N-i)]*g; Lc[i:i+len(s)]+=s*(1-pan*.6); Rc[i:i+len(s)]+=s*(1+pan*.6)
def env(n,a,d): x=np.arange(n)/SR; return np.minimum(1,x/a)*np.exp(-x*d)
def seg(t0,t1,fade=.15):
    m=np.zeros(N); i0,i1=int(t0*SR),int(t1*SR); m[i0:i1]=1; f=int(fade*SR)
    m[i0:i0+f]*=np.linspace(0,1,f); m[i1-f:i1]*=np.linspace(1,0,f); return m
# room tone everywhere indoors; rain outdoors (+ muffled rain on window at night)
room=lp(R.normal(0,1,N),300)*.025
rain=bp(R.normal(0,1,N),900,9000)*.07+lp(R.normal(0,1,N),350)*.06
for at in R.uniform(26.0,34.13,800):
    n=int(.012*SR); put(bp(R.normal(0,1,n),2000,7000)*env(n,.001,400),at,R.uniform(.05,.15),R.uniform(-1,1))
Lc+=room*seg(0,26.03)+rain*seg(26.03,34.13)+lp(rain,1200)*.35*seg(7.57,26.03)+room*seg(34.13,48.5)
Rc+=room*seg(0,26.03)+rain*seg(26.03,34.13)+lp(rain,1200)*.35*seg(7.57,26.03)+room*seg(34.13,48.5)
# morning: soft bird chirps (filtered noise chirps, not tones)
for at in [0.6,1.5,2.9,46.9,47.8]:
    n=int(.18*SR); x=np.arange(n)/SR; s=np.sin(2*np.pi*(3200+1800*x/.18)*x)*np.sin(np.pi*x/.18)**2*.5+bp(R.normal(0,1,n),3000,6000)*.1
    put(s,at,.05,.7)
# door unlock + creak 3.95
n=int(.06*SR); put(bp(R.normal(0,1,n),1500,5000)*env(n,.001,60),3.73,.5)
n=int(.55*SR); x=np.arange(n)/SR; cr=bp(np.sign(np.sin(2*np.pi*(180+90*x)*x))*R.uniform(.7,1,n),300,2500)*np.sin(np.pi*x/.55); put(cr,3.83,.12)
# clock ticks through the night
for at in np.arange(7.6,18.1,1.0):
    for d,g in [(0,.35),(.5,.25)]:
        n=int(.02*SR); put(bp(R.normal(0,1,n),2500,8000)*env(n,.0005,300),at+d,g*.5,-.4)
# footsteps outside the door at 12.1 (heavy, slow)
for at in [16.3,16.9,17.5]:
    n=int(.15*SR); put(lp(R.normal(0,1,n),250)*env(n,.002,30)+bp(R.normal(0,1,n),200,1500)*env(n,.001,50)*.4,at,.7)
# phone unlock tap 13.4 + stinger hits on "it was" / "ME"
n=int(.04*SR); put(bp(R.normal(0,1,n),1500,6000)*env(n,.001,120),18.2,.25)
for at,g in [(20.44,.5),(24.66,.8)]:
    n=int(1.2*SR); x=np.arange(n)/SR; put((lp(R.normal(0,1,n),120)*3+np.sin(2*np.pi*48*x)*.6)*env(n,.003,4),at,g)
    n=int(.35*SR); put(bp(R.normal(0,1,n),2000,9000)*env(n,.002,10),at-.25,.12)
# sleepwalk steps: slippers in the hallway, splashes in the street
for at in np.arange(24.0,26.0,1/2.0): n=int(.08*SR); put(bp(R.normal(0,1,n),400,3000)*env(n,.002,50),at,.25)
for at in np.arange(26.1,34.0,1/2.0): n=int(.12*SR); put(bp(R.normal(0,1,n),300,5000)*env(n,.002,35)+lp(R.normal(0,1,n),200)*env(n,.002,40),at,.4)
# bakery: oven fire crackle + bell over the door
fire=lp(R.normal(0,1,N),500)*.05
for at in R.uniform(34.13,40.05,220): n=int(.01*SR); put(bp(R.normal(0,1,n),1500,6000)*env(n,.0005,500),at,R.uniform(.05,.2),.5)
Lc+=fire*seg(34.13,40.05); Rc+=fire*seg(34.13,40.05)*1.2
n=int(1.2*SR); x=np.arange(n)/SR; bell=sum(np.sin(2*np.pi*f*x)*a for f,a in [(1320,.5),(1980,.3),(2640,.2)])*np.exp(-x*4); put(bell,34.2,.12)
# card terminal: tap + short confirmation beep at "card"
n=int(.03*SR); put(bp(R.normal(0,1,n),1000,5000)*env(n,.001,150),38.6,.3)
n=int(.16*SR); x=np.arange(n)/SR; put(np.sin(2*np.pi*2400*x)*np.sin(np.pi*x/.16)**.3,38.85,.08)
# bank app "uh-oh" at 26.4 (phone buzz)
n=int(.5*SR); x=np.arange(n)/SR; put(bp(np.sign(np.sin(2*np.pi*170*x)),100,800)*(np.sin(2*np.pi*8*x)>0)*.5,40.1,.18)
fx=np.stack([Lc,Rc],1)
# duck under the voice
e=np.convolve(np.abs(vo),np.ones(2400)/2400,'same'); duck=1-.5*np.clip(e/.04,0,1)
mix=vo[:,None]*1.0+fx*duck[:,None]*0.9
mix=np.tanh(mix*1.2)/np.tanh(1.2); mix/=np.abs(mix).max()/0.93
with wave.open(A+'mix.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
