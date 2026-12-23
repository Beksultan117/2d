from sets import *
import json
FPS=24; ENV=json.load(open(B+'film/env.json'))
C=dict(s01=0,s02=2.75,s03=4.65,s04=7.15,s05=10.1,s06=12.8,s07=17.85,s08=21.15,s09=23.3,s10=26.75,s11=30.35,s12=35.2,s13=37.45,s14=40.3,s15=42.95,s16=46.45,s17=49.25,s18=51.85,s19=54.4,s20=58.4,s21=60.7,s22=62.65,s23=65.75,s24=67.1,s25=70.95,s26=73.7,s27=75.6,s28=79.95,s29=82.55,s30=85.45,s31=88.35,s32=90.35,end=93.3)
NAMES=[k for k in C if k!='end']; ORDER=NAMES+['end']; SHOT={}
def shot_at(t):
    for a,b in zip(ORDER,ORDER[1:]):
        if t<C[b]-1e-6: return a
    return NAMES[-1]
def env(t): i=t*100; k=int(i); return lp(ENV[k],ENV[k+1],i-k) if 0<=k<len(ENV)-1 else 0
def br(t,s=0,f=1.): return sin(t*2*pi*.42*f+s)
def sp(t,w=.044,k=.5,a=1.): e=env(t); return (w*(1.06-.18*e),min(1.05,e*a),k)
def bl(t,up,s=0.): u=(t+s)%2.7; return up*(1-.95*(1-abs(u-.07)/.07)) if u<.14 else up
def beat(t,bpm=126): return t*bpm/60
def hop(t,bpm=126): return abs(sin(pi*beat(t,bpm)))
class NS: pass
A=NS()
def build():
    A.S=Sets(); P=mkcast(); [setattr(A,k,v) for k,v in P.items()]
    use('pov'); A.pp=Phone(None,pic('aunt.png',1.05),2.2); A.ph_h=mkhand(A.pp.o,.36,mat('#eeb089',.5),1); aim(A.ph_h,V((.0,.030,-.115)),V((0,.15,1)),0,ex=(0,0,0)); grip(A.ph_h,.1,.2,.5)
    use('tele'); A.tp=Phone(None,pic('joke.png',1.05),2.2)
    use('ghost')
def S(*cols):
    def d(f):
        def g(t): show(*cols); 'Lchat' in cols and dim(1); A.S.drift(t); f(t,t-C[f.__name__],C[ORDER[ORDER.index(f.__name__)+1]]-C[f.__name__])
        SHOT[f.__name__]=g; return g
    return d
WC=lambda dark: world('#3a2d5a',.30) if dark else world('#cfe6f5',.55)
def crowd(t,j=0.):
    for i,e in enumerate(A.S.crowd): e.location.z=-.42+.05*sin(i*3)+.012*sin(t*1.7+i)+j*.045*abs(sin(t*9+i*1.3)); e.rotation_euler=(0,.05*sin(t*1.3+i*2),0)
def comic(t,**k):
    a=dict(mic=True,m=sp(t),up=bl(t,.70),lo=.45,bob=.006*br(t)-.004*env(t),hy=.10*wob(t,.7),hr=.05*wob(t,.9,3),hp=.03*wob(t,1.3,6)-.05*env(t),side=.03*wob(t,.5,2),L=(.27+.02*wob(t,.8),-.16,.12+.02*wob(t,1.1,4)),Lf=(.25,.4,.6),look=(.12*wob(t,.4,8),0),brow=(.2+.35*env(t),.05)); a.update(k); A.me.pose(**a)
def Lu(t,*k): return lag(lambda q:K(q,*k)[0],t),lag(lambda q:K(q,*k)[1],t),lag(lambda q:K(q,*k)[2],t)
HAPPY=dict(shut='happy')
# --------------------------------------------------------------------------------------------- the opening
@S('stage','Lstage','me')
def s01(t,u,d):
    WC(1); crowd(t); comic(t,hy=.05+.12*sin(t*1.6),L=Lu(t,(0,(.27,-.16,.10)),(.85,(.27,-.16,.10)),(1.15,(.33,-.26,.42),'o'),(1.75,(.30,-.22,.36)),(2.05,(.36,-.28,.48),'o')),Lf=(.05,.7,.8),Lx=(rad(-50),0,0),m=sp(t,k=.7)); k=smr(u,0,d); camera((lp(-.55,-.12,k),lp(-5.6,-3.0,k),lp(1.0,1.12,k)),(0,0,lp(1.02,.98,k)),34,3.2,t,.5,foc=(0,-.2,1.0))
@S('chat','Lchat','fly','plane','me')
def s02(t,u,d):
    WC(0)
    for i,e in enumerate(A.S.fly):
        q=(u*.62+i*.143)%1.; sd=1 if i%2 else -1; x=lp(-1.75,1.75,q)*sd; e.location=(x,.55-.30*(i%3),.95+.34*(i%4)+.18*sin(q*pi)); e.rotation_euler=(.2*sin(t*2+i),.25*sin(t*2.4+i*2),.5*sin(t*1.7+i)); e.scale=(.95,)*3
    a=u*2.5-1.6; A.S.pl.location=(1.05*sin(a),-.45+.35*cos(a),1.40+.35*sin(a*1.2)); A.S.pl.rotation_euler=(-.35*cos(a*1.2),-.5*cos(a),pi/2+ (a if 0 else -.35+.6*sin(a))); A.S.pl.scale=(.62,)*3
    A.me.pose(z=0,y=.15,m=(.055,.55+.3*env(t),.9),up=.95,look=(.6*sin(a),.55),hp=-.14,hy=.35*sin(a),L=(.34,-.20,.52+.03*sin(t*8)),R=(-.34,-.20,.52+.03*sin(t*8+1)),Lf=(0,.8,.8),Rf=(0,.8,.8),Lx=(rad(-60),0,0),Rx=(rad(-60),0,0),brow=(.7,.0),bob=.03*hop(t,150)); k=smr(u,0,d); camera((.35-.6*k,-3.3+.3*k,1.05),(0,.1,1.12),32,3.4,t,.6,foc=(0,-.1,1.1))
