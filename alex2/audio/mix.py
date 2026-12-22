import numpy as np, subprocess, wave, os
from scipy.signal import butter, sosfilt
A=os.path.dirname(os.path.abspath(__file__))+'/'
SR=48000; D=67.0; N=int(D*SR); OFF=1.6
vo=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',A+'vo.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32)
V=np.zeros(N); i0=int(OFF*SR); V[i0:i0+len(vo)]=vo[:N-i0]
R=np.random.default_rng(11); t=np.arange(N)/SR
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
L=np.zeros(N); Rr=np.zeros(N)
def put(s,at,g=1.,pan=0.):
    i=int(at*SR);
    if i>=N: return
    s=s[:N-i]*g; L[i:i+len(s)]+=s*(1-.6*pan); Rr[i:i+len(s)]+=s*(1+.6*pan)
def env(n,a,d): x=np.arange(n)/SR; return np.minimum(1,x/max(a,1e-4))*np.exp(-x*d)
def seg(a,b,f=.3):
    m=np.zeros(N); i,j=int(a*SR),int(b*SR); m[i:j]=1; k=int(f*SR); m[i:i+k]*=np.linspace(0,1,k); m[j-k:j]*=np.linspace(1,0,k); return m
def metal(dur,f0,g=1.):
    n=int(dur*SR); x=np.arange(n)/SR; return sum(np.sin(2*np.pi*f0*r*x)*np.exp(-x*(6+r*3))*a for r,a in [(1,.6),(2.76,.4),(5.4,.25),(8.9,.15)])*g
# title boom
n=int(3*SR); x=np.arange(n)/SR; put(np.sin(2*np.pi*(45-12*x)*x)*np.exp(-x*1.6)+lp(R.normal(0,1,n),150)*np.exp(-x*2)*.8,0.05,.5)
# factory hum + conveyor (spin down at 22.0)
spin=np.clip(1-(t-22.0)/1.6,0,1); f=55*(.4+.6*spin); ph=2*np.pi*np.cumsum(f)/SR
hum=(np.sin(ph)*.5+np.sin(2*ph)*.25+lp(R.normal(0,1,N),220)*.6)*spin
clat=np.zeros(N)
for a in np.arange(0.2,22.0,0.36): n=int(.03*SR); s=bp(R.normal(0,1,n),900,4000)*env(n,.001,120); i=int(a*SR); clat[i:i+n]+=s*.35
inside=seg(0,11.5)+seg(20.8,24.0)
L+=(hum*.18+clat)*inside; Rr+=(hum*.18+clat*.8)*inside
# forest: wind + crickets outside (11.5-20.8, 24.0-26.5)
outside=seg(11.5,20.8,.4)+seg(23.9,26.6,.3)
wind=bp(R.normal(0,1,N),150,900)*(0.6+0.4*np.sin(t*.7))*.25
cr=np.zeros(N)
for a in np.arange(11.5,26.6,0.09):
    n=int(.04*SR); x=np.arange(n)/SR; cr[int(a*SR):int(a*SR)+n]+=np.sin(2*np.pi*4300*x)*np.sin(np.pi*x/.04)*(R.random()>.35)*.04
L+=(wind+cr)*outside; Rr+=(wind*.9+cr)*outside
# distant predator howl (filtered glide) at 12.7
n=int(2.6*SR); x=np.arange(n)/SR; fh=420+160*np.sin(np.pi*x/2.6)+6*np.sin(2*np.pi*5*x); hw=np.sin(2*np.pi*np.cumsum(fh)/SR)*np.sin(np.pi*x/2.6)**1.5
put(lp(hw,1500)*.12,12.7,1,-.7)
# lever clunk + lights dying
put(metal(.5,180,.6)+lp(R.normal(0,1,int(.5*SR)),300)*env(int(.5*SR),.001,20),21.4,.5)
for a in [22.0,22.35,22.7,23.05,23.4]: n=int(.25*SR); put(lp(R.normal(0,1,n),400)*env(n,.001,30)+metal(.25,900,.15),a,.45,R.uniform(-.5,.5))
# quiet room tone for the dark part
dark=seg(23.9,63.25,.5)
room=lp(R.normal(0,1,N),180)*.06; L+=room*dark; Rr+=room*dark
# Alex's footsteps in the corridor
for a in np.arange(26.6,29.2,0.48): n=int(.1*SR); put(bp(R.normal(0,1,n),200,2500)*env(n,.002,40),a,.25)
# tying the string, cans clinking softly
for a in [30.6,31.3,31.9,32.6,33.0,33.5,34.0]: put(metal(.4,1400+R.uniform(-150,150),.15),a,1,R.uniform(-.4,.4))
# tension drone 36.7 -> 63.2 rising
dr=np.zeros(N); m=seg(36.7,63.25,1.5); fd=40+12*np.clip((t-36.7)/26,0,1)
dr=(np.sin(2*np.pi*np.cumsum(fd)/SR)+lp(R.normal(0,1,N),90)*.8)*m*(0.10+0.12*np.clip((t-44)/19,0,1))
L+=dr; Rr+=dr
# ALARM: cans rattle then clatter
for a in np.arange(46.15,47.0,0.045): put(metal(.12,1300+R.uniform(-300,300),.22),a,1,R.uniform(-.6,.6))
for k,a in enumerate([47.0,47.08,47.15,47.26,47.33,47.5,47.7]): put(metal(.8,900+k*120,.5)+bp(R.normal(0,1,int(.8*SR)),2000,8000)*env(int(.8*SR),.001,14)*.3,a,.7,R.uniform(-.7,.7))
# heartbeat, faster toward the end
a=47.6
while a<63.1:
    for d,g in [(0,1),(.16,.7)]:
        n=int(.18*SR); x=np.arange(n)/SR; put(np.sin(2*np.pi*55*x)*np.exp(-x*22)*g,a+d,.5)
    a+=0.85-0.35*np.clip((a-47.6)/15,0,1)
# flashlight click
n=int(.03*SR); put(bp(R.normal(0,1,n),2000,7000)*env(n,.0005,200),50.55,.5)
# heavy footsteps of the stranger: far -> near
for a in np.arange(51.5,61.3,0.62):
    near=np.clip((a-51.5)/9,0,1)*.8+.2; n=int(.25*SR)
    put(lp(R.normal(0,1,n),180)*env(n,.002,18)*1.6+bp(R.normal(0,1,n),300,2000)*env(n,.001,40)*.4,a,.55*near,.2)
# final sting at the cut + end card boom
n=int(2.5*SR); x=np.arange(n)/SR; put((np.sin(2*np.pi*(60-20*x)*x)+lp(R.normal(0,1,n),200))*np.exp(-x*1.8),63.2,.7)
put(bp(R.normal(0,1,int(.6*SR)),1500,9000)*np.linspace(0,1,int(.6*SR))**2,62.6,.12)
n=int(3*SR); x=np.arange(n)/SR; put(np.sin(2*np.pi*42*x)*np.exp(-x*1.2),64.1,.4)
fx=np.stack([L,Rr],1)
e=np.convolve(np.abs(V),np.ones(2400)/2400,'same'); duck=1-.45*np.clip(e/.04,0,1)
mix=V[:,None]*1.0+fx*duck[:,None]*.85
mix=np.tanh(mix*1.2)/np.tanh(1.2); mix/=np.abs(mix).max()/.93
with wave.open(A+'mix.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print('ok')
