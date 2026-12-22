import numpy as np,subprocess,json,sys,os
from scipy.signal import fftconvolve,butter,sosfilt
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; SR=48000; T=json.load(open(B+'film/timing.json')); C=T['cut']; L=T['L']; S=T['S']; END=C['end']; N=int(SR*(END+.0))
F=B+'sfxsrc/dl/'; M=B+'mus/dl/'; K=B+'audio/k/'
def ld(f,a=0,d=None,af=None):
    c=['ffmpeg','-v','error','-ss',str(a)]+(['-t',str(d)] if d else [])+['-i',f]+(['-af',af] if af else [])+['-ac','2','-ar',str(SR),'-f','f32le','-']; return np.frombuffer(subprocess.run(c,capture_output=True).stdout,'f4').reshape(-1,2).copy()
def db(g): return 10**(g/20)
def fade(x,i=.004,o=.02):
    x=x.copy(); a=int(i*SR); b=int(o*SR); 
    if a: x[:a]*=np.linspace(0,1,a)[:,None][:len(x)]
    if b: x[-b:]*=(np.cos(np.linspace(0,np.pi,min(b,len(x))))*.5+.5)[:,None]
    return x
def norm(x): return x/(np.abs(x).max()+1e-9)
class Bus:
    def __init__(s): s.x=np.zeros((N+SR*3,2),'f8')
    def add(s,c,t,g=0,pan=0.,n=True):
        if n: c=norm(c)
        i=int(round(t*SR)); j=0
        if i<0: j=-i; i=0
        c=c[j:]; e=min(len(s.x),i+len(c)); q=c[:e-i]*db(g); l=np.cos((pan+1)*np.pi/4)*2**.5; r=np.sin((pan+1)*np.pi/4)*2**.5; s.x[i:e]+=q*np.array([l,r])
sfx,mus,vo,sv=Bus(),Bus(),Bus(),Bus(); A=lambda f,a=0,d=None,af=None,i=.004,o=.03: fade(ld(f,a,d,af),i,o)
# ------------------------------------------------------------ voices (speed untouched)
VOF=[K+'n_af_heart/%d.wav'%i for i in range(6)]+[K+'t/uo1.wav']+[K+'n_af_heart/%d.wav'%i for i in(7,8)]; SVF=[K+'s_bm_lewis/0.wav',K+'s_bm_lewis/1.wav']
eqv='highpass=f=75,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1.1:g=2.2,equalizer=f=9500:t=h:w=3000:g=2.5'
for f,t in zip(VOF,L): vo.add(fade(ld(f,af=eqv),.003,.03)/.55,t,-1,n=False)
for f,t in zip(SVF,S): sv.add(fade(ld(f,af='highpass=f=60,equalizer=f=160:t=q:w=1:g=2.5,equalizer=f=2600:t=q:w=1.2:g=2.5'),.003,.03)/.50,t,0,n=False)
# small cold box around the snowman's voice
r=np.random.default_rng(3); n=int(.42*SR); ir=r.normal(size=(n,2))*np.exp(-np.arange(n)/SR/.075)[:,None]; ir[:int(.004*SR)]=0; ir=sosfilt(butter(2,[260,5200],'band',fs=SR,output='sos'),ir,axis=0); ir/=np.sqrt((ir**2).sum(0)); w=np.stack([fftconvolve(sv.x[:,k],ir[:,k])[:len(sv.x)] for k in(0,1)],1); sv.x+=w*db(-10.5)
json.dump({k:[os.path.relpath(f,B) for f in v] for k,v in(('files',VOF),('sfiles',SVF))},open(B+'audio/vo.json','w'))
# ------------------------------------------------------------ lip-sync envelope
e=np.abs(sv.x[:,0]); h=SR//100; m=len(e)//h; r_=np.sqrt((sv.x[:m*h,0].reshape(m,h)**2).mean(1)); 
on=np.zeros(m); 
for t,f in zip(S,SVF): d=len(ld(f))/SR; on[int(t*100):int((t+d)*100)]=1
r_=r_*on; k=np.hanning(7); k/=k.sum(); r_=np.convolve(r_,k,'same'); r_=np.clip(r_/np.percentile(r_[r_>.005],88),0,1.15)**.75; json.dump([round(float(v),3) for v in r_],open(B+'film/env.json','w'))
# ------------------------------------------------------------ music
sp=M+'dance-of-the-sugar-plum-fairy-orchestra.mp3'; wz=M+'waltz-of-the-flowers-nutcracker.mp3'; tr=M+'marine-trepak.mp3'
def lufs(x): 
    p=subprocess.run(['ffmpeg','-v','info','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128','-f','null','-'],input=x.astype('f4').tobytes(),capture_output=True).stderr.decode(); return float(p.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0])