@S('stage','Lstage','me')
def s03(t,u,d):
    WC(1); crowd(t); w=sm(t,5.7,6.1); comic(t,brows=((-.25*w+.2,-.30*w),(.65*w+.1,.12*w)),lids=((lp(.70,.48,w),.6),(bl(t,.74),.5)),hr=.12*w,hy=-.10*w,m=sp(t,k=lp(.4,-.35,w)),L=Lu(t,(4.6,(.27,-.16,.12)),(4.95,(.27,-.33,.40),'o'),(5.7,(.25,-.30,.36)),(6.0,(.24,-.36,.46),'o')),Lf=(.05 if 0 else .9,.1,.9),Lx=(rad(-20),0,0)); g=A.me.hand[0]['g']; g[0].rotation_euler=(0,0,0); g[1].rotation_euler=(0,0,0); k=smr(u,0,d); camera((.45-.25*k,-2.05+.35*k,1.06),(0,0,1.0),34,2.6,t,.5,foc=(0,-.25,1.05))
@S('stage','Lstage','me','sm','s2','s3')
def s04(t,u,d):
    WC(1); crowd(t,sm(t,8.9,9.2)); w=sm(t,8.75,9.0)
    comic(t,brow=(-.2+.2*w,-.25),lids=((.48,.7),(.48,.7)) if w>.5 else None,hy=.0+lag(lambda q:K(q,(8.8,0),(9.1,.5,'o'),(9.45,.5),(9.7,-.5,'o'),(10.2,-.45)),t),look=(K(t,(8.8,0),(8.95,.9),(9.4,.9),(9.55,-.9)),0),m=sp(t,k=-.2) if w<.5 else (.030,0,-.35),L=(.26,-.14,.02),z=0)
    def e(o,t0,x,y,z,s,ph):
        g=K(t,(t0,0),(t0+.30,1,'bk')); q=t+ph; o.pose(x=x,y=y,z=z,k=max(.001,g*s),bob=.05*hop(q,170),roll=.16*sin(q*9),sq=1+.06*sin(q*18),shut='squeeze',m=(.13,.80+.2*sin(q*22),.9),tear=.8+.1*sin(q*20),L=(.42,-.16,.22+.10*sin(q*17)),R=(-.42,-.16,.22-.10*sin(q*17)),Lf=(0,.8,.8),Rf=(0,.8,.8),spray=q if g>.9 else None)
    e(A.sm,7.60,.72,.10,.0,.95,0); e(A.s2,7.95,-.74,.18,.0,.90,.4); e(A.s3,8.3,-.02,.75,.88,1.0,.8)
    k=smr(u,0,d); camera((0,-3.9+.35*k,1.02),(0,0,.98),32,3.6,t,.5,foc=(0,-.1,1.0))
@S('chat','Lchat','sm','s2','s3','ok','pad')
def s05(t,u,d):
    WC(0); A.S.pad.at(0,.15,0,1); A.S.pad.o.scale=(1.25,7.5,1)
    q=u; b=hop(t,140)
    A.sm.pose(x=-.36,y=.35,z=.30,k=.95,bob=.12*b,sq=1+.10*(b-.5),shut='squeeze',m=(.14,.95+.1*sin(t*25),.9),tear=1.,spray=t,L=(.44,-.1,.30),R=(-.44,-.1,.30),roll=.12*sin(t*7),Lf=(0,.9,.9),Rf=(0,.9,.9)); 
    A.s2.pose(x=.38,y=.42,z=.30,k=.95,bob=.12*hop(t+.2,140),eye=1.35,m=(.085,1.0,.0),mk=dict(rnd=2.),brow=(1.4,.2),L=(.27,-.30,.02),R=(-.27,-.30,.02),Lf=(0,.3,.2),Rf=(0,.3,.2),roll=.2*sin(t*12),sq=1+.05*sin(t*30))
    A.s3.pose(x=0,y=-.35,z=.30,k=lp(.85,1.0,sm(u,0,d)),bob=.06*b,shut='happy',m=(.12,.7,1.1),L=(.40,-.25,.30+.08*sin(t*20)),R=(-.40,-.25,.30-.08*sin(t*20)),Lf=(0,.8,.8),Rf=(0,.8,.8),roll=.25*sin(t*6.6),pitch=.12)
    hide(A.ok.root,False); A.ok.pose(x=.02,y=.95,z=.30,k=1.25,ga='ok',shut='happy',m=(.05,.8,1),roll=.25*sin(t*8.8),bob=.10*hop(t+.1,140),L=(.3,-.1,.2),R=(-.3,-.1,.2)); k=smr(u,0,d); camera((.5*sin(u*1.1-.8),-3.55+.7*k,1.35-.2*k),(0,.1,.92),31,4,t,1.2,roll=.05*sin(t*5),foc=(0,-.45,.9))
