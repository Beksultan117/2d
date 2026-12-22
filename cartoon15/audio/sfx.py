import numpy as np, wave, os
from scipy.signal import butter, sosfilt
SR=48000; D=15.0; N=int(SR*D); t=np.arange(N)/SR; R=np.random.default_rng(3)
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
L=np.zeros(N); Rr=np.zeros(N)
# rain bed: two decorrelated noise layers + random drops
for ch in (L,Rr):
    ch += bp(R.normal(0,1,N),800,9000)*0.06 + lp(R.normal(0,1,N),400)*0.08
    for at in R.uniform(0,D,900):
        i=int(at*SR); n=int(0.012*SR); e=np.exp(-np.arange(n)/SR*400)
        seg=bp(R.normal(0,1,n),2000,7000)*e*R.uniform(.05,.18); ch[i:i+n]+=seg[:N-i]
# bus: engine rumble envelope following arrival / idle / departure, panned with position
def busx(tt):
    a=np.clip((tt-6.3)/1.3,0,1); d=np.clip((tt-10.6)/2.2,0,1)
    return np.where(tt<6.3,-40,np.where(tt<7.6,-40+40*(1-(1-a)**2.2),np.where(tt<10.6,0,42*d**2)))
x=busx(t); dist=np.sqrt(x**2+16); vol=np.clip(6/dist,0,1)*0.55
f0=38+8*np.clip(np.abs(np.gradient(x)*SR)/25,0,1)
ph=2*np.pi*np.cumsum(f0)/SR
eng=(np.sign(np.sin(ph))*.5+np.sin(2*ph)*.3)
eng=lp(eng,180)+bp(R.normal(0,1,N),60,300)*0.6
eng*=vol*(t>5.6)
pan=np.clip(x/20,-1,1)
L+=eng*(1-pan)*0.6; Rr+=eng*(1+pan)*0.6
# brakes hiss + door hiss
def hiss(at,dur,g,lo=2500,hi=9000):
    i=int(at*SR); n=int(dur*SR); e=np.sin(np.pi*np.arange(n)/n)**.5
    s=bp(R.normal(0,1,n),lo,hi)*e*g; L[i:i+n]+=s; Rr[i:i+n]+=s
hiss(7.3,0.7,0.25); hiss(7.9,0.45,0.2,1500,6000); hiss(10.2,0.45,0.2,1500,6000)
# wet footsteps
def steps(t0,t1,rate,g):
    for at in np.arange(t0,t1,1/rate):
        i=int(at*SR); n=int(0.09*SR); e=np.exp(-np.arange(n)/SR*45)
        s=(bp(R.normal(0,1,n),300,4000)*e+lp(R.normal(0,1,n),200)*e*1.5)*g
        L[i:i+n]+=s; Rr[i:i+n]+=s
steps(4.65,6.5,3.0,0.35); steps(6.5,8.7,3.0,0.45); steps(10.6,12.4,4.8,0.55)
# shock: quick cartoon "boing" swell (noise-based riser) at 8.95
hiss(8.75,0.25,0.15,800,4000)
m=np.stack([L,Rr],1); m=np.tanh(m*1.4); m/=np.abs(m).max()/0.9
fade=np.ones(N); fade[:int(.3*SR)]=np.linspace(0,1,int(.3*SR)); fade[-int(.8*SR):]=np.linspace(1,0,int(.8*SR)); m*=fade[:,None]
with wave.open(os.path.dirname(os.path.abspath(__file__))+'/sfx.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype(np.int16).tobytes())
print('ok')
