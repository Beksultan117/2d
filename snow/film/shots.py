from chars import *; from setx import *; from setl import *; from setk import *
from timing import D,C,NAMES,ORDER,shot_at
import json
S=G=X=R=H=KK=None; HS=[1.]; L_=D['L']; SN=D['S']
EF=os.path.join(os.path.dirname(os.path.abspath(__file__)),'env.json'); ENV=json.load(open(EF)) if os.path.exists(EF) else None
def env(t):
    if not ENV: return .5+.5*sin(t*22) if SN[0]<t<SN[0]+1.4 or SN[1]<t<SN[1]+1.4 else 0
    i=t*100; k=int(i); return lp(ENV[k],ENV[k+1],i-k) if 0<=k<len(ENV)-1 else 0
def br(t,s=0,f=1.): return sin(t*2*pi*.42*f+s)
class Drops:
    """drips: list of (t0, x,y,z, vx,vy,vz, r, floor)"""
    def __init__(s,n): use('drops'); s.b=Bits(n,mat('#d6ebfa',.03,alpha=.78,coat=1,cr=.02,spec=1),2); s.n=n
    def set(s,t,ev):
        P=[];R_=[];Q=[]
        for (t0,x,y,z,vx,vy,vz,r,fl) in ev:
            u=t-t0; 
            if u<-.45 or u>1.6: continue
            if u<0: P.append((x,y,z)); g=1+u/.45; R_.append(r*g); Q.append((.8,.8,1.15+.3*g)); continue
            q=z+vz*u-4.9*u*u
            if q<=fl:
                continue
            P.append((x+vx*u,y+vy*u,q)); sp=min(1.5,abs(vz-9.8*u)*.16); R_.append(r); Q.append((.85,.85,1.1+sp))
        k=len(P); P+=[(0,0,-50)]*(s.n-k); R_+=[.001]*(s.n-k); Q+=[(1,1,1)]*(s.n-k); s.b.set(P[:s.n],np.array(R_[:s.n]),Q[:s.n])
class Sparks:
    def __init__(s,n): use('sparks'); s.n=n; s.b=Bits(n,glow('#ffd98a',9),1)
    def set(s,t,ev):
        P=[];Z=[]
        for (t0,p,v,life,r) in ev:
            u=(t-t0)/life
            if 0<=u<1 and len(P)<s.n: w=(1-(1-u)**2.6)*life; P.append((p[0]+v[0]*w,p[1]+v[1]*w,p[2]+v[2]*w-.35*(t-t0)**2)); Z.append(max(.0005,r*(1-u)**.8*(.6+.4*sin(t*34+len(P)*1.7))))
        k=len(P); s.b.set(P+[(0,0,-50)]*(s.n-k),np.array(Z+[.0005]*(s.n-k)))