@S('fr_room','Lfr','fr')
def s06(t,u,d):
    WC(1); b=beat(t,112); h=hop(t,112); s=sin(pi*b); g=sm(t,15.9,16.2)
    A.S.led.node_tree.nodes['E'].inputs[1].default_value=1.8+1.4*h
    A.fr.pose(x=.10*s,bob=-.035*h,side=.10*s,twist=.22*s,hy=.15*s+.2*g,hr=-.16*s,hp=.10*h-.05,shut_=0) if 0 else A.fr.pose(x=.10*s,bob=-.035*h,side=.10*s,twist=.22*s,hy=-.1*s,hr=-.18*s,hp=.10*h-.06,up=.0 if t<14.2 or 15.0<t<15.9 else .85,lo=1. if t<14.2 or 15.0<t<15.9 else .7,m=(.062,.45+.45*env(t),1.),brow=(.6,.05),L=lp(V((.34,-.20,.44+.09*sin(2*pi*b))),V((.42,-.24,.46)),g),R=(-.34,-.20,.44-.09*sin(2*pi*b)) if g<.5 else (-.28,-.20,.10),Lf=(.75-.75*g,.1+.6*g,.6),Rf=(.75,.1,.6),Lx=(rad(-60*g),0,0),fL=(.11,0,.035*max(0,s),0),fR=(-.11,0,.035*max(0,-s),0)); k=smr(u,0,d); camera((lp(.75,-.45,k),-3.5+.35*k,1.0),(0,0,.86),32,3.2,t,.7,foc=(0,-.2,.9))
def onphone(t,s=0): return ((.02,-.300,.190),(rad(24),0,pi)),dict(L=(.075,-.275,.135),R=(-.055,-.275,.135),Lf=(.45,.1,.3),Rf=(.45,.1,.3),Lx=(rad(-70),0,0),Rx=(rad(-70),0,0),Lp=(.9,.2,-.6),Rp=(-.9,.2,-.6))
@S('fr_room','Lfr','fr')
def s07(t,u,d):
    WC(1); ph,a=onphone(t); g=sm(t,20.3,20.5); j=sin(t*34)*.006*(1 if t>19.6 else .4); A.S.led.node_tree.nodes['E'].inputs[1].default_value=2.4
    a['R']=(-.055+.03*sin(t*21)*(t<20.2),-.275,.140+.015*sin(t*27)*(t<20.2))
    if g>.02: a['R']=lp(V(a['R']),V((-.36,-.22,.62)),E(g,'back')); a['Rf']=(.02,.1,.2)if 0 else (.9,.1,.8); a['Rx']=(rad(-10),0,0)
    A.fr.pose(bob=j+.03*hop(t,150)*g,hp=lp(.24,-.08,g),hr=.10*sin(t*2.2),hy=.0,look=(0,-.55*(1-g)),up=.85 if t<19.6 else .3,lo=.7 if t<19.6 else .95,m=(.060,.25+.6*env(t) if t<20.2 else .9,1.1),brow=(.55+.3*sin(t*3),.12),ph=ph,**a); k=smr(u,0,d); camera((-.30+.2*k,-2.25+.35*k,1.06),(0,0,.92),33,2.8,t,.6,foc=(0,-.25,.95))
@S('stage','Lstage','me')
def s08(t,u,d):
    WC(1); crowd(t); comic(t,up=.52,lo=.55,brow=(-.15,.0),m=sp(t,k=-.35),hy=lag(lambda q:.22*sin(q*7)*sm(q,21.6,21.9)*(1-sm(q,22.7,22.95)),t),L=(.33,-.22,.30),Lf=(.05,.6,.8),Lx=(rad(-60),0,0),look=(0,0)); k=smr(u,0,d); camera((-.25+.1*k,-1.75+.2*k,1.10),(0,0,1.03),34,2.6,t,.4,foc=(0,-.25,1.05))
@S('chat','Lchat','big','me')
def s09(t,u,d):
    WC(0); z=K(t,(23.38,3.6),(23.62,.86,'i')); im=t-23.62; q=1+.18*exp(-6*im)*cos(im*24) if im>0 else 1.; A.S.bj.at(-.03,.35,z,1.); A.S.bj.o.scale=(1/sqrt(q)*.98,1,q*.98); sh=.05*exp(-7*im)*sin(im*60) if im>0 else 0
    A.S.bj.o.rotation_euler=(0,.03*sin(t*2),0); A.S.bj.o.location=(0,.15,z+.015*sin(t*2))
    A.me.pose(x=.0,y=-.05,k=.66,yaw=pi-.55*sm(t,25.0,25.5) if t<25.0 else pi-lag(lambda q:2.75*sm(q,25.0,25.35),t),bob=.09*max(0,sin(pi*cl(im/.28))) if im>0 else 0,hp=-.25*(1-sm(t,25,25.3)),up=.50,lo=.6,brow=(.15,.1),m=(.034,0,-.5) if t<25.6 else (.030,.0,-.7),look=(0,0),L=(.25,-.05,.0) if t<25.7 else Lu(t,(25.7,(.25,-.05,0)),(25.95,(.36,-.20,.24),'o')),R=(-.25,-.05,.0) if t<25.7 else Lu(t,(25.7,(-.25,-.05,0)),(25.95,(-.36,-.20,.24),'o')),Lf=(.05,.6,.8),Rf=(.05,.6,.8),Lx=(rad(-70)*sm(t,25.7,25.9),0,0),Rx=(rad(-70)*sm(t,25.7,25.9),0,0)); k=smr(u,0,d); camera((.12,-3.75+.45*k,.95+sh),(0,.1,.88+sh),32,4.5,t,.5,foc=(0,-.05,.8))
