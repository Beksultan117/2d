import numpy as np, subprocess, wave
from scipy.signal import butter, sosfilt
SR=48000; D=81.4; N=int(D*SR); t=np.arange(N)/SR; R=np.random.default_rng(5)
w=wave.open('vo.wav'); vo=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768; V=np.zeros(N); V[:len(vo)]=vo
F=lambda x,a,b=None: sosfilt(butter(2,[a,b],'band',fs=SR,output='sos') if b else butter(2,a,'low',fs=SR,output='sos'),x)
no=lambda n:R.normal(0,1,n)
L=np.zeros(N);Q=np.zeros(N)
def put(s,at,g=1,pan=0):
    i=int(at*SR);s=np.asarray(s)[:max(0,N-i)]*g;L[i:i+len(s)]+=s*(1-.5*pan);Q[i:i+len(s)]+=s*(1+.5*pan)
def X(d): return np.arange(int(d*SR))/SR
def seg(a,b,fi=.3,fo=.3): return np.clip((t-a)/fi,0,1)*np.clip((b-t)/fo,0,1)
def bed(s,m,g): L[:]+=s*m*g; Q[:]+=np.roll(s,int(.011*SR))*m*g
def whoosh(at,d=.45,g=.3):
    x=X(d); n=no(len(x)); e=np.sin(np.pi*x/d)**2; put((F(n,300,1400)*(1-x/d)+F(n,1200,5000)*(x/d)*.6)*e,at-d*.6,g)
def pop(at,g=.2,f=520): x=X(.12); put(np.sin(2*np.pi*(f*x+f*4*x*x))*np.exp(-x*38),at,g)
def boom(at,g=.6): x=X(1.6); put(np.sin(2*np.pi*(62*x-13*x*x))*np.exp(-x*3.6)+F(no(len(x)),140)*np.exp(-x*5),at,g)
def metal(d,f): x=X(d); return sum(np.sin(2*np.pi*f*r*x+k)*np.exp(-x*(2.5+r*1.6)*(1.6/d))*a for k,(r,a) in enumerate([(1,.6),(2.32,.4),(4.25,.22),(6.6,.12)]))
def creak(at,d=.9,f=150,g=.25,pan=0):
    x=X(d); fr=f*(1+.35*np.sin(np.pi*x/d)); ph=np.cumsum(fr)/SR; s=((ph%1)*2-1)*(np.sin(2*np.pi*23*x)>-.3); put(F(s,250,1800)*np.sin(np.pi*x/d)**1.2,at,g,pan)
def thunder(at,g=.7):
    x=X(3.2); n=no(len(x)); put(F(n,900,5000)*np.exp(-x*22)*.8+F(n,170)*2.2*np.exp(-x*1.3)*(.6+.4*np.sin(x*11)**2),at,g,R.uniform(-.5,.5))
def cheer(a,b,g):
    s=np.zeros(N)
    for i in range(14):
        f=R.uniform(260,620); ph=np.cumsum(f*(1+.06*np.sin(2*np.pi*R.uniform(2,5)*t+i)))/SR; s+=F(((ph%1)*2-1),600+60*i,1500+90*i)*(.5+.5*np.sin(2*np.pi*R.uniform(.7,2)*t+i))
    bed(s*.12,seg(a,b,.4,.5),g)