def mus_add(f,src,t0,t1,lv,i=.02,o=.05): x=ld(f,src,t1-t0); mus.add(fade(x*db(lv-lufs(x)),i,o),t0,0,n=False)
o1=6.25; mus_add(sp,.10+o1,.10,8.02,-19.5,.05,.95)
mus_add(wz,C['s4']+88.87,C['s4'],C['s7'],-18.0,.012,.018)
mus_add(tr,C['s8a']+46.97,C['s8a'],C['s9']+1.35,-17.0,.01,.9)
mus_add(sp,C['s10']+75.07,C['s10'],END,-20.5,.02,.10)
# ------------------------------------------------------------ effects
kn=A(F+'DOORKnck_OfficeDoorKnock_OS_01.ogg',0,.22,'lowpass=f=2600'); 
for t,g in((.06,-9),(.33,-10.5)): sfx.add(A(F+'glass_02.ogg'),t-.018,g-3,-.25); sfx.add(kn,t-.008,g-2,-.25)
sfx.add(A(F+'breath-whoosh.wav',.25,.85,'highpass=f=260,lowpass=f=5200',.1,.2),.62,-15)
for t in(1.70,1.93): sfx.add(A(F+'popping-squeak.wav',.36,.20,'lowpass=f=6500',.01,.06),t,-27,-.3)
wd=np.concatenate([ld(F+'wind-loop-1.wav')]*4); 
from numpy import interp
def bed(f_or,t0,t1,g,i,o,af=None,src=0):
    x=ld(f_or,src,t1-t0,af) if isinstance(f_or,str) else f_or[:int((t1-t0)*SR)]; sfx.add(fade(x,i,o),t0,g)
x=wd[:int(2.3*SR)]; x=sosfilt(butter(2,420,'low',fs=SR,output='sos'),x,axis=0); sfx.add(fade(x,.3,.05),0,-27)
sfx.add(fade(wd[int(1*SR):int(7.0*SR)],.05,.7),2.22,-23.5); sfx.add(A(M+'winter-night-wind-in-icy-branches-light-snow-falling.mp3',4,5.6,None,.2,.8),2.25,-24)
sfx.add(A(F+'whoosh-slow-medium.wav'),1.78,-19); sfx.add(A(F+'2022-12-14_Missed_Calls_-_Sigh.wav',0,None,'lowpass=f=5000',.05,.12),4.90,-24)
o=L[2]+.70
sfx.add(A(M+'front-door-opening-and-closing.mp3',0,1.4,None,.004,.3),o-.26,-11,.35)
for i,t in enumerate((o+.10,o+.21,o+.33)): sfx.add(A(F+'step-wood-%d.wav'%(i+1)),t,-19,.4)
sfx.add(A(M+'small-bell-single-ping.mp3'),o+.16,-21,.35); sfx.add(A(F+'step-snow-1.wav'),o+.36,-12,-.2); sfx.add(A(F+'slime-blob-2.wav'),o+.36,-17,-.2); sfx.add(A(F+'metal_slam_01.ogg',0,.4,'highpass=f=1400'),o+.40,-29,-.2)
sfx.add(A(M+'kids-going-wow.mp3',.05,.75,None,.01,.2),C['s3b']+.02,-19,.3)
sfx.add(A(F+'cartoon-pop-up-appearance.wav',0,.2,None,.002,.05),C['s3b']+.05,-12); sfx.add(A(F+'metal_slam_01.ogg',0,.5,'highpass=f=900'),C['s3b']+.31,-21)
sfx.add(A(M+'harp-glissando-up.mp3',0,1.5,None,.05,.35),C['s4']-.92,-14.5)
on=C['s4']+.60
sfx.add(A(F+'light-switch-click.wav'),on-.045,-9); sfx.add(A(F+'magic-shimmer-burst.wav',.10),on-.03,-13.5); sfx.add(A(M+'christmas-magic-bell.mp3',0,2.2,None,.004,1.0),on,-17); sfx.add(A(M+'kid-giggling.mp3',.48,.42,None,.01,.05),9.02,-19,-.4)
b_=C['s5']+.36
sfx.add(A(M+'crunching-a-carrot.mp3',.0,.36,None,.004,.06),b_-.02,-9); sfx.add(A(M+'crunching-a-carrot.mp3',.78,.62,'lowpass=f=7000',.02,.12),b_+.34,-19); sfx.add(A(M+'crunching-a-carrot.mp3',1.45,.40,'lowpass=f=6000',.02,.12),b_+.90,-21)
sfx.add(A(F+'whoosh-medium-hard.wav',0,None,'lowpass=f=1500'),C['s5']+.92,-15,-.4)
bed(M+'fire-crackling-and-popping.mp3',C['s5']+1.0,C['s8a'],-19.5,.4,.03,None,.05)
sfx.add(A(F+'slide-1.wav',0,None,'lowpass=f=5000'),C['s6']+.06,-20,-.3); sfx.add(A(F+'whoosh-fast-medium.wav'),C['s6']-.02,-17,-.3); sfx.add(A(F+'slime-blob-1.wav'),C['s6']+.40,-20)
dr=[(.37,.28),(.69,.30),(1.08,.30)]
for i,t in enumerate((1.25,1.62,1.93,2.18,2.36,2.52,2.66,2.78,2.88)): a,d=dr[i%3]; sfx.add(A(F+'props-drip.wav',a-.02,d),C['s6']+t,-18+i*.5,(-.4,.3,0)[i%3])
sfx.add(A(F+'gasp.ogg',.28,.60,None,.02,.1),C['s6']+2.02,-14,-.4)
s7=C['s7']; sfx.add(A(F+'SW_Fast_Drop_2.wav',.08,.46,None,.02,.08),s7+.02,-15); sfx.add(A(F+'plop-2.wav',.05),s7+.335,-7); sfx.add(A(F+'squish-1.wav'),s7+.335,-11); sfx.add(A(F+'cartoon-pop-up-appearance.wav',.2,.2,None,.01,.05),s7+.49,-23,.2)
a=C['s8a']; ph0=lambda k:k*.2
sfx.add(A(F+'whoosh-medium-hard.wav'),a-.18,-14)
k=int(np.ceil(a/.2)); j=0
while k*.2<C['s9']-.10:
    t=k*.2; sfx.add(A(F+'slime-blob-%d.wav'%(j%4+1),0,None,'highpass=f=70'),t,-18+(0 if j%2 else -2),(-.2,.05)[j%2]); sfx.add(A(F+'step-wood-%d.wav'%((j*3)%4+1)),t+.03,-18,(.45,.25)[j%2]); 
    if j%3==1: sfx.add(A(F+'squish-%d.wav'%(j%3+1)),t+.06,-22,-.3)
    j+=1; k+=1