SIT=dict(y=.52,bob=.10,fL=(.10,-.31,.20,.15),fR=(-.10,-.31,.20,.15))
@S('home','Lhome','me')
def s10(t,u,d):
    WC(1); ph,a=onphone(t); w=sm(t,28.2,28.6); g=sm(t,29.55,29.7); a['R']=(-.055+.012*sin(t*18)*(29.4<t<29.9),-.275,.140-.012*g)
    A.me.pose(**SIT,ph=ph,hp=.20-.05*w,hy=lag(lambda q:K(q,(27.3,0),(27.55,-.28),(28.1,-.28),(28.35,0)),t),hr=.06*sin(t*1.4),look=(K(t,(27.3,0),(27.45,-.8),(28.05,-.8),(28.25,0)),-.45),up=bl(t,.55),lo=.5,brows=((.1+.5*w,.42*w),(.1+.5*w,.42*w)),m=(.050-.010*(1-w),.10+.5*env(t),lp(-.4,.55,w)),mk=dict(sk=.25*w),sweat=(t*.5)%1 if w>.5 else 0,**a); k=smr(u,0,d); camera((.55-.35*k,-2.05+.25*k,1.10),(0,.45,.93),30,2.6,t,.5,foc=(0,.2,.95))
def calm(t,**k): a=dict(k=1.,shut=None,eye=.1 if (t%2.3)<.12 else 1.,m=(.072,0,.95),bob=.006*br(t),L=(.33,-.10,-.22),R=(-.33,-.10,-.22),brow=(0,0)); a.update(k); return a
@S('chat','Lchat','sm','pad')
def s11(t,u,d):
    WC(0); p=K(t,(30.45,.0),(30.80,1,'bk')); A.S.pad.at(0,.1,0,p); A.S.pad.o.scale=(max(.001,p)*.80,max(.001,p*6.5),max(.001,p)); q=K(t,(30.72,0),(31.05,1,'bk')); g=0.
    A.sm.pose(**calm(t,x=0,y=0,z=.30*p,k=max(.001,q*1.05),grow=0.,brow=(.15,.0),roll=.03*sin(t*1.5),look=(0,0))); k=smr(u,0,d); camera((.12-.12*k,-3.1+1.05*k,.80),(0,0,.66),32,3.6,t,.35,foc=(0,-.25,.65))
@S('chat','Lchat','sm','pad')
def s12(t,u,d):
    WC(0); A.S.pad.at(0,.1,0,1); A.S.pad.o.scale=(.80,6.5,1); g=K(t,(35.75,0),(36.15,1,'bk')); w=sm(t,36.55,36.9); sh=sm(t,36.3,37.4); q=t
    A.sm.pose(z=.30,k=1.05,grow=g,sq=1-.10*sm(t,35.6,35.75)+.10*sm(t,35.75,35.95)+.02*sin(t*40)*sh,roll=.03*sin(t*45)*sh,eye=1.-.0*w if t<36.7 else 1,shut='happy' if t>36.75 else None,look=(K(t,(35.3,0),(35.45,-.9),(35.75,-.9),(35.9,.9),(36.3,.9),(36.45,0)),0),m=(lp(.072,.115,sh),.55*sh*(.7+.3*sin(t*30)),1.),brow=(.9*sm(t,35.4,35.6),.0),L=lp(V((.34,-.12,-.18)),V((.27,-.27,-.02)),w),R=lp(V((-.34,-.12,-.18)),V((-.27,-.27,-.02)),w),bob=.10*max(0,sin(pi*cl((t-35.75)/.4))),tear=.35*sm(t,37,37.4)); k=smr(u,0,d); camera((0,-2.15-.55*k,.80),(0,0,.76),32,3.6,t,.5+sh,foc=(0,-.28,.8))
def laugh(o,t,a=1.,**k):
    """the big laugh: fast shaking, slapping the knee, throwing the head back"""
    c=(t*1.55)%1; th=sm(c,.0,.25)-sm(c,.55,.85); s=sin(t*31); d=dict(shut='squeeze',m=(.140+.01*s,.95+.15*s,.95),tear=1.05+.12*s,spray=t,pitch=lp(.42,-.38,th),bob=.02*s-.03*(1-th),roll=.10*sin(t*4.7),sq=1+.035*s,L=lp(V((.22,-.33,-.26+.10*sin(t*24))),V((.20,-.32,-.08)),th),R=lp(V((-.44,-.10,.10)),V((-.20,-.32,-.08)),th),Lf=(.1,.4,.5),Rf=(.1,.4,.5),brow=(.8,.0),fR=(-.13,0,.05*max(0,sin(t*12)),0)); d.update(k); o.pose(**d)
@S('chat','Lchat','sm','pad')
def s13(t,u,d):
    WC(0); A.S.pad.at(0,.1,-.02*abs(sin(t*12)),1); A.S.pad.o.scale=(.95,6.5,1); laugh(A.sm,t,z=.30,k=1.08); k=u/d; camera((.65*sin(u*1.3),-2.55-.25*sin(u*2),.80+.2*sin(u*1.7)),(0,0,.80),32,3.6,t,1.8,roll=.06*sin(u*2.2),foc=(0,-.28,.8))