def build():
    global S,G,X,R,H,KK,DR,WR,LI,CR,GB,POP,SCF,DLT,SP
    S=Snowman(); G=Lily(); X=SetX(); R=SetL(); H=SetH(); KK=SetK(); DR=Drops(70); SP=Sparks(60)
    # exterior lights
    use('Lnight'); light('AREA',(-5,-7,7),430,'#7fa6ff',4,(0,-1,0)); light('AREA',(5,-9,6),170,'#6f8fe0',4,(1,-1,.5))
    use('Lwin'); light('AREA',(0,.55,1.45),38,'#ffb25e',1.0,(0,-2,.8),sy=1.1); light('POINT',(1.42,-.32,1.75),7,'#ffb060',.06)
    use('Lin'); light('AREA',(-.9,1.6,2.1),25,'#ffecd8',.8,(0,0,1.0)); light('AREA',(1.0,1.4,.9),7,'#ffc793',.6,(0,0,1.0))
    use('Lhand'); light('AREA',(.95,.75,1.50),5.5,'#ffd9a8',.28,(.29,-.03,1.27))
    use('Lface'); light('AREA',(1.6,.2,1.7),11,'#ffe2c4',.7,(0,-1,1.1)); light('AREA',(0,.55,1.45),40,'#ffdcb6',1.0,(0,-2,.8),sy=1.1)
    use('Lkid6'); light('AREA',(R.fx+1.35,.75,1.45),11,'#ffe4c8',.5,(R.fx+.62,-.72,.95))
    use('Lsn7'); light('AREA',(R.fx+.10,1.02,2.02),13,'#ffe0c0',.55,(R.fx+.02,.30,1.12)); light('AREA',(R.fx-1.1,1.1,1.1),7,'#ffd0a0',.5,(R.fx+.02,.30,1.0))
    use('Lkid8'); H.kid=light('AREA',(.95,0,1.25),1,'#ffe6cf',.35,(.44,1,.9)); use('Lkid8b'); KK.kid=light('AREA',(-.95,0,1.25),1,'#e6e6ff',.35,(-.4,-1,.9))
    use('Ldoor'); DLT=[light('AREA',(2.25,.55,1.35),1,'#ffd6a8',.9,(.4,-1.2,1.0),sy=1.7),light('AREA',(1.55,-1.35,2.0),1,'#ffd2a0',.7,(2.2,-.1,1.0))]
    # fairy lights wrapped around him
    use('wrap'); WR=[]; wm=[glow(c,.31+.01*i) for i,c in enumerate(LC)]; WR.append(wm); wr=mat('#17301f',.6)
    for par,cz,rad_,z0,z1,tn,ph in((S.b,.31,.366,.08,.545,2.15,.3),(S.md,.17,.274,.02,.245,1.35,1.9)):
        q=[]; n=int(46*tn/2)
        for i in range(n+1):
            u=i/n; a=ph+u*tn*2*pi; z=lp(z0,z1,u); r=sqrt(max(.01,rad_**2-(z-cz)**2))+.012; q.append((r*sin(a),-r*cos(a)*.985,z+.010*sin(a*3)))
        tube(par,q,.0058,wr,res=3,bev=2)
        for i in range(1,n,2): p=V(q[i]); o=V((p.x,p.y,(p.z-cz)*1.0)).normalized(); e=empty(par,tuple(p+o*.010)); e.rotation_mode='QUATERNION'; e.rotation_quaternion=o.to_track_quat('-Z','Y'); ico(e,.0185,wm[(i//2)%5],2,(0,0,-.022),(1,1,1.55)); cyl(e,.0105,.0115,.018,mat('#1d3a2a',.5),(0,0,.0),seg=10,bev=0)
    LI=[light('POINT',(0,-.62,.45),0,'#ffb0a0',.25,p=S.b),light('POINT',(.55,-.35,.8),0,'#b8d8ff',.2,p=S.b),light('POINT',(-.55,-.35,.8),0,'#ffe0a0',.2,p=S.b)]
    e=empty(S.bucket,(0,-.0,.232),(rad(-6),0,0)); vs=[(0,-.03,0),(0,.03,0)]+[((.115 if i%2==0 else .048)*sin(i*pi/5),0,(.115 if i%2==0 else .048)*cos(i*pi/5)) for i in range(10)]; obj(pymesh(vs,[(0,2+i,2+(i+1)%10) for i in range(10)]+[(1,2+(i+1)%10,2+i) for i in range(10)],mat('#ffd25a',.25,metal=.5,coat=1,em=2.4,emc='#ffb52e'),False),e,(0,0,.09))
    # gingerbread man in hand + crumbs
    use('ginger'); h=S.hand[1]['o']; GB=[]; e=empty(S.b); GB.append(ginger(e,.175,(0,0,0))); g2=ginger(e,.175,(0,0,0)); GB.append(g2); GB.append(e)
    for o in list(g2.children):
        if o.location.z>.5 or (o.type=='CURVE' and max(q.co.z for q in o.data.splines[0].bezier_points)>.45): bpy.data.objects.remove(o)
    use('crumbs'); CR=Bits(60,mat('#b5672c',.85),0)
    # popsicle for the fridge
    use('pop'); e=empty(S.b); POP=e; rbox(e,(.020,.009,.12),.004,mat('#d9b98a',.7),(0,0,.02)); rbox(e,(.085,.042,.165),.020,mat('#8fe3ff',.10,coat=1,em=.25),(0,0,.155),seg=5); rbox(e,(.0875,.0445,.055),.020,mat('#ff6fae',.10,coat=1,em=.25),(0,0,.21),seg=5)
    # scarf end caught in the fridge door
    use('stuck'); SCF=[Ribbon(empty(),S.kn,.098,.026,0,1,us=.42,vs=1.7)]+[Ribbon(empty(),S.kw,.1005,.0285,a,a+.055,4,us=.42,vs=1.7) for a in(.74,.86)]+[Ribbon(empty(),S.kw,.011,.011,0,1,4) for _ in range(6)]
def wrapon(k,t):
    for i,m in enumerate(WR[0]): m.node_tree.nodes['E'].inputs[1].default_value=.10+k*(9.5+2.5*sin(t*9+i*2.2))
    for l,e in zip(LI,(9,6,6)): l.data.energy=e*k
def look_at(sn,cam_): pass
W0='#0d1c3c'
# ================================================================= shots
def s1(t):
    show('snowman','X','Xcur','Xin','sky','flakes','Lnight','Lin','Lhand','Xout'); world(W0,1.0); sc.view_settings.exposure=.25; X.flakes(t+4)
    hit=max(exp(-((t-.06)/.040)**2),exp(-((t-.33)/.040)**2)); kn=K(t,(-.2,1),(.06,0,'i'),(.18,1,'o'),(.24,1),(.33,0,'i'),(.46,.9,'o'),(.9,.7))
    y=-.415; lx=K(t,(0,0),(.55,0),(.68,-.75,'o'),(.98,-.75),(1.10,.65,'o'),(1.36,.65),(1.48,0,'o')); hr=K(t,(1.35,0),(1.62,.16,'back'),(2.3,.17)); big=K(t,(1.38,1.0),(1.55,1.18,'back'),(2.3,1.15)); b=blinkf(t,(.58,1.37),.10)
    wv=K(t,(1.42,0),(1.66,1,'back')); ww=sin((t-1.66)*14)*wv; f=lambda u: K(u,(1.35,0),(1.62,.16,'back'),(2.3,.17)); tl=(lag(f,t)-hr)*.5
    R_=V((-.262,-.385,1.215)).lerp(V((-.285,-.335,1.285)),kn).lerp(V((-.298+.042*ww,-.37,1.235)),wv)
    HS[0]=1.38
    S.pose(x=.02,y=y,yaw=pi,bob=.055+.004*br(t)-.004*hit,hp=.03-.04*hit,hr=hr-.02*hit,hy=lx*.10,mr=.02*br(t,1,.5),eye=(1.10*big*(1+.04*hit),1.12*big*(1-.08*hit)),look=(lx,.12-.1*hit),shut='blink' if b else None,brow=(.55+.35*sm(t,1.38,1.6),.30+.10*sm(t,1.38,1.6)),m=(K(t,(0,.036),(1.4,.036),(1.6,.052,'back')),K(t,(0,.0),(1.02,.0),(1.12,.35,'o'),(1.34,.0),(1.45,0),(1.62,.62,'back'),(2.3,.55)),K(t,(0,.35),(1.4,.35),(1.6,.95,'back'))),nose=(.0,0),bk=(.03*sin(t*2)+.03*hit,0,.008*hit,0),L=(.50,-.02,.55),R=tuple(R_),Rf=(lp(.62,-.05,wv),lp(-.1,.7,wv),0),Rp=(-.8,.35,-.75),Rx=(lp(-.35,0,wv)-.25*(1-kn)*(1-wv),.35*ww,0),tail=(tl,tl*.5),puff=(0,0))
    fg=K(t,(1.02,0),(1.28,.62,'o'),(1.75,.34),(2.4,.22)); X.fog.default_value=fg; q=K(t,(1.02,.05),(1.4,.15,'o'),(2.4,.18)); X.fogo.scale=(q,q,q*.8)
    for i,c in enumerate(X.cand): c.scale=(1,1,2.1+.35*wob(t,2.6,i*2)); c.location.x=.0025*wob(t,2.2,i)
    k=smr(t,-.3,2.3); camera((lp(.17,.02,k),lp(2.16,1.78,k),lp(1.36,1.28,k)),(lp(-.01,-.015,k),0,lp(1.205,1.20,k)),31.5,2.0,t,.5+1.2*hit,foc=(0,-.05,1.18))
def s2a(t):
    show('snowman','X','Xcur','Xroom','Xout','sky','flakes','Lnight','Lwin'); world(W0,1.0); sc.view_settings.exposure=.30; X.flakes(t+4); X.fog.default_value=0; X.door.rotation_euler=(0,0,0)
    u=t-C['s2a']; d=sm(u,.75,1.35); S.pose(x=.05,y=-1.42,yaw=pi-.10,hp=.05+.22*d,sq=1-.025*d+.006*br(t),bk=(0,0,0,.10*d),L=(.46,-.03,.42),R=(-.46,-.03,.42),tail=(.02*wob(t),.02))
    k=smr(u,-.6,1.7); camera((lp(-2.5,-1.65,k),lp(-7.9,-5.9,k),lp(3.1,1.55,k)),(lp(.35,.42,k),-.3,lp(1.45,1.30,k)),33,2.4,t,.4,foc=(0,-1.3,1.0))
def s2b(t):
    show('snowman','X','Xcur','Xroom','Xout','sky','flakes','Lnight','Lface'); world(W0,1.0); sc.view_settings.exposure=.28; X.flakes(t+4)
    a=C['s2b']; w=L_[1]+2.05; d=K(t,(w-.05,0),(w+.45,1)); b=blinkf(t,(a+.35,w+.02),.13); s_=K(t,(w,0),(w+.22,1),(w+.6,-.6)); 
    S.pose(x=0,y=-1.08,yaw=pi-.62,hy=K(t,(a,.10),(w,.10),(w+.5,-.05)),hp=.0+.20*d,hr=.05*d,sq=1+.012*s_,eye=(1.12,1.12-.18*d),look=(.30-.25*d,.30-.75*d),shut='blink' if b else None,brow=(.55+.1*d,.36+.16*d),m=(.046,.02,-.30-.75*d),bk=(.02,0,0,.06*d),L=(.46,-.03,.44),R=(-.46,-.03,.44),tail=(.03*wob(t,1),.03))
    k=smr(t,a-.4,C['s3a']+.2); camera((lp(1.34,1.18,k),lp(-.27,-.32,k),lp(1.24,1.17,k)),(.02,-1.03,1.115-.02*d),30.5,1.6,t,.4,foc=(.12,-.88,1.13))
def door_k(t): o=L_[2]+.70; return K(t,(o,0),(o+.50,1,'bk'))
def s3a(t):
    show('snowman','lily','X','Xcur','Xroom','Xout','sky','flakes','Lnight','Lwin','Ldoor'); world(W0,1.0); sc.view_settings.exposure=.22; X.flakes(t+4); X.fog.default_value=0
    o=L_[2]+.70; dk=door_k(t); X.door.rotation_euler=(0,0,1.78*dk); DLT[0].data.energy=58*max(0,dk); DLT[1].data.energy=30*max(0,dk)
    f=lambda u: K(u,(o+.12,pi-.42),(o+.40,pi-1.12,'back')); yw=f(t); tl=(lag(f,t)-yw)*.20; j=K(t,(o+.12,0),(o+.22,.05,'o'),(o+.36,0,'i')); q=K(t,(o+.05,1),(o+.12,.95),(o+.22,1.05,'o'),(o+.38,.97),(o+.52,1))
    S.pose(x=.38,y=-1.12,yaw=yw,bob=j,sq=q,hp=K(t,(o,.20),(o+.30,0,'back')),bk=(0,0,K(t,(o+.12,0),(o+.24,.09,'o'),(o+.40,0,'bo')),0),L=(.46,-.05,.46),R=(-.46,-.05,.46),tail=(tl,.02))
    g=o+.28; yy=K(t,(o,.75),(g+.18,-.08,'o')); wk=1-sm(t,g+.05,g+.2); ph=t*17; ar=K(t,(g,0),(g+.10,-.25),(g+.34,1,'bk')); hop=abs(sin((t-g-.3)*9))*.03*sm(t,g+.3,g+.4); pf=lambda u: K(u,(o,.75),(g+.18,-.08,'o'))
    G.pose(x=2.20,y=yy,z=.16,yaw=-.60*sm(t,o+.2,g+.2),bob=hop+.012*abs(sin(ph))*wk,lean=.05-.10*ar,hy=-.12,hp=-.05*ar,sq=K(t,(g,1),(g+.10,.95),(g+.25,1.04,'o'),(g+.5,1)),L=(lp(.18,.36,ar),lp(-.12,-.12,ar),lp(.05,.36,ar)),R=(lp(-.18,-.36,ar),lp(-.12,-.12,ar),lp(.05,.36,ar)),Lf=(.1*(1-ar),.9,1),Rf=(.1*(1-ar),.9,1),fL=(.075,.09*sin(ph)*wk,.05*max(0,cos(ph))*wk,0),fR=(-.075,-.09*sin(ph)*wk,.05*max(0,-cos(ph))*wk,0),m=(.050,K(t,(g,.2),(g+.25,.85,'o'),(g+.8,.6)),.95),up=.98,look=(-.25,-.1),brow=(.55,.10),shut=None) if 0 else G.pose(x=2.20,y=yy,z=.16,yaw=-.60*sm(t,o+.2,g+.2),bob=hop+.012*abs(sin(ph))*wk,lean=.05-.10*ar,hy=-.12,hp=-.05*ar,sq=K(t,(g,1),(g+.10,.95),(g+.25,1.04,'o'),(g+.5,1)),L=(lp(.18,.36,ar),-.12,lp(.05,.36,ar)),R=(lp(-.18,-.36,ar),-.12,lp(.05,.36,ar)),Lf=(max(0,.1*(1-ar)),.9,1),Rf=(max(0,.1*(1-ar)),.9,1),fL=(.075,.09*sin(ph)*wk,.05*max(0,cos(ph))*wk,0),fR=(-.075,-.09*sin(ph)*wk,.05*max(0,-cos(ph))*wk,0),m=(.050,K(t,(g,.2),(g+.25,.85,'o'),(g+.8,.6)),.95),up=.98,look=(-.25,-.1),brow=(.55,.10),pig=((lag(pf,t,11,.25)-yy)*.0,(lag(pf,t,11,.25)-yy)*.8))
    k=smr(t,C['s3a']-.2,C['s3b']+.3); camera((lp(-1.45,-.95,k),lp(-3.75,-2.95,k),lp(1.55,1.30,k)),(lp(1.10,1.42,k),-.35,lp(1.06,1.02,k)),30,2.2,t,.4,foc=(lp(.6,2.2,sm(t,o,o+.4)),lp(-1.0,-.1,sm(t,o,o+.4)),1.1))
def s3b(t):
    show('snowman','X','Xout','sky','flakes','Lnight','Ldoor'); world(W0,1.0); sc.view_settings.exposure=.18; X.flakes(t+4); X.door.rotation_euler=(0,0,1.78); u=t-C['s3b']; DLT[0].data.energy=lp(44,70,sm(u,0,.25)); DLT[1].data.energy=6
    w=K(u,(.04,1.0),(.20,1.34,'bk'),(.7,1.24)); q=K(u,(.02,.97),(.18,1.045,'back'),(.4,1)); hz=K(u,(.06,0),(.16,.10,'o'),(.34,0,'bo'))
    S.pose(x=.38,y=-1.12,yaw=pi-1.12,hy=.05,hp=-.05,sq=q,eye=(w,w),look=(.05,.15),brow=(K(u,(.02,.5),(.18,1.15,'bk')),.12),m=(K(u,(.04,.036),(.24,.080,'bk')),K(u,(.04,.2),(.24,.85,'bk'),(.7,.72)),.95),bk=(.05*sin(u*20)*exp(-u*5),0,hz,-.1*hz),L=(.50,-.10,K(u,(.1,.5),(.4,.86,'bk'))),R=(-.50,-.10,K(u,(.1,.5),(.4,.86,'bk'))),Lf=(0,.8,0),Rf=(0,.8,0),tail=(.02*wob(t),.02))
    k=K(u,(0,0),(.22,.7,'o'),(.8,1)); c=lp(1.55,1.22,k); camera((.38+c*.955,-1.12+c*.30,1.15),(.45,-1.10,1.14),29,1.7,t,.5,foc=(.60,-1.02,1.15))
def s4(t):
    show('snowman','lily','L','Lliv','wrap','sparks'); world('#75645e',.55); u=t-C['s4']; on=.60; R.tick(t); lt=K(u,(on,0),(on+.05,1.25,'o'),(on+.20,1.0)); fl=sm(u,on-.02,on+.04); wrapon(lt,t); sc.view_settings.exposure=lp(-.55,.22,fl)
    a=K(u,(0,0),(on-.12,-.15),(on+.16,1,'bk')); q=K(u,(0,1),(on-.10,.90),(on+.10,1.09,'o'),(on+.28,.97),(on+.42,1.01),(1.6,1)); j=K(u,(on-.02,0),(on+.11,.07,'o'),(on+.25,0,'i')); sw=.05*sin((u-on)*9)*sm(u,on+.3,on+.5)
    S.pose(x=.16,y=.70,yaw=-.06,bob=j,sq=q,tilt=sw,hr=-sw*1.2,hp=-.08*max(0,a),shut='happy' if u<on-.02 or u>on+.55 else None,eye=(1.22,1.22),brow=(lp(.2,.8,max(0,a)),.1),m=(lp(.045,.080,max(0,a)),lp(0,.8,max(0,a)),.95),L=(lp(.34,.58,a),lp(-.24,-.10,a),lp(.55,1.12,a)),R=(lp(-.34,-.58,a),lp(-.24,-.10,a),lp(.55,1.12,a)),Lf=(0,.9,0),Rf=(0,.9,0),bk=(sw,0,j*.6,0),tail=(-sw,.02))
    r=random.Random(2); ev=[]
    for i in range(46): an=r.uniform(0,2*pi); el=r.uniform(-.5,1.2); z=r.choice((.25,.45,.62,.9,1.55)); q=.36 if z<.7 else .2; d=V((cos(an)*cos(el),sin(an)*cos(el)-.35,sin(el))); ev.append((C['s4']+on+r.uniform(0,.10),(.16+d.x*q,.70+d.y*q,z),tuple(d*r.uniform(.5,1.5)),r.uniform(.45,.95),r.uniform(.009,.019)))
    SP.set(t,ev)
    cl_=sm(u,on+.05,on+.2); cp=.5+.5*sin(u*24); hop=abs(sin(u*9.5))*.055*cl_; hx=lp(.16,.05+.07*cp,cl_)
    G.pose(x=-.52,y=.30,yaw=.42,hy=.22,hp=-.06,bob=hop,up=.9,look=(.45,.25),brow=(.5,.1),L=(hx,-.21,lp(.12,.36,cl_)),R=(-hx,-.21,lp(.12,.36,cl_)),Lf=(.05,.2,.6),Rf=(.05,.2,.6),Lp=(.7,.2,-.4),Rp=(-.7,.2,-.4),m=(.048,lp(.1,.75,cl_),.95),fL=(.075,0,hop*.8,0),fR=(-.075,0,hop*.8,0),pig=(0,.3*cos(u*19)*cl_))
    k=E(u/1.51,'o'); camera((lp(-.42,-.06,k),lp(-2.70,-2.45,k),lp(.86,1.0,k)),(lp(-.06,.0,k),.7,lp(.86,.90,k)),22.5,2.4,t,.5,foc=(.12,.40,1.0))
def s5(t):
    show('snowman','L','Lliv','ginger','crumbs'); world('#75645e',.55); u=t-C['s5']; R.tick(t); sc.view_settings.exposure=.12; e=C['s6']-C['s5']; n=e-.42
    br_=.36; bite=K(u,(0,0),(.17,.8,'o'),(br_-.05,1,'i'),(br_+.12,.15,'o'),(.80,0)); ch=max(0,sin((u-br_)*2*pi*3.4))*sm(u,br_+.05,br_+.12)*(1-sm(u,n-.1,n)); hide(GB[0],u>br_); hide(GB[1],u<=br_)
    pu=sm(u,br_,br_+.10)*(1-.35*sm(u,n,n+.2)); lx=K(u,(n,0),(n+.14,-1.0,'o')); 
    S.pose(x=.38,y=.42,yaw=.10+K(u,(n+.05,0),(n+.3,-.28,'back')),btn=1,hy=K(u,(n,0),(n+.22,-.45,'back')),hp=.05*bite-.03*ch,sq=1-.012*ch+.01*br(t),squash_head=1-.035*ch,puff=(pu*(1.0+.15*ch),pu*(1.18-.22*ch)),shut='happy' if .02<u<n-.04 else None,eye=(K(u,(n,1),(n+.2,1.28,'bk')),)*2,look=(lx,.05),brow=(.4+.25*ch+.5*sm(u,n,n+.2),.08),m=(K(u,(0,.05),(br_-.02,.065),(br_+.08,.042)),K(u,(0,.3),(br_-.05,1.0),(br_+.03,.05))+.18*ch+.22*sm(u,n+.02,n+.2),.5-.4*ch),mk=dict(off=.0012+.010*pu),L=(.40,-.28,.62),Lf=(.3,.4,0),R=(lp(-.40,-.150,bite),lp(-.34,-.44,bite),lp(.74,.935,bite)),Rf=(.72,.1,0),Rp=(-.8,.3,-.4),bk=(.03*ch,0,.01*ch,0),tail=(.01*wob(t),.01))
    GB[2].location=V((lp(-.40,-.150,bite)+.05,lp(-.34,-.44,bite)-.045,lp(.74,.935,bite)+.045)); GB[2].rotation_euler=(rad(-14)*bite,rad(-8+10*(1-bite)),rad(-6))
    r=random.Random(5); P=[];Z=[]
    for i in range(60):
        t0=br_+r.random()*.95; v=u-t0; ax,az,ay=r.uniform(-.55,.55),r.uniform(.2,.9),r.uniform(-.7,-.15); a=.38+r.uniform(-.05,.05)
        if v<0 or v>.9: P.append((0,0,-9)); Z.append(.001)
        else: P.append((a+ax*v*.7,.10+ay*v*.6,1.02+az*v-4.9*v*v*.75)); Z.append(r.uniform(.004,.010))
    CR.set(P,np.array(Z)); g=sm(u,n-.08,n+.15); R.fire2.data.energy=5+26*g*(1+.2*wob(t,5)); R.fire2.location=(lp(R.fx,-.42,g),lp(1.75,.0,g),lp(.55,.85,g))
    k=E(u/e,'io'); camera((lp(.10,.20,k),lp(-1.42,-1.18,k),lp(1.08,1.12,k)),(lp(.37,.37,k),.4,lp(1.02,1.05,k)),29,1.5,t,.5,foc=(.37,.14,1.08))
def fire_melt(t): a=C['s6']; return K(t,(a+.95,0),(C['s7']-.05,.58),(C['s7']+.9,.72),(C['s8b'],.95),(C['s9'],1.0))
def s6(t):
    show('snowman','lily','L','Lliv','Lfront','Lfire','Lkid6','drops','Kpud'); world('#75645e',.55); a=C['s6']; u=t-a; R.tick(t,1.0); R.fire2.location=(R.fx,1.75,.55); sc.view_settings.exposure=.12; e=C['s7']-a; me=fire_melt(t); X0=R.fx-.09; R.lf[0].data.energy=16
    f=lambda q: K(q,(0,.95),(.42,-.04,'o'),(.6,0)); x=f(u); v=(f(u+.02)-f(u-.02))/.04; en=sm(u,.85,1.15); sw=.060*sin((u-.9)*5.2)*en; lz=.10*me; hw=sm(u,.3,.6)
    S.pose(x=X0+x,y=.50,yaw=pi,tilt=-v*.05+sw,hr=-sw*1.4,hp=K(u,(0,.05),(.8,.05),(1.3,-.08)),sq=1+.012*br(t,0,1.3)*en-.02*me,shut='happy' if u>.88 else ('blink' if .50<u<.59 else None),eye=(1.20,1.20),look=(0,-.25),brow=(lp(.75,.35,en),lp(.0,.22,en)),m=(lp(.050,.066,en),lp(.45,.22+.10*max(0,br(t,0,2)),en),lp(.6,1.0,en)),melt=me,wet=.9*sm(u,.95,1.9),L=(lp(.50,.21+.02*sin(u*7),hw),lp(-.1,-.44,hw),.72-lz),R=(lp(-.50,-.21+.02*sin(u*7+2),hw),lp(-.1,-.44,hw),.72-lz),Lf=(-.12+.1*sin(u*8),.7,0),Rf=(-.12+.1*sin(u*8+2),.7,0),Lx=(-.9,0,0),Rx=(-.9,0,0),bk=(.10+.16*me+sw,.01,-.012*me,0),nose=(K(u,(1.6,0),(e,.35)),.12*me),tail=(-v*.03-sw,.02))
    i0=1.45; w=K(u,(i0,0),(i0+.50,1,'o')); ph=t*13; wk=1-sm(u,i0+.42,i0+.54); sk=K(u,(i0+.60,0),(i0+.74,1,'bk')); jp=.05*exp(-((u-i0-.68)/.06)**2)
    G.pose(x=R.fx+1.10-.50*w,y=lp(-1.9,-.72,w),yaw=pi+.42*w-.12,bob=.02*abs(sin(ph))*wk+jp,hy=.10,up=.8+.4*sk,pu=1-.40*sk,brow=(.1+.9*sk,.1+.3*sk),L=(.13,-.17,lp(.14,.40,sk)),R=(-.13,-.17,lp(.14,.40,sk)),Lf=(.35-.3*sk,.2+.6*sk,.6),Rf=(.35-.3*sk,.2+.6*sk,.6),m=(lp(.036,.036,sk),lp(0,1.45,sk),lp(.8,-.1,sk)),mk=dict(rnd=2.0),fL=(.075,.10*sin(ph)*wk,.05*max(0,cos(ph))*wk),fR=(-.075,-.10*sin(ph)*wk,.05*max(0,-cos(ph))*wk),pig=(0,.25*sin(ph)*wk-.4*exp(-((u-i0-.75)/.1)**2)))
    r=random.Random(7); ev=[]
    for i in range(46):
        t0=a+1.15+1.95*(i/46)**.72+r.uniform(-.05,.05); q=r.random(); an=r.uniform(-1.25,1.25)
        if q<.40: ev.append((t0,X0+.262*sin(an),.50+.262*cos(an)*.98,.915-.1*me,0,0,0,r.uniform(.009,.015),.02))
        elif q<.75: ev.append((t0,X0+.27*sin(an),.50+.27*cos(an),.60,0,0,0,r.uniform(.009,.016),.02))
        else: ev.append((t0,X0+r.choice((-.2,.2))+r.uniform(-.04,.04),.50+.44,.66,0,0,0,r.uniform(.007,.011),.02))
    DR.set(t,ev); KK.pud.location=(X0,.55,.016); KK.pud.scale=(1,1,1); p=.30+.52*sm(u,1.2,3.4); KK.pudo.scale=(p,p*.86,1); hide(KK.pud,u<1.1)
    for o in KK.trail: o.hide_render=True
    k=smr(u,-.3,e+.3); camera((R.fx+lp(.10,.03,k),lp(1.99,1.95,k),lp(.76,.82,k)),(R.fx+lp(.08,.03,k),.5,lp(.92,.95,k)),lp(19.0,20.5,k),2.0,t,.6,foc=(X0,.78,1.0))
def s7(t):
    show('snowman','lily','L','Lliv','Lfire','Lsn7','drops'); world('#75645e',.55); a=C['s7']; u=t-a; R.tick(t,1.0); sc.view_settings.exposure=.10; me=fire_melt(t); R.fire2.location=(R.fx,1.75,.55)
    ns=K(u,(.02,.35),(.16,.55),(.34,1.45,'i'),(.44,1.20,'o'),(1.0,1.35)); nd=K(u,(.02,.10),(.34,1.18,'i'),(.42,1.10,'o'),(1.0,1.16)); lk=K(u,(.12,0),(.24,1,'o'),(.46,1),(.56,0,'o')); pan=K(u,(.46,0),(.60,1,'bk')); jt=.010*sin(u*66)*pan; X0=R.fx+.02; R.lf[0].data.energy=8
    S.pose(x=X0,y=.30,yaw=pi,hp=.02+.06*lk-.05*pan,melt=me,wet=.95,sq=1+.03*pan,mr=jt,eye=(lp(1.10,1.02,pan),lp(1.08,1.16,pan)),look=(0,-.85*lk-.05*pan),shut='happy' if u<.08 else None,brow=(lp(.3,1.0,max(lk*.6,pan)),lp(.0,.42,pan)),m=(lp(.050,.056,pan),lp(.08,1.05,pan),lp(.7,-.35,pan)),mk=dict(tz=.25,dz=.010*pan),nose=(ns,nd),bk=(.20+.05*sin(u*9)*pan,.015,-.01+.05*K(u,(.46,0),(.55,1,'o'),(.70,0,'bo')),0),L=(.36,-.26,lp(.5,.86,pan)),R=(-.36,-.26,lp(.5,.86,pan)),Lf=(-.1,.9,0),Rf=(-.1,.9,0),tail=(jt,.02))
    b=L_[6]-a+.04; pp=K(u,(b-.20,0),(b+.04,1,'bk')); G.pose(x=R.fx-.05,y=.80,yaw=pi,z=lp(-1.05,-.30,pp),hr=.05*sin(u*7)*pp,sq=1+.06*(1-pp),up=1.14,pu=.55,brow=(1.0,.28),L=(.165,-.200,.42),R=(-.165,-.200,.42),Lf=(.0,.4,.6),Rf=(.0,.4,.6),Lp=(.8,.1,-.5),Rp=(-.8,.1,-.5),m=(.036,K(u,(b,.6),(b+.08,1.5,'o'),(b+.6,1.35)),-.15),mk=dict(rnd=2.0),pig=(0,.5*exp(-((u-b)/.12)**2)-.12*sin((u-b)*18)*exp(-max(0,u-b)*4)))
    r=random.Random(9); ev=[(a-.5+i*.045,X0+.26*sin(an),.30+.26*cos(an),r.uniform(.80,.9),0,0,0,r.uniform(.009,.015),.02) for i,an in enumerate([r.uniform(-1.2,1.2) for _ in range(34)])]; DR.set(t,ev)
    k=K(u,(0,0),(.44,.25),(.62,1,'o'),(1.1,1.10)); camera((R.fx+.0,lp(1.99,1.97,k),lp(1.10,.98,k)),(R.fx+.0,.3,lp(1.05,.83,k)),lp(27.5,25,k),2.4,t,1.4,roll=.030*sin(u*30)*exp(-max(0,u-.52)*6)*(u>.52),foc=(X0,.70,1.02))
def s8a(t):
    show('snowman','lily','H','Lhall','Lkid8','drops'); world('#8a7466',.60); a=C['s8a']; u=t-a; sc.view_settings.exposure=.25; sp=2.9; y=4.2-sp*u; me=fire_melt(t); ph=t*2*pi*2.5; jl=sin(ph*1.0)
    H.key.location=(0,y-2.6,1.7); H.kid.location=(.80,y-.75,1.30); H.kid.rotation_euler=(V((.44,y+.40,.92))-V((.80,y-.75,1.30))).to_track_quat('-Z','Y').to_euler(); H.kid.data.energy=9; S.pose(x=-.10+.05*sin(ph*.5),y=y,yaw=.10*sin(ph*.5+.6),bob=.018*abs(sin(ph)),sq=1+.055*jl,tilt=.10*sin(ph*.5),hr=-.17*sin(ph*.5-.7),lean=-.16,hp=.12,mx=.035*sin(ph*.5-.5),hx=.03*sin(ph*.5-1.1),melt=me,wet=.95,eyes=((.80,.88+.07*sin(t*31)),(.80,.88+.07*sin(t*31+1))),look=(K(u,(.8,0),(.95,.6,'o'),(1.5,.6),(1.65,-.3,'o')),.1),brow=(.95,.52),m=(.064,1.0+.15*sin(ph*1.5),-.42),mk=dict(tz=.25,dz=.020),nose=(1.0+.25*sin(ph-1),1.16),bk=(.16+.12*sin(ph*.5-1.3),.01,.025*abs(sin(ph-.6)),0),L=(.47,-.24+.05*sin(t*21),.50+.10*sin(t*25)),R=(-.52,-.10+.08*sin(t*22+2),.98+.10*sin(t*24+1)),Lf=(-.1,1.0,0),Rf=(-.1,1.0,0),tail=(.10*sin(ph*.5-1.6),-.12),blow=.6)
    r1=sin(ph); r2=-r1; gr=K(u,(L_[7]-a+1.42,0),(L_[7]-a+1.62,1,'bk'))
    G.pose(x=.44+.03*sin(ph*.5),y=y+.40,yaw=-.10,lean=.42,bob=-.03+.03*abs(cos(ph)),side=.05*sin(ph*.5),hy=-.06,hp=-.05,hr=-.06,up=.92,look=(-.15,.1),brow=(lp(.05,.45,gr),lp(-.36,-.12,gr)),L=(-.12,-.24,.31),R=(-.31,-.20,.31),Lf=(-.05,.7,.6),Rf=(-.05,.7,.6),Lr=0,m=(lp(.040,.052,gr),lp(.38,.70,gr),lp(-.1,.95,gr)),mk=dict(tz=.9) if gr<.4 else {},fL=(.075,-.20*r1+.05,.10*max(0,cos(ph)),.5*max(0,-cos(ph))),fR=(-.075,-.20*r2+.05,.10*max(0,-cos(ph)),.5*max(0,cos(ph))),pig=(.12*sin(ph),-.75+.22*cos(ph*2)))
    r=random.Random(3); ev=[]
    for i in range(60): t0=a-.3+i*.045; yy=4.2-sp*(t0-a); an=r.uniform(0,2*pi); ev.append((t0,.30*sin(an),yy+.25*cos(an),r.uniform(.3,1.0),r.uniform(-.7,.7),-sp*.45+r.uniform(-.2,.7),r.uniform(.4,1.8),r.uniform(.008,.018),.0))
    DR.set(t,ev); cy=y-lp(2.15,1.72,sm(u,.2,2.0)); camera((.20+.05*sin(t*7),cy,.98+.03*abs(sin(ph*.5))),(.09,y,.745),20.5,2.6,t*2.2,2.4,roll=.045*sin(ph*.5+1),foc=(.02,y-.28,1.0))
def s8b(t):
    show('snowman','lily','K','Kback','Kshelf','Lknight','Lkid8b','drops','Lcold'); world('#5a64a0',.60); a=C['s8b']; u=t-a; e=C['s9']-a; sc.view_settings.exposure=.25; me=.95; KK.cl.data.energy=7; KK.cl2.data.energy=.8; KK.cl2.location.y=.10
    y=K(u,(0,-4.3),(e-.10,-.42,'lin'),(e,.10,'lin')); ph=t*2*pi*2.6; near=sm(u,e-.42,e-.08); KK.kid.location=(-.98,y+.55,1.35); KK.kid.rotation_euler=(V((-.42,y-.50,.90))-V((-.98,y+.55,1.35))).to_track_quat('-Z','Y').to_euler(); KK.kid.data.energy=9*(1-near); KK.door.rotation_euler=(0,0,K(u,(-.05,-.35),(.26,-2.15,'o')))
    S.pose(x=.0+.05*sin(ph*.5)*(1-near),y=y,z=.10*sm(u,e-.35,e-.12),yaw=pi+.12*sin(ph*.5)*(1-near),sq=1+.05*sin(ph)*(1-near)-.05*near,tilt=.09*sin(ph*.5),hr=-.16*sin(ph*.5-.7),lean=-.12,hp=.06,melt=me,wet=.95,eyes=((.85+.5*near,.92+.5*near),)*2,look=(0,.0),brow=(1.0,.5-.2*near),m=(.064+.018*near,1.05+.25*near,-.40),mk=dict(tz=.25,dz=.020),nose=(1.05+.2*sin(ph),1.16),bk=(.16+.10*sin(ph*.5),.01,.03*abs(sin(ph)),0),L=(.47,-.26,.60+.09*sin(t*25)),R=(-.52,-.16,1.02+.08*sin(t*24+1)),Lf=(-.1,1.0,0),Rf=(-.1,1.0,0),tail=(.10*sin(ph*.5-1.6),-.10))
    r1=sin(ph); G.pose(x=-.40,y=y-.50,yaw=pi,lean=.42,bob=-.03+.03*abs(cos(ph)),hy=.05,hr=.06,up=.95,brow=(.1,-.34),L=(.32,-.22,.30),R=(.10,-.24,.30),Lf=(-.05,.7,.6),Rf=(-.05,.7,.6),m=(.050,.65,.85),fL=(.075,-.20*r1+.05,.10*max(0,cos(ph)),.5*max(0,-cos(ph))),fR=(-.075,.20*r1+.05,.10*max(0,-cos(ph)),.5*max(0,cos(ph))),pig=(.12*sin(ph),-.7+.2*cos(ph*2)))
    r=random.Random(3); ev=[]
    for i in range(36): t0=a-.2+i*.04; yy=-4.3+3.6*(t0-a); an=r.uniform(0,2*pi); ev.append((t0,.30*sin(an),yy,r.uniform(.3,1.0),r.uniform(-.7,.7),1.5+r.uniform(-.7,.2),r.uniform(.4,1.8),r.uniform(.008,.018),.0))
    DR.set(t,ev); camera((.01,.70,1.03),(0,-3,lp(.90,1.03,near)),16.5,3.2,t*2,1.6,foc=(0,max(-3,min(.2,y+.3)),1.0))
def fridge_shake(t,t0,a=1.): u=t-t0; return 0 if u<0 else a*exp(-u*7)*sin(u*62)
def jitter_mag(t,t0,a=1.):
    u=t-t0; k=0 if u<0 else exp(-u*5.5)*a
    for i,o in enumerate(KK.mags):
        if 'rz' not in o: o['rz']=o.rotation_euler.y; o['z0']=o.location.z
        o.rotation_euler.y=o['rz']+k*.30*sin(u*38+i*1.9); o.location.z=o['z0']+k*.012*abs(sin(u*30+i))
    th=k*.055*abs(sin(u*24)); KK.paper.rotation_euler=(-th,rad(-3)+k*.05*sin(u*21),0); KK.paper.location=(-.10,-.060-.372*sin(th)-.002*(th>1e-4),-.14)   # hangs from the top pin: only the bottom flaps outwards
def s9(t):
    show('lily','K','Kmag','Kpud','Lknight','Lnk','stuck','mist'); world('#5a64a0',.60); a=C['s9']; u=t-a; sc.view_settings.exposure=.22; KK.door.rotation_euler=(0,0,0); jitter_mag(t,a,1.); sk=fridge_shake(t,a,1.)
    pant=sin(u*2*pi*2.1); am=1-.35*sm(u,.9,1.6); imp=K(u,(0,1),(.10,.0,'o')); lx=K(u,(.72,0),(.84,.85,'o'),(1.22,.85),(1.34,0,'o')); hy=K(u,(.74,0),(.95,.42,'back'),(1.24,.42),(1.42,0)); fin=sm(u,1.36,1.5)
    G.pose(x=.0,y=-.265,yaw=0,lean=-.05+.10*imp,sq=K(u,(0,.88),(.12,1.03,'o'),(.24,1))+.016*pant*am,bob=.006*pant*am-.02*imp,hy=hy,hp=.03*pant*am-.06+.14*imp,L=(.34,.035,.24),R=(-.34,.035,.24),Lf=(-.12,1.0,-.0),Rf=(-.12,1.0,-.0),Lp=(.4,.5,.4),Rp=(-.4,.5,.4),up=lp(1.02,.86,fin),pu=lp(.72,.95,fin),lo=.45,look=(lx,.05),brows=((lp(.7,.55,fin),lp(.42,.42,fin)),(lp(.7,.75,fin),lp(.42,.1,fin))),m=(lp(.034,.052,fin),lp(.62+.28*pant*am,.0,fin),lp(-.05,.25,fin)),mk=dict(rnd=2.1,sk=.0),fL=(.085,-.02,0,0),fR=(-.085,-.02,0,0),fy=(.2,-.2),pig=(.0,.55*exp(-u*4)*cos(u*15)))
    P=[(.42,-.105,.93),(.46,-.155,.88),(.47+.02*sin(u*9)*exp(-u*2),-.150,.76),(.47+.05*sin(u*8)*exp(-u*1.6),-.145,.64)]
    P=[(.575,-.02,.95),(.600,-.10,.90),(.605+.02*sin(u*9)*exp(-u*2),-.135,.78),(.600+.06*sin(u*8)*exp(-u*1.6),-.135,.64)]
    for j,rb in enumerate(SCF):
        if j<3: rb.set(P,(1,-.35,0))
        else: q=V(P[-1])+V((-.041+.0165*(j-3),.012-.006*(j-3)*.5,.004)); rb.set([q,q+V((0,0,-.014)),q+V((0,0,-.028)),q+V((0,0,-.042))])
    KK.pud.location=(0,-.45,.004); KK.pudo.scale=(.62,.34,1); hide(KK.pud,False); KK.fog(t,.55*sm(u,.05,.5),a,-.10,.4,.02,.0)
    k=smr(u,-.2,1.95); camera((.05+.02*sk,lp(-2.75,-2.45,k),lp(.98,.99,k)+.018*sk),(.05,-.2,lp(.95,.96,k)+.012*sk),25.5,2.8,t,.5,roll=.012*sk,foc=(0,-.42,.88))
def s10(t):
    show('lily','snowman','K','Kmag','F','pop','mist','Lkday','Lcold'); world('#c4bcae',.85); a=C['s10']; u=t-a; e=C['s11']-a; sc.view_settings.exposure=.10; jitter_mag(t,-9); o=.50; dk=K(u,(o,0),(e+.02,1,'io')); ang=-1.95*dk; KK.door.rotation_euler=(0,0,ang); KK.cl.data.energy=6.5; KK.cl2.data.energy=9*sm(u,o,o+.5)*(1-.6*sm(u,o+.6,e)); KK.cl2.location.y=lp(.10,-.14,sm(u,o+.12,o+.38))
    hx=-.575+1.045*cos(ang)+.18*sin(ang)*1; hy_=-.012+1.045*sin(ang)-.18*cos(ang); h=V((hx,hy_,.90)); gx,gy=K(u,(0,(.80,-.58)),(o-.12,(.70,-.475)),(o,(.70,-.48)),(o+.26,(.76,-.66)),(e,(1.02,-.92)))
    yaw=K(u,(0,-.75),(.22,-.80),(o,-1.10),(e,-1.0)); hold=1-sm(u,o+.24,o+.42); M_=Matrix.Rotation(-yaw,3,'Z'); loc=M_@(h-V((gx,gy,.34))); rst=V((-.20,-.16,.30)); hd=loc.lerp(rst,1-hold) if u>.18 else rst.lerp(loc,sm(u,.0,.2))
    sh=V((-.112,0,.25)); q=hd-sh; hd=sh+q*(.385/q.length) if q.length>.385 else hd
    G.pose(x=gx,y=gy,yaw=yaw,lean=-.06*sm(u,.2,o)*hold,hy=K(u,(0,.62),(.30,.62),(.46,-.05),(o+.40,-.05),(e,.45)),hp=-.05,R=tuple(hd),Rf=(.75*hold,.1,.6),L=(.18,-.12,.04),up=.88,look=(K(u,(0,.3),(.3,.3),(.42,-.3)),.1),brow=(.45,.05),m=(.050,K(u,(0,.0),(.3,.0),(o+.2,.55)),.95),fL=(.08,0,0),fR=(-.08,.02,0),pig=(.05*sin(t*5),.03*sin(t*4)))
    fr_pose(t,relax=True); KK.fog(t,1.0*sm(u,o,o+.35),a,-.05,.8,.16,.0); k=smr(u,0,e+.35); camera((lp(.66,.14,k),lp(-3.35,-2.20,k),lp(1.08,1.06,k)),(lp(.52,.05,k),.0,lp(.99,1.02,k)),lp(23.5,27,k),2.8,t,.4,foc=(lp(.6,0,sm(u,o,e)),lp(-.6,.2,sm(u,o,e)),1.05))
def fr_pose(t,relax=False):
    a=C['s11']; u=t-a; n0,n1=SN; nt=n0-.52; A=K(t,(n0-.22,0),(n0-.02,1,'bk')); al=K(t,(nt,0),(nt+.12,1,'bk')); v=env(t); hum=1-al; sw=.045*sin(t*3.3)*hum
    p1=K(t,(n0-.18,0),(n0-.04,-.25),(n0+.10,1,'bk'),(n0+.62,.55),(n0+.72,1,'o'),(n0+1.05,.7),(n0+1.14,1.08,'o'),(n0+1.45,.55)); fg=K(t,(n1-.10,0),(n1+.10,1,'bk'),(n1+.78,1),(n1+.90,.55,'o'),(n1+1.02,1.1,'o')); lk=0
    slurp=K(t,(a-1,0),(a+.05,0),(a+.30,1,'o'),(a+.72,1),(a+.95,0)); jab=.05*max(0,sin((t-n0)*13))*A
    wg=sin((t-n0)*15)*A*(1-fg); Lp_=(lp(lp(.44,.215+.030*wg,p1),.235,fg),lp(lp(-.16,-.36,p1),-.36,fg),lp(lp(.56,1.075,p1),1.10+.03*sin(t*17)*fg,fg)); Rp_=(lp(lp(lp(-.44,-.15,slurp),-.34,A),-.40,fg*.9),lp(lp(-.30,-.43,slurp),-.36,max(A,fg*.9)),lp(lp(.74,.86,slurp),.92,max(A*.8,fg*.9)))
    S.pose(k=.80,x=.075,y=.385,z=.165,yaw=.04,tilt=sw-.05*hum,hr=-sw*1.5+.06*hum+.05*sin(t*7)*A*v,hy=.05*sin(t*5)*A,lean=lp(.10,-.10,A)-.05*v*A,hp=lp(-.06,.04,A)-.05*v,sq=1+.01*br(t)+K(t,(n0-.1,0),(n0-.02,-.05),(n0+.08,.05,'o'),(n0+.25,0)),shut='happy' if t<nt else ('blink' if blinkf(t,(nt+.18,n0+1.36),.09) else None),eye=(lp(1.25,1.0,A),lp(1.25,.92,A)),look=(0,.05),brow=(lp(.75,-.42,A),lp(.05,-.46,A)),m=(lp(lp(.050,.034,slurp),.040+.020*v,al),lp(.0+.25*slurp,.10*(1-A)+(.10+1.0*v)*A if t<n1+1.5 else .04,al),lp(.95,lp(.1,-.35+.35*v,A),al)),mk=dict(tz=.35),L=Lp_,Lf=(lp(.35,.0,max(p1,fg)),lp(.2,.2,p1)+.8*fg,0),Lx=(-.55*p1*(1-fg),.35*wg,0),R=Rp_,Rf=(.75,.1,0),bk=(sw,0,.03*max(0,sin((t-n0)*13))*A*v,0),tail=(-sw*.6,.01),btn=0); 
    pt=max(0,min(1,p1*1.6))*(1-max(0,min(1,fg*1.5)))
    for j,(fo,fe,yw) in enumerate(S.hand[0]['g']):
        if j!=1 and pt>0: fo.rotation_euler=(lp(fo.rotation_euler.x,-1.55,pt),fo.rotation_euler.y*(1-.6*pt),0); fe.rotation_euler=(lp(fe.rotation_euler.x,-1.7,pt),0,0)
    HS[0]=1.; S.hand[0]['o'].scale=(1+.25*pt,)*3
    q=V(Rp_); POP.location=q+V((.03,-.045,.0)); POP.rotation_euler=(rad(-10)-.25*slurp*(1-al),rad(-6)+.5*fg,0)
def s11(t):
    show('snowman','K','F','pop','mist','Lkday','Lcold'); world('#c4bcae',.85); a=C['s11']; u=t-a; n0,n1=SN; sc.view_settings.exposure=.02; KK.door.rotation_euler=(0,0,-1.95); KK.cl.data.energy=6.5; KK.cl2.data.energy=0; fr_pose(t); KK.fog(t,.85,C['s10'],-.12,.6,.12,.0)
    for i,b in enumerate(KK.fs): pass
    k=smr(u,-.25,n0-a-.35); z=K(t,(n0-.10,0),(n0+.10,1,'bk'),(n1,1.12),(n1+1.6,1.25)); q=K(t,(n1-.06,0),(n1+.12,1,'o')); camera((lp(lp(-.10,.0,k),.05,z),lp(lp(-1.80,-1.36,k),-1.06,z),lp(lp(1.12,1.06,k),1.08,z)),(lp(.0,.045,z),.4,lp(lp(1.05,1.05,k),1.13,z)),lp(27,28.5,z),lp(2.8,4.5,z),t,.5+.4*z,foc=(.07,.16,1.04))
def s12(t):
    show('K','Kmag','Lkday','mist',*(('snowman','F','pop') if t-C['s12']<.25 else ())); world('#c4bcae',.85); a=C['s12']; u=t-a; sc.view_settings.exposure=.08; sl=.17; fr_pose(t) if u<.25 else None; dk=K(u,(-.05,-1.95),(sl,0,'i'),(sl+.05,-.035,'o'),(sl+.12,0,'i')); KK.door.rotation_euler=(0,0,dk); jitter_mag(t,a+sl,1.); sk=fridge_shake(t,a+sl,1.); KK.fog(t,.7*(1-sm(u,sl,.7)),a-.5,-.12,.8,.12,.3)
    for tk in(.72,.99): sk+=fridge_shake(t,a+tk,.22)
    k=smr(u,0,1.5); camera((.0+.02*sk,lp(-2.74,-2.54,k),1.12+.02*sk),(0,-.1,1.11+.012*sk),lp(30,30.5,k),3.2,t,.3,roll=.012*sk,foc=(0,-.12,1.1))
SHOT=dict(s1=s1,s2a=s2a,s2b=s2b,s3a=s3a,s3b=s3b,s4=s4,s5=s5,s6=s6,s7=s7,s8a=s8a,s8b=s8b,s9=s9,s10=s10,s11=s11,s12=s12)