wind=F(no(N),180,700)*(.65+.35*np.sin(t*.9+np.sin(t*.37)*2)); air=F(no(N),90,500)
# high air + city
bed(wind,seg(0,6.7)+seg(21.3,31.3)+seg(60.6,64.1)+seg(75.6,81.4)+seg(71.6,75.7),.07)
bed(air,seg(6.7,18.7),.025)
# storm beds
rainS=F(no(N),1200,8000); st=seg(31.9,60,1.2,4)*(1+.0*t)
bed(rainS,st,.05); bed(F(no(N),140,560)*(.6+.4*np.sin(t*1.7)),seg(31.6,60,1,3),.28)
howl=F(no(N),480,640)*(.5+.5*np.sin(t*2.1))*2; bed(howl,seg(34,50.3,.6,1),.09)
for b in [32.98,33.6,36.2,38.5,41.2,43.7,46.1,49.6,51.6]: thunder(b+.08,.75 if b in(32.98,38.5,43.7) else .4)
# hook
whoosh(1.1,1.6,.35); boom(3.86,.45); put(metal(1.8,190),3.86,.16); whoosh(5.6,1.2,.25)
for a in [6.72,14.12,18.72,28.86,36.12,50.28,64.14,71.66]: whoosh(a+.05,.42,.32)
for a in [8.42,11.32,15.82]: whoosh(a,.3,.14)
pop(9.3); pop(12.05,.2,400); pop(15.0,.16,700)
# chime for smile
for i,f in enumerate([1318,1760,2217]): x=X(.9); put(np.sin(2*np.pi*f*x)*np.exp(-x*6),14.95+i*.07,.06)
# truck: diesel + brake hiss + horn + tyres
eng=np.zeros(N); f=34+6*np.sin(t*1.3); ph=np.cumsum(f)/SR; eng=F(((ph%1)*2-1)+.6*((ph*2%1)*2-1),420)+F(no(N),120)*.8*(np.sin(2*np.pi*ph)>0); bed(eng,seg(18.6,21.6,.3,.4),.3); bed(F(no(N),60,220),seg(18.6,21.6),.35)
x=X(.8); put(F(sum(((f*x)%1)*2-1 for f in(233,277,349)),1800)*np.minimum(1,x*30)*np.minimum(1,(.8-x)*12),19.35,.1); x=X(.6); put(F(no(len(x)),2500,9000)*np.exp(-x*7),21.0,.14)
# hoist: winch ratchet + creaks
for a in np.arange(21.5,26.2,.17): x=X(.05); put(F(no(len(x)),900,3500)*np.exp(-x*90),a,.18,.3*np.sin(a))
for a in (22.0,23.4,24.9): creak(a,1.1,110,.2)
bed(np.sin(2*np.pi*np.cumsum(70+(t-21.3)*7)/SR),seg(21.4,26.0,.3,.4),.05); boom(26.2,.5); put(metal(1.4,150),26.2,.16)
# nights: tick, crickets
for a in (26.42,27.23,28.04): x=X(.16); put(F(no(len(x)),1500,6000)*np.exp(-x*35),a,.3); pop(a+.03,.14,330)
cr=np.sin(2*np.pi*4200*t)*(np.sin(2*np.pi*31*t)>.2)*(np.sin(2*np.pi*1.7*t)>0); bed(cr,seg(26.5,28.8),.012)
# boss laugh (short pitched barks)
for i,a in enumerate(np.arange(30.95,31.25,.14)): pass
# tree / debris
bed(F(no(N),2500,7000)*(.5+.5*np.sin(t*13)),seg(34.2,36.2),.07); creak(34.5,1.2,95,.25,.4)
# windows shatter
for a in np.arange(36.15,36.7,.06): x=X(.05); put(F(no(len(x)),700,2600)*np.exp(-x*80),a,.25,R.uniform(-.6,.6))
x=X(.5); put(F(no(len(x)),2800,11000)*np.exp(-x*12),36.7,.4)
for i in range(26): x=X(.3); f=R.uniform(2600,7500); put(np.sin(2*np.pi*f*x)*np.exp(-x*R.uniform(16,40)),36.72+R.exponential(.25),.06,R.uniform(-.8,.8))
# tower sway: deep groans
for a,f in ((37.9,62),(39.3,55),(50.9,60),(54.7,56),(57.2,66),(58.8,70)): creak(a,1.5,f,.42 if a<57 else .2); x=X(1.6); put(np.sin(2*np.pi*(38*x+3*x*x))*np.sin(np.pi*x/1.6)**2,a,.28)
# cutters
put(metal(.5,900),42.05,.2); pop(42.0,.15,300)
for a in (43.95,44.7,45.4): put(metal(.18,1500),a,.13); x=X(.04); put(F(no(len(x)),1500,7000)*np.exp(-x*90),a,.35)
whoosh(45.95,.4,.35); put(metal(.35,700),46.0,.12); pop(49.55,.16,420)
# ball swings: heavy whoosh
for a in (52.9,56.4): whoosh(a,1.5,.42); x=X(1.6); put(F(no(len(x)),130)*np.sin(np.pi*x/1.6)**2,a-.8,.7)
whoosh(58.6,1.2,.15)
# sunrise birds
for a in (61.0,61.5,62.3,63.0,63.6,75.9,76.8):
    for k in range(3): x=X(.09); put(np.sin(2*np.pi*(3100+600*k+3000*x*np.sin(x*70))*x)*np.sin(np.pi*x/.09),a+k*.12,.035,.5)
pop(62.6,.18,300)
# diagram ui
for a in (66.9,68.4): pop(a,.22,620)
for i in range(4): x=X(1.2); put(np.sin(2*np.pi*(180+40*np.sin(np.pi*x/1.2))*x)*np.sin(np.pi*x/1.2)**2,66.6+i*1.23,.06,(-1)**i*.6)
boom(74.1,.35); cheer(75.7,79.3,.35)
for i in range(18): x=X(.02); put(F(no(len(x)),2000,8000)*np.exp(-x*200),75.9+R.uniform(0,3),.3,R.uniform(-.7,.7))
creak(79.4,1.2,85,.2); boom(80.25,.3)
# duck + master
e=np.sqrt(F(V**2,6).clip(0)); duck=1-.55*np.clip(e/.07,0,1)
vg=.13/np.sqrt((V[np.abs(V)>.02]**2).mean()); fx=np.stack([L,Q])*duck*.8
m=np.stack([V,V])*vg*1.5+fx; m*=np.minimum(1,(D-t)/.35).clip(0); m=np.tanh(m*1.15)*.89
print('voice rms',np.sqrt((V*vg*1.5)[np.abs(V)>.02].std()**2),'fx rms per 10s',[round(float(fx[:,i*10*SR:(i+1)*10*SR].std()),3) for i in range(8)])
o=wave.open('mix.wav','w');o.setnchannels(2);o.setsampwidth(2);o.setframerate(SR);o.writeframes((m.T*32767).astype(np.int16).tobytes())