@S('home','Lhome','me','sm','s2')
def s14(t,u,d):
    WC(1); ph,a=onphone(t); w=lag(lambda q:sm(q,40.5,40.7),t); A.me.pose(**{**SIT,'x':-.33},ph=ph,hp=.12-.12*w,hy=lag(lambda q:K(q,(40.75,0),(41.0,.75,'o'),(41.7,.75),(41.95,0,'o')),t),look=(K(t,(40.7,0),(40.8,.9),(41.65,.9),(41.8,0)),-.3*(1-w)),up=1.0,lo=.95,pu=.7,brow=(1.2,.35),m=(.036,.35+.05*sin(t*20),-.7),side=-.08*w,**a)
    laugh(A.sm,t,x=.40,y=.42,z=.42,k=.92,fL=(.12,-.22,.10,-.5),fR=(-.12,-.22,.10+.06*sin(t*20),-.5)); hide(A.s2.root,False); A.s2.pose(x=0,y=0,z=-9)
    k=smr(u,0,d); camera((.05,-3.15+.3*k,1.12),(.03,.4,.88),31,3.2,t,1.,foc=(0,.2,.9))
@S('chat','Lchat','sm')
def s15(t,u,d):
    WC(0); a=lag(lambda q:K(q,(42.9,-.3),(44.3,2*pi*.98,'io'),(46.5,2*pi*-.05,'io')),t); x=(a/(2*pi)-.5)*.62; s=sin(t*30)
    # rolls like a ball: pivot at his middle, so shift the root under him
    A.sm.pose(x=x,y=0,z=-.18,k=1.12,roll=a,shut='squeeze',m=(.145,1.0+.12*s,.95),tear=1.1+.15*s,spray=t,L=(.24,-.31,-.12+.03*s),R=(-.24,-.31,-.12-.03*s),bob=.0,fL=(.13+.30*sin(a),-.05,.18+.30*(1-cos(a)),0),fR=(-.13+.30*sin(a),-.05,.18+.30*(1-cos(a)),0),brow=(.9,0),sq=1+.03*s)
    k=smr(u,0,d); camera((.2*sin(u),-3.4+.3*k,.82),(0,0,.55),32,3.6,t,1.2,foc=(0,-.3,.5))
@S('stage','Lstage','me','sm')
def s16(t,u,d):
    WC(1); crowd(t,.6); w=sm(t,47.0,47.2); comic(t,up=.50,lo=.62,brow=(-.1,-.05),m=sp(t,k=-.25),hy=lag(lambda q:K(q,(46.5,.45),(46.75,.45),(47.0,0,'o')),t),look=(K(t,(46.6,.8),(46.85,0)),0),L=Lu(t,(47.1,(.27,-.16,.10)),(47.35,(.06,-.25,.22),'o'),(48.5,(.06,-.25,.22)),(48.8,(.27,-.2,.2))),Lf=(.1,.4,.6),Lx=(0,rad(40),0),x=-.30); laugh(A.sm,t,x=.42,y=.60,k=.95); k=smr(u,0,d); camera((-.05,-2.95+.3*k,1.05),(.03,0,.96),32,2.8,t,.4,foc=(-.2,-.25,1.05))
@S('fr_room','Lfr','fr')
def s17(t,u,d):
    WC(1); ph,a=onphone(t); g=lag(lambda q:sm(q,50.4,50.55),t); f=lag(lambda q:sm(q,50.9,51.05),t); a['L']=lp(V(a['L']),V((.30,-.20,.66)),g); a['Lf']=(.95*g+.45*(1-g),.0,.9); a['Lp']=(.9,.1,-.5); a['Lx']=(rad(-70)*(1-g),0,0); ph=((-.06,-.300,.190),(rad(24),0,pi)); a['R']=(-.085,-.275,.135)
    A.fr.pose(ph=ph,hp=lp(.18,-.16,g),hr=.10*g*sin(t*5),hy=-.25*f,side=.08*g,look=(0,-.5*(1-g)),up=.85 if g<.5 else .38,lo=.75 if g<.5 else .9,brows=((.6,.0),(.6+.8*f,.1)),m=(.066,.15+.6*env(t),1.15),mk=dict(sk=.2*f),bob=.02*hop(t,120)*g,twist=.25*f,**a); k=smr(u,0,d); camera((.30-.2*k,-2.2+.35*k,.98),(0,0,.95),33,2.8,t,.6,foc=(0,-.25,1.0))
@S('chat','Lchat','jokes','me')
def s18(t,u,d):
    WC(0); X=(-.34,.34,.32,-.34,.02,-.30,.33,-.06,.24,-.25); Zs=(0,0,.27,.38,.52,.76,.78,1.10,1.36,1.38); hit=0
    for i,o in enumerate(A.S.J):
        t0=51.95+.21*i; z=K(t,(t0,3.3),(t0+.30,Zs[i],'i')); im=t-t0-.30; q=1+.2*exp(-8*im)*cos(im*26) if im>0 else 1; o.at(X[i],-.10+.05*(i%3),z,1,.10*sin(i*2.3)*cl(im*9+1) if im>-.1 else .3); o.o.scale=(.74/sqrt(q),.74,.74*q); o.o.rotation_euler=(0,.10*sin(i*2.3),.08*sin(i)); hit+=exp(-9*im)*sin(im*55) if im>0 else 0
    sk=lag(lambda q:sm(q,52.05,53.6),t); A.me.pose(y=.42,z=.80*sk,hp=.05+.05*sin(t*20)*exp(-3*((t*4.76)%1)),hr=.12*sin(t*4),up=.46,lo=.6,brow=(.3,.4),m=(.036,.12,-.8),L=(.40,-.25,.52),R=(-.40,-.25,.52),Lf=(0,.7,.8),Rf=(0,.7,.8),Lx=(rad(-60),0,0),Rx=(rad(-60),0,0),look=(0,.3)); k=smr(u,0,d); camera((0,-3.7+.35*k,1.02+.02*hit),(0,0,.96+.02*hit),32,4.5,t,.6,foc=(0,-.1,.95))