for t,p in((a+.45,-.7),(a+1.05,.7),(a+1.62,-.6)): sfx.add(A(F+'whoosh-fast-medium.wav'),t,-21,p)
b=C['s8b']; sfx.add(A(F+'microwave_door_open.ogg',.18,.5),b-.10,-9); sfx.add(A(F+'whoosh-slow-hard.wav'),b-.15,-18); sfx.add(A(F+'reverse-whoosh-medium-strong.wav',0,.74,None,.02,.004),C['s9']-.74,-10)
z=C['s9']; sfx.add(A(F+'DOORMetl_HatchClose_OS_01.ogg',0,1.6,None,.004,.5),z-.10,-5); sfx.add(A(F+'cinematic-slam-big.wav',.03,1.9,None,.002,.8),z-.02,-8); sfx.add(A(F+'slam_07.ogg'),z-.02,-9); sfx.add(A(F+'Plastic_Rattle_2.wav',.04),z+.05,-15,.2); sfx.add(A(F+'Plastic_Rattle_3.wav',.04,None,None,.004,.1),z+.24,-22,-.2)
hum=A(F+'Refridgerator.wav',8,END-z,'highpass=f=45',.15,.1); hv=np.interp(np.arange(len(hum))/SR,[0,1.8,2.1,END-z],[1,1,.35,.3])[:,None]; sfx.add(norm(hum)*hv,z,-19,n=False)
br=F+'HMNBrth_FemaleBreathing_OS_01.ogg'
for s_,d,t,g in((.52,.40,.42,-17),(1.18,.36,.74,-21),(1.88,.42,1.03,-18),(3.08,.45,1.48,-22)): sfx.add(A(br,s_,d,None,.02,.12),z+t,g)
sfx.add(A(F+'props-drip.wav',.35,.30),z+.92,-17,.5); sfx.add(A(F+'props-drip.wav',.67,.30),z+1.34,-19,.5)
d=C['s10']+.50; sfx.add(A(F+'microwave_door_open.ogg',.18,.55),d-.20,-10,.1); sfx.add(A(M+'icy-magic-whoosh.mp3',.25,1.6,None,.05,.5),d-.02,-15); sfx.add(A(M+'fairy-dust.mp3',0,1.8,None,.05,.8),d+.45,-22)
for t in(.20,.50): sfx.add(A(F+'squish-3.wav',0,None,'lowpass=f=3500'),C['s11']+t,-24)
sfx.add(A(F+'popping-squeak.wav',.36,.18,None,.01,.06),S[0]-.50,-24); sfx.add(A(F+'whoosh-fast-medium.wav'),S[0]-.20,-15)
q=C['s12']+.17; sfx.add(A(F+'whoosh-fast-hard.wav'),q-.16,-12); sfx.add(A(F+'DOORMetl_HatchClose_OS_01.ogg',0,1.0,None,.004,.4),q-.10,-5.5); sfx.add(A(F+'slam_02.ogg'),q-.03,-9); sfx.add(A(F+'Plastic_Rattle_2.wav',.04),q+.04,-15,.15); sfx.add(A(F+'Plastic_Rattle_3.wav',.04,None,None,.004,.1),q+.22,-22,-.2)
kk=A(F+'DOORKnck_OfficeDoorKnock_OS_01.ogg',0,.22,'lowpass=f=1100')
for t in(.72,.99): sfx.add(kk,C['s12']+t-.005,-7.5)
# ------------------------------------------------------------ duck, sum, master
v=np.maximum(np.abs(vo.x).max(1),np.abs(sv.x).max(1)); h=SR//200; m=len(v)//h; q=v[:m*h].reshape(m,h).max(1); from scipy.ndimage import binary_closing
act=q>.02; pad=np.pad(act,120); act=binary_closing(pad,np.ones(91))[120:-120]   # stay down across the short gaps between words
g=np.zeros(m); y=0
for i in range(m): c_=1. if act[i] else 0.; y+=(c_-y)*(1-np.exp(-1/200/(.050 if c_>y else .22))); g[i]=y
g=np.interp(np.arange(len(v)),np.arange(m)*h,g)[:,None]; look=int(.05*SR); g=np.concatenate([g[look:],np.zeros((look,1))])
mix=vo.x*db(.5)+sv.x*db(.5)+mus.x*db(-11.0*g)+sfx.x*db(-6.0*g); mix=mix[:N]
raw=lufs(mix); target=-14.0; mix*=db(target-raw)
# soft-knee look-ahead limiter
def lim(x,ceil,la=.004,rel=.08):
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    n=int(la*SR); need=np.minimum(1,ceil/np.maximum(np.abs(x).max(1),1e-9)); g=minimum_filter1d(need,2*n+1); h=16; q=g[:len(g)//h*h].reshape(-1,h).min(1); y=1.; o=np.empty_like(q); a_=np.exp(-h/(rel*SR))
    for i,v_ in enumerate(q): y=v_ if v_<y else 1-(1-y)*a_; y=min(y,v_); o[i]=y
    gg=np.interp(np.arange(len(g)),np.arange(len(o))*h+h/2,o); gg=np.minimum(uniform_filter1d(gg,n),1); return x*gg[:,None],gg
for _ in range(3):
    y,gg=lim(mix,db(-2.2)); l=lufs(y); mix*=db(target-l)
y,gg=lim(mix,db(-2.2)); e=int(.045*SR); y[-e:]*=np.linspace(1,0,e)[:,None]
import wave
def wr(f,x): 
    w=wave.open(f,'wb'); w.setnchannels(2); w.setsampwidth(3); w.setframerate(SR); q=(np.clip(x,-1,1)*(2**23-1)).astype('<i4'); w.writeframes(q.reshape(-1,1).view('u1').reshape(-1,4)[:,:3].tobytes()); w.close()
wr(B+'audio/mix.wav',y)
for n_,b_ in(('vo',vo),('sv',sv),('mus',mus),('sfx',sfx)): wr(B+'audio/st_%s.wav'%n_,b_.x[:N]*.7)
print('raw LUFS %.1f  final %.1f  peak %.2f dB  max limiting %.1f dB  dur %.2f'%(raw,lufs(y),20*np.log10(np.abs(y).max()),20*np.log10(gg.min()),len(y)/SR))
seg=[(n,C[n],C[list(C)[i+1]]) for i,n in enumerate(list(C)[:-1])]
R=lambda x,a,b: 20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-6)
print('shot   mix   vo   sv   mus*duck  sfx'); 
for n,a,b in seg: print('%-4s %5.1f %5.1f %5.1f %5.1f %5.1f'%(n,R(y,a,b),R(vo.x,a,b),R(sv.x,a,b),R((mus.x[:N]*db(-11.0*g[:N])),a,b),R(sfx.x,a,b)))