@S('kit','Lkit','au')
def s19(t,u,d):
    WC(0); ph,a=onphone(t); a['R']=(-.055+.02*sin(t*13)*(t>56),-.275,.140+.012*sin(t*17)*(t>56)); g=sm(t,57.2,57.6); s_=0; A.au.pose(ph=ph,hp=.20,hr=.10+.03*sin(t*1.6),hy=.08*sin(t*.9),look=(0,-.5),up=bl(t,.60),lo=.3,brow=(.55,.55),m=(.036,.08+.35*env(t),-.75),bob=.010*br(t)-.02*g,sq=1-.02*g,**a); k=smr(u,0,d); camera((-.65+.45*k,-3.1+.95*k,1.05),(0,0,.94),32,3,t,.5,foc=(0,-.25,.95))
@S('hos','Lhos','un')
def s20(t,u,d):
    WC(0); A.S.ecg.location.z=1.13*0; A.un.pose(x=-.12,y=1.05,z=.0,bob=.18,lean=-.22,hp=.10+.02*br(t),hr=.14,hy=.25+.10*sin(t*1.3),up=bl(t,.36),lo=.25,brow=(.5,.55),m=(.034,.10+.15*max(0,sin(t*3)),-.8),L=(.34,-.20,.13),R=(-.34,-.20,.13) if t<59.2 else Lu(t,(59.2,(-.34,-.20,.13)),(59.6,(-.40,-.28,.42),'o')),Rf=(.1,.4+.3*sin(t*12),.6),Rx=(rad(-60),0,0),fL=(.1,-.35,.10,0),fR=(-.1,-.35,.10,0)); A.S.blan.scale=(1.15,1.45,1+.03*br(t)); k=smr(u,0,d); camera((.75-.35*k,-2.75+.35*k,1.45),(-.02,.85,1.00),31,3.6,t,.4,foc=(-.1,.8,1.1))
@S('home','Lhome','pov')
def s21(t,u,d):
    WC(1); k=smr(u,0,d); A.pp.o.location=(0,-1.2,1.0+.004*sin(t*2)); A.pp.o.rotation_euler=(rad(-6),0,rad(-7+5*k)); A.pp.o.scale=(2.2,)*3; camera((.02,-2.15+.12*k,1.04),(0,-1.2,.985),33,3.,t,.5,foc=(0,-1.215,1.05))
@S('home','Lhome','me')
def s22(t,u,d):
    WC(1); ph,a=onphone(t); g=t>63.95; p=lag(lambda q:sm(q,64.0,64.1)-sm(q,64.25,64.4),t); a['R']=(-.055,-.275,.140-.03*p); n=lag(lambda q:sm(q,63.1,63.3)-sm(q,63.5,63.7),t); A.me.pose(**SIT,ph=ph,hp=.16+.12*n,hr=.06*sin(t*1.7),look=(0,-.45) if t<64.6 else (0,0),up=bl(t,.58),lo=.5,brow=(.15+.4*n,.12),m=(.046,.6*env(t),.35),**a); k=smr(u,0,d); camera((-.40+.2*k,-1.85+.2*k,1.08),(0,.45,.95),31,2.6,t,.5,foc=(0,.2,.98))
def dance(t,a=1.,**k):
    b=beat(t); s=sin(pi*b); h=hop(t); d=dict(ga='ok',shut='happy',m=(.055,.65+.3*h,1.),bob=.10*h*a,sq=1+.09*(h-.45),roll=.24*s*a,tw=.35*sin(pi*b/2),wig=.5*sin(pi*b+.7),L=(.32,-.10,.18*s+.04),R=(-.32,-.10,-.18*s+.04),Lf=(0,.7,.8),Rf=(0,.7,.8),fL=(.10,0,.09*max(0,s),0),fR=(-.10,0,.09*max(0,-s),0),x=.10*s); d.update(k); return d
@S('chat','Lchat','ok','pad')
def s23(t,u,d):
    WC(0); q=K(t,(65.72,.3),(66.0,1,'bk')); A.S.pad.at(0,.1,0,1); A.S.pad.o.scale=(.80,6.5,1); g=K(t,(66.45,0),(66.75,1,'bk')); A.ok.pose(z=.30,k=q*1.35,ga='ok',grow=g,brow=(.8*g,0),look=(K(t,(66.1,0),(66.2,-.9),(66.5,-.9),(66.65,.9),(66.9,0)),0),m=(.040+.012*g,.0+.35*sm(t,66.8,67.),1),bob=.10*max(0,sin(pi*cl((t-66.45)/.4))),L=(.3,-.1,-.1+.25*g),R=(-.3,-.1,-.1+.25*g),wig=.3*sin(t*9)*g); k=smr(u,0,d); camera((.1,-2.75-.25*k,.98),(0,0,.90),32,3.6,t,.5,foc=(0,-.15,.9))
def dim(k):
    for i,o in enumerate(COLS['Lchat'].objects): o.data.energy=(115,26,60)[i]*k
@S('chat','Lchat','disco','ok','s2','s3','pad')
def s24(t,u,d):
    world('#5a4a9a',.34); A.S.disco(t,True); dim(.55); A.S.confetti(t); A.S.pad.at(0,.25,0,1); A.S.pad.o.scale=(1.25,8,1); f=lag(lambda q:2*pi*sm(q,68.85,69.35),t)
    A.ok.pose(**dance(t,y=-.05,z=.30,k=1.35,yaw=f)); b=beat(t); s=sin(pi*b)
    for o,x,ph in((A.s2,-.62,0),(A.s3,.62,1)): o.pose(x=x,y=.75,z=.30,k=.72,shut='happy',m=(.10,.7,1),bob=.14*hop(t+.12),roll=-.2*s,L=(.40,-.1,.30+.1*s),R=(-.40,-.1,.30-.1*s),Lf=(.8,0,.6),Rf=(.8,0,.6))
    camera((.9*sin(u*.95-.7),-3.4+.3*sin(u*1.4),.95+.15*sin(u)),(0,.1,.98),32,3.6,t,1.,roll=.05*sin(pi*beat(t)/2),foc=(0,-.2,.95)); 
@S('hos','Lhos','un','ok','disco')
def s25(t,u,d):
    world('#8a8ad0',.35); A.S.disco(t,True); A.S.confetti(t,True,.5); s=sin(pi*beat(t)); w=lag(lambda q:sm(q,71.3,71.45),t)
    A.un.pose(x=-.12,y=1.05,bob=.18+.012*hop(t),lean=-.22,hp=.12,hy=.30+.20*s*w,hr=.06,up=1.0,lo=.95,pu=.62,brow=(1.3,.25),m=(.034,.55,-.5),look=(.75,-.45),L=(.34,-.20,.13),R=(-.34,-.20,.13),fL=(.1,-.35,.10,0),fR=(-.1,-.35,.10,0)); A.S.blan.scale=(1.15,1.45,1)
    A.ok.pose(**{**dance(t),'x':.36+.10*s,'y':-.55,'z':.0,'k':1.0,'yaw':-.25+lag(lambda q:2*pi*sm(q,72.3,72.8),t)}); k=smr(u,0,d); camera((.30-.30*k,-3.75+.25*k,1.40),(.10,.4,.86),31,4.2,t,.9,roll=.03*s,foc=(.2,.2,.95))
@S('kit','Lkit','au','ok')
def s26(t,u,d):
    WC(0); ph=((-.10,-.36,.16),(rad(60),0,pi)); g=K(t,(73.75,.1),(74.05,1,'bk')); s=sin(t*30); w=lag(lambda q:sm(q,73.85,73.95),t)
    A.au.pose(ph=ph,L=(.06,-.30,.10),R=(-.20,-.32,.09),Lf=(.4,.1,.3),Rf=(.4,.1,.3),Lx=(rad(-70),0,0),Rx=(rad(-70),0,0),lean=-.12*w,hp=-.02,hy=-.35*w,up=1.0,lo=.95,pu=.65,brow=(1.2,.3),m=(.034,.5,-.4),look=(-.7,-.1))
    A.ok.pose(x=-.32,y=-.50,z=.62,k=.72*g,ga='ok',shut='happy',m=(.058,1.0+.1*s,1),bob=.03*abs(sin(t*15)),roll=.18*sin(t*9),pitch=-.1+.1*s*.4,yaw=.25,wig=.4*sin(t*14),L=(.28,-.2,.12),R=(-.28,-.2,.12),sq=1+.04*s); k=smr(u,0,d); camera((.02,-2.85+.2*k,1.10),(-.12,-.1,.96),31,3.2,t,1.,foc=(-.1,-.4,1.0))
@S('kit','Lkit','Lang','au')
def s27(t,u,d):
    WC(0); a=sm(t,76.7,79.5); 
    for o in COLS['Lang'].objects: o.data.energy=22*a
    ph,q=onphone(t); g=lag(lambda q_:sm(q_,76.4,76.65),t); j=.004*sin(t*50)*a; ph=(lp(V(ph[0]),V((.26,-.10,.02)),g),(rad(24+40*g),0,pi)); A.au.pose(ph=ph,x=j,L=lp(V((.075,-.275,.135)),V((.27,-.06,-.02)),g),R=lp(V((-.055,-.275,.135)),V((-.25,-.02,.02)),g),Lf=(.7,.1,.4),Rf=(.45+.5*g,.1,.6),Lx=(rad(-70)*(1-g),0,0),Rx=(rad(-70)*(1-g),0,0),hp=lp(.20,.10,g),hy=0,hr=.03*sin(t*30)*a,look=(0,-.5*(1-g)+.1*g),up=lp(1.0,.55,g) if t<77.5 else lp(.55,.42,sm(t,77.5,78)) ,lo=lp(.9,.62,g),brow=(lp(.9,-.75,g),lp(.2,-.62,g)),m=(.036,.0 if t>76.6 else .6*env(t),lp(-.3,-1.1,g)),sq=1+.02*a+.01*sin(t*8)*a); k=smr(u,0,d); camera((0,-2.75+1.10*k,1.02+.03*k),(0,0,.95+.09*k),32,2.8,t,.3,foc=(0,-.25,1.0))
@S('kit','Lkit','Lang','au')
def s28(t,u,d):
    WC(0); 
    for o in COLS['Lang'].objects: o.data.energy=18
    e=env(t); f=lag(lambda q:K(q,(79.9,(.25,-.25,.30)),(80.15,(.12,-.42,.42),'o'),(80.9,(.16,-.38,.40)),(81.2,(.10,-.44,.44),'o'),(82.0,(.14,-.40,.40)),(82.3,(.16,-.36,.38)))[0],t); c=.03*sin(t*22)
    A.au.pose(L=(f,-.40,.40+c),Lf=(.92,.05,.9),Lx=(rad(8),0,0),R=(-.27,-.05,.06),Rf=(.95,.1,.8),lean=.12+.05*e,hp=-.02-.10*e,hy=.10*sin(t*4),hr=.05*sin(t*7),up=.62,lo=.62,brow=(-.8,-.62),m=(.052,.35+.75*e,-.35),bob=.02*e); g=A.au.hand[0]['g']; g[0].rotation_euler=(0,0,0); g[1].rotation_euler=(0,0,0); k=smr(u,0,d); camera((-.18,-1.95+.15*k,.93),(0,0,1.00),31,2.6,t,1.1+e,roll=-.05,foc=(0,-.3,1.0))
@S('home','Lhome','me','tele')
def s29(t,u,d):
    WC(1); hide(A.tp.o); w=.03*sin(t*19); g=K(t,(82.5,0),(82.75,1,'bk')); e=env(t); A.me.pose(y=-.15,bob=.02*e,L=(.33,-.20,.10+.44*g+w),R=(-.33,-.20,.10+.44*g-w),Lf=(-.02,.6,.7),Rf=(-.02,.6,.7),hy=lag(lambda q:.30*sin(q*13)*(1-sm(q,83.5,83.8)),t),hp=-.03*e,up=1.0,lo=.85,pu=.8,brow=(1.0,.45),m=(.044,.15+.8*e,-.35),sweat=(t*.9)%1+.01,lean=.06); k=smr(u,0,d); camera((.2-.1*k,-2.45+.25*k,1.08),(0,-.1,.97),31,2.8,t,.9,foc=(0,-.4,1.0))
def stern(t,**k): a=dict(ga='palm',brow=(-.45,-.42),m=(.036,.0,-.55),eye=.08 if (t%2.1)<.11 else .85,L=(.29,-.04,-.16),R=(-.29,-.04,-.16),bob=.004*br(t)); a.update(k); return a
@S('chat','Lchat','ok','pad')
def s30(t,u,d):
    WC(0); q=K(t,(85.42,.2),(85.72,1,'bk')); A.S.pad.at(0,.1,0,1); A.S.pad.o.scale=(.80,6.5,1); A.ok.pose(**stern(t,z=.30,k=1.4*q,grow=0. if t<87.3 else K(t,(87.3,0),(87.6,1,'bk')))); k=smr(u,0,d); camera((-.10+.1*k,-3.1+.5*k,.95),(0,0,.90),32,3.6,t,.3,foc=(0,-.15,.8))
@S('kit','Lkit','au','tab','ok')
def s31(t,u,d):
    WC(0); A.S.steamf(t); w=lag(lambda q:sm(q,89.3,89.5),t); mu=lag(lambda q:sm(q,89.75,90.1),t); A.au.pose(x=.16,y=.30,hp=.20,hy=-.22,look=(-.35,-.45),up=bl(t,.62),lo=.5,brows=((-.3+.9*w,-.25+.3*w),(.1+.9*w,-.1+.2*w)),m=(.034,.0,-.35),L=(.07,-.21,.24),R=(-.07,-.24,.20),Lf=(.5,.1,.3),Rf=(.5,.1,.3),Lp=(.9,.1,-.4),Rp=(-.9,.1,-.4)); A.ok.pose(**stern(t,x=-.36,y=-.44,z=.525,k=.72,brow=(lp(-.45,.9,mu),lp(-.42,0,mu)),m=(.036+.012*mu,.0,lp(-.55,1.,mu)),look=(K(t,(89.4,0),(89.5,.9),(89.75,.9),(89.85,0)),0),wig=.5*sin(t*40)*mu,sq=1-.08*mu)); k=smr(u,0,d); camera((-.35+.25*k,-3.15+.25*k,1.20),(-.05,-.05,.98),31,3.4,t,.4,foc=(-.2,-.35,1.0))
@S('kit','Lkit','au','tab','ok','disco')
def s32(t,u,d):
    on=t>90.42; world('#6a5ab0' if on else '#cfe6f5',.34 if on else .55); A.S.disco(t,on); A.S.confetti(t,on,-.1); A.S.steamf(t); g=K(t,(90.35,0),(90.55,1,'bk')); s=sin(pi*beat(t)); q=lag(lambda q_:sm(q_,90.5,90.6),t); z=lag(lambda q_:sm(q_,92.1,92.4),t)
    A.au.pose(x=.20,y=.30+.05*q,lean=-.10*q,hp=.05+.1*z,hy=-.22*(1-z),look=(-.35*(1-z),-.35*(1-z)),up=lp(1.05,.40,z),lo=lp(.95,.6,z),pu=lp(.6,1.,z),brow=(lp(1.4,-.1,z),lp(.2,.1,z)),m=(.040,.75*(1-z),-.5),L=(.34,-.18,.24) if z<.3 else (.30,-.10,.05),R=(-.34,-.18,.24) if z<.3 else (-.12,-.26,.60),Lf=(0,.7,.8),Rf=(0,.5,.6),Lx=(rad(-60)*(1-z),0,0),Rx=(rad(-60)*(1-z),0,0))
    A.ok.pose(**{**dance(t),'ga':'palm','gb':'rock','u':cl(g,0,1.08),'x':-.36+.07*s,'y':-.44,'z':.525,'k':.80,'yaw':lag(lambda q_:2*pi*sm(q_,91.45,91.9),t),'L':(.32,-.1,.24+.08*s),'R':(-.32,-.1,.24-.08*s),'Lf':(.9,0,.5),'Rf':(.9,0,.5),'m':(.058,.85+.2*hop(t),1.)}); k=smr(u,0,d); camera((-.05+.2*sin(u),-3.05-.3*k,1.2),(-.03,-.05,1.0),31,3.6,t,1.1,roll=.04*s,foc=(-.15,-.35,1.0))
