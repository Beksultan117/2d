"""snowball at the lens: night yard, one take. shot(t) poses everything for time t"""
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(HERE,'..','..','snow','film'),os.path.join(HERE,'..','..','smile','film')]
from props import *
from chars import *
from cast import Person
import random
FPS=24; NF=171; HIT=4.17; RND_=random.Random(4); A=type('NS',(),{})()
def gh(x,y):
    path=sm(x,-.44,-.02)*(1-sm(y,.75,1.35)); h=.05*mnoise.fractal(V((x*.9,y*.9,2)),1,2,3)+.07
    h+=.40*exp(-((x+.86)/.44)**2-((y-.05)/.55)**2)+.30*sm(y,.8,1.5)*(1-sm(y,2.0,2.9))*(1+.4*mnoise.noise(V((x*1.5,y,4))))+.16*exp(-((x-1.5)/.5)**2)*(1-sm(y,1,2))
    fine=.012*mnoise.noise(V((x*7,y*7,1)))+.007*mnoise.noise(V((x*17,y*17,3))); return lp(h+fine,fine*1.3,path)
def twigs(p,base,d,L,r,depth,m,snow,seed,n=7,up=.25,sub=(3,4)):
    """bare tree: every branch is one poly spline of the same curve; snow lies on the flatter ones"""
    R=random.Random(seed); c=bpy.data.curves.new('w','CURVE'); c.dimensions='3D'; c.bevel_depth=1; c.bevel_resolution=1; w=c.copy() if snow else None
    def sp_(cu,P,rr): s=cu.splines.new('POLY'); s.points.add(len(P)-1); [setattr(s.points[i],'co',(*P[i],1)) or setattr(s.points[i],'radius',rr[i]) for i in range(len(P))]
    def go(q,d,L,r,k):
        P=[V(q)]; d=V(d).normalized(); D=[d]
        for i in range(n): d=(d+V((R.gauss(0,.17),R.gauss(0,.17),R.gauss(up*.25,.14)))).normalized(); P.append(P[-1]+d*L/n); D.append(d)
        rr=[r*(1-.72*i/n) for i in range(n+1)]; sp_(c,P,rr)
        if snow and k<depth and abs(d.z)<.86: sp_(w,[a+V((0,0,b*.75+.004)) for a,b in zip(P,rr)],[b*.85+.004 for b in rr])
        if k>0:
            for j in range(R.randint(*sub)+(2 if k==depth else 0)): i=R.randint(2 if k==depth else 1,n); a=D[i].cross(V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1)))).normalized(); go(P[i],D[i]*.62+a*.75,L*R.uniform(.45,.68),rr[i]*.62,k-1)
    go(base,d,L,r,depth); c.materials.append(m); link(bpy.data.objects.new('w',c),p)
    if snow: w.materials.append(SNOWC()); link(bpy.data.objects.new('w',w),p)
def car(p,loc,yaw,col,taxi=False,seed=0):
    e=empty(p,loc,(0,0,yaw)); b=mat(col,.3,coat=.8,metal=.1); gl=mat('#141a28',.1,coat=1); rb=mat('#15151a',.8)
    rbox(e,(1.75,.78,.34),.13,b,(0,0,.36),seg=5); rbox(e,(1.0,.70,.34),.13,gl,(-.06,0,.62),taper=.80,seg=5); rbox(e,(.82,.60,.05),.02,b,(-.06,0,.80))
    for x in(-.55,.55):
        for y in(-.36,.36): cyl(e,.165,.165,.13,rb,(x,y,.17),(pi/2,0,0),bev=.03); cyl(e,.09,.09,.135,mat('#a8adb8',.3,metal=.8),(x,y,.17),(pi/2,0,0),bev=.01)
        rbox(e,(.03,.70,.05),.01,mat('#22242c',.5),(x*1.6,0,.27))
    for y in(-.27,.27): ico(e,.055,glow('#ffe9b8',5 if taxi else 1.2),2,(.86,y,.40),(.35,1.3,.9)); ico(e,.045,glow('#ff2a20',2.2),2,(-.86,y,.42),(.35,1.5,.8))
    snowcap(e,.84,.62,.17,(-.06,0,.81),seed); snowcap(e,.40,.70,.09,(.62,0,.52),seed+1); snowcap(e,.26,.68,.09,(-.72,0,.52),seed+2)
    if taxi:
        rbox(e,(.30,.13,.12),.03,mat('#fff3c0',.5,em=2.2,emc='#ffd45a'),(-.02,-.10,1.00)); text(e,'TAXI',.085,mat('#1a1a1a',.6),(-.02,-.17,1.00),ext=.003,bev=0)
        for i in range(14): rbox(e,(.05,.008,.045),0,mat('#15151a' if i%2 else '#f6f3ea',.5),(-.33+.05*i,-.392,.42)); rbox(e,(.05,.008,.045),0,mat('#f6f3ea' if i%2 else '#15151a',.5),(-.33+.05*i,-.392,.375))
def build():
    use('set'); A.set=p=empty()
    n,k=150,150; vs=[(-5+10*i/n,-4.2+11*j/k) for j in range(k+1) for i in range(n+1)]; vs=[(x,y,gh(x,y)) for x,y in vs]; obj(pymesh(vs,[(a,a+1,a+n+2,a+n+1) for j in range(k) for i in range(n) for a in(j*(n+1)+i,)],SNOWG()),p)
    # the big old tree with snow blown on to it
    bark=mat('#4a3629',.95,bump=('n_big.png',1.6,'box',1.,.05),noise=(5,'#2c2019',.8)); T=V((-1.02,.62,0))
    def rad_(a,z): return .27+.16*exp(-z/.22)+.03*sin(a*5+z*1.4)+.025*sin(a*9-z*2.2)+.05*mnoise.noise(V((cos(a)*2,sin(a)*2,z*1.3)))
    def shell(a0,a1,na,nz,f,m): vs=[tuple(T+V((f(a,z)*cos(a)+.07*z*sin(z*.7)*.5,f(a,z)*sin(a),z))) for j in range(nz+1) for z in(4.6*j/nz,) for i in range(na+1) for a in(a0+(a1-a0)*i/na,)]; obj(pymesh(vs,[(q,q+1,q+na+2,q+na+1) for j in range(nz) for i in range(na) for q in(j*(na+1)+i,)],m),p)
    shell(-pi,pi,72,60,rad_,bark)
    def sn(a,z): h=mnoise.fractal(V((cos(a)*1.7,sin(a)*1.7,z*1.5+7)),1,2,3)*1.1+.50*cos(a+1.25)-.10; return rad_(a,z)+(-.03 if h<0 else .012+.085*min(1,h*1.8)**.6)
    shell(-pi*.95,pi*.35,110,190,sn,SNOWC())
    wd=mat('#3a2a22',.9); bi=mat('#d9d3cc',.8,noise=(7,'#2a2422',.75))
    twigs(p,T+V((.05,-.05,2.1)),(.75,-.35,.6),1.9,.075,3,wd,True,3); twigs(p,T+V((.05,-.1,2.7)),(.3,-.75,.6),1.8,.07,3,wd,True,8); twigs(p,T+V((-.1,0,2.4)),(-.6,.2,.8),1.7,.07,3,wd,True,5)
    for i,(x,y,L,r,m) in enumerate(((.98,1.75,4.4,.085,bi),(.30,2.6,4.8,.075,bi),(1.75,2.3,4.6,.10,wd),(-.35,3.0,4.8,.08,wd),(2.6,1.4,4.6,.10,wd),(-2.4,2.6,4.8,.10,wd),(-1.5,-2.9,4.5,.10,wd),(1.7,-2.5,4.4,.09,bi))): twigs(p,(x,y,-.05),(.04*sin(i*2),.02,1),L,r,3,m,True,20+i,n=9,up=.5)
    car(p,(-1.22,2.0,.0),.10,'#ffb811',True,1)
    for i,(x,c) in enumerate(((.95,'#7d2431'),(2.75,'#2c4a78'),(-.95,'#3b4048'),(-2.9,'#dcdfe6'))): car(p,(x,3.9+.15*sin(i*3),0),pi+.06*sin(i*2),c,seed=5*i+4)
    Fir(p,1.9,.62,(.62,3.0,.05),13,lights=46,on=7,seed=3) if 1 else 0
    # houses with lit windows
    wa=mat('#4b4666',.9); R=random.Random(9)
    for i,(x,w,h) in enumerate(((-4.6,2.6,5.2),(-1.7,2.4,3.9),(1.2,2.6,4.8),(4.2,2.6,3.7))):
        rbox(p,(w,.5,h),.02,wa,(x,8.2+.4*(i%2),h/2)); snowcap(p,w,.5,.16,(x,8.2+.4*(i%2),h),i+50,nx=30,ny=5)
        for a in range(6):
            for b in range(int(h/.55)-1): c=R.choice(['#ffc46a','#ffd994','#ffb052','#2b2a46','#2b2a46','#38365a']); rbox(p,(.22,.02,.28),0,glow(c,1.6 if c[1]=='f' else .5),(x-w/2+.33+a*(w-.66)/5,7.94+.4*(i%2),.5+.55*b))
    for x,y in((1.32,1.35),(-2.6,4.8)): k_=mat('#20242c',.5,metal=.5); cyl(p,.035,.028,2.7,k_,(x,y,1.35),bev=0); lantern(p,(x,y,2.80),16,1.35); snowcap(p,.26,.26,.10,(x,y,3.10),3,nx=8,ny=8)
    use('fx'); r=np.random.RandomState(3); A.fp=np.stack([r.uniform(-3,3,560),r.uniform(-3.0,5,560),r.uniform(0,5,560)],1); A.fw=np.stack([r.uniform(0,6.3,560),r.uniform(.6,1.4,560),r.uniform(.45,.85,560)],1); A.fr=r.uniform(.006,.013,560); A.fl=Bits(560,mat('#ffffff',.6,em=.35,uniq='fl')); A.cr=Bits(46,SNOWC())
    use('Lyard'); light('AREA',(1.9,-2.7,2.9),95,'#ffd0a0',1.3,(0,-.3,.8)); A.front=light('AREA',(.35,-3.6,.75),34,'#ffdcc0',1.4,(0,-.3,.95)); light('AREA',(-2.2,-2.6,1.6),16,'#a9bcff',2.0,(0,-.2,.8)); light('AREA',(-.9,2.0,2.7),60,'#86a6ff',.9,(.1,-.2,.7)); light('AREA',(1.35,1.3,2.6),46,'#ffb765',.5,(0,-.1,.6)); light('AREA',(0,1.5,5.4),120,'#8f8ad8',3.5,(0,3.6,0)); light('POINT',(1.3,3.2,2.2),40,'#ffb25e',.3); light('POINT',(-2.3,4.4,2.4),50,'#ffb25e',.3); A.key2=light('AREA',(.22,-2.05,.16),0,'#ffe6cc',.7,(0,-1.35,.85))
    A.key2.visible_glossy=False
    # hero: an original cartoon guy in a red cap
    P=A.me=Person('me',skin='#ffd2b0',hair='none',hairc='#2a1a12',top=('#2a2e3d','#3d4358'),pants='#b4b8c4',shoe='#f1efe9',blush=.65); use('me'); H=P.H; red=mat('#c4202c',.7,sheen=.5,bump=('n_fine.png',9,'box',.35,.01)); 
    def shellh(f,off,m,th):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not f(v.co)],context='VERTS')
        for v in bm.verts: v.co=lpt(v.co,off)
        o=obj(mesh_from(bm,m),H); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=th; q.offset=-1
    shellh(lambda d:(d.y>.12 and d.z>-.45) or (d.y>-.34 and d.z>-.08 and abs(d.x)>.6),.017,P.hm,.017)
    for s in(-1,1): tube(H,[lpt(V((s*.93,-.30-.03*i,.36-.12*i)),.016) for i in range(4)],.017,P.hm,[1.2,1.2,1,.3],res=4)
    def rim(a): return V((sin(a)*.93,-cos(a)*.93,.40-.10*(1-cos(a))/2)).normalized()
    shellh(lambda d:d.z>.36-.05*(1+d.y),.030,red,.03); tube(H,[lpt(rim(i/20*2*pi),.026) for i in range(20)],.011,mat('#8f1520',.7),cyc=True,res=3)
    for i in range(6): a=i*pi/3+pi/6; tube(H,[lpt(slerp(rim(a),V((0,0,1)),u),.031) for u in(0,.25,.5,.75,1)],.0028,mat('#8f1520',.7),res=3,bev=2)
    ico(H,.016,red,3,lpt(V((0,0,1)),.035),(1,1,.6))
    vs=[];fs=[];nu,nv=24,8
    for j in range(nv+1):
        for i in range(nu+1): a=(i/nu*2-1)*1.02; v=j/nv; q=lpt(rim(a),.022); o=.125*cos(a*1.42)**.8*v if abs(a)<1.1 else 0; vs.append((q.x*(1+.10*v),q.y-o,q.z+.012-.040*v*v-.030*(a*a)*v))
    b=obj(pymesh(vs,[(a,a+1,a+nu+2,a+nu+1) for j in range(nv) for i in range(nu) for a in(j*(nu+1)+i,)],red),H); q=b.modifiers.new('s','SOLIDIFY'); q.thickness=.014; q.offset=0
    for a in range(3): e=empty(H,lpt(V((0,-.80,.62)),.034),(rad(-38),0,0)); rbox(e,(.058,.006,.009),.003,mat('#fff6ea',.6),rot=(0,a*pi/3,0))
    prof=[(.150,-.04),(.160,.0),(.163,.08),(.166,.18),(.168,.26),(.150,.325),(.105,.372)]; tube(P.b,[(0,-r_*.80-.004,z) for r_,z in prof],.007,mat('#c9ced8',.3,metal=.8),res=5); rbox(P.b,(.016,.012,.034),.004,mat('#c9ced8',.3,metal=.8),(0,-.118,.335))
    torus(P.b,.078,.026,P.top,(0,-.004,.385),(rad(8),0,0),(1,.95,1.1)); [tube(P.b,[(s*.075,-.121,.12),(s*.105,-.108,.06)],.005,mat('#c9ced8',.3,metal=.8)) for s in(-1,1)]
    for l in P.leg: l.data.bevel_depth=.074
    A.ball=ico(None,1,SNOWC(),4,amp=.10,freq=2.2,seed=3)
    # snow on the lens: a layer of lumps in camera space, swept off by a hand
    use('lens'); A.sm=mat('#eef4ff',.7,em=.3,emc='#e8f0ff',uniq='lens'); A.nx,A.ny=20,34; r=np.random.RandomState(8); X,Y=np.meshgrid(np.linspace(-1.25,1.25,A.nx),np.linspace(-1.15,1.15,A.ny)); A.q=np.stack([X.ravel()+r.normal(0,.035,X.size),Y.ravel()+r.normal(0,.02,X.size)],1); A.qr=r.uniform(.85,1.5,X.size); A.qk=r.uniform(0,1,X.size); A.bl=Bits(X.size,A.sm,3,cam); A.ll=light('AREA',(.12,.10,.05),0,'#ffffff',.12,(0,0,-.2),cam)
    use('wipe'); A.wh=mkhand(cam,.27,P.sk,-1); A.ws=tube(cam,[(0,0,0)]*3,.021,P.top,[.95,1.05,1.2],res=6,bev=5); A.wc=torus(cam,.020,.007,mat('#3d4358',.85),n=24,k=8)
    world('#4a4270',.42)
def lens_layer(t):
    D=.20; hh=D*12/cd.lens; hw=hh*9/16; q=A.q.copy(); g=np.ones(len(q))
    o=cl((t-HIT+.03)/.085); d=np.hypot(q[:,0]*.6,q[:,1]); g*=np.clip((o*1.9-d)/.45,0,1); q*=(.55+.45*o)
    tum=sm(t,HIT+.08,4.65); q[:,0]+=.10*sin(tum*7)*(1-tum); q[:,1]+=.12*sin(tum*9)*(1-tum)
    hand=None
    for a,b,y0,y1,sg in((5.0,5.52,.42,.30,1),(5.54,6.02,-.42,-.50,-1)):
        k=smr(t,a,b); hx=lp(-1.7,1.9,k)*sg; vy=lp(y0,y1,k)+.10*sin(k*pi)
        if a-.10<=t<=b+.05: hand=(hx,vy)
        if t>a:
            m=(np.abs(A.q[:,1]-vy)<.56+.10*np.sin(A.q[:,0]*7+a*5))&(q[:,0]*sg<hx*sg+.12); st=(A.qk>.94)&(np.hypot(A.q[:,0],A.q[:,1]*1.1)>.78)
            q[m&~st,0]=(hx+sg*(.12+.25*A.qk[m&~st])); g[m&st]*=.42; g[m&~st]*=1 if k<.97 else 0
    z=-D+.006*np.sin(A.qk*40); A.bl.set(np.stack([q[:,0]*hw,q[:,1]*hh,z],1),np.maximum(g,1e-4)*A.qr*hh*.075,(1,1,.55)); return hand,hw,hh
def shot(t):
    T=t; B2=T>=4.4; hitk=T>=HIT-.03; show(*(['set','fx','Lyard','me']+(['lens'] if hitk else [])+(['wipe'] if (4.9<T<6.2 or T>6.24) else [])))
    f=A.fp; z=(f[:,2]-t*f_w(1))%5.0; A.fl.set(np.stack([f[:,0]+.12*np.sin(t*1.1*A.fw[:,1]+A.fw[:,0]),f[:,1]+.08*np.cos(t*.9+A.fw[:,0]*2),z],1),np.where((np.abs(f[:,1]+3)<.9)&(np.abs(f[:,0])<.5),1e-4,A.fr))
    P=A.me; bl_=lambda ts,u: .06 if blinkf(t,ts) else u
    if not B2:
        w=sm(t,1.55,3.35); ph=(t-1.55)*2*pi*1.25; walk=sm(t,1.5,1.75)*(1-sm(t,3.15,3.4)); x=lp(.12,.06,sm(t,1.0,3.3)); y=lp(.10,-.72,w)
        up_=lag(lambda q:K(q,(.98,0),(1.48,1,'io')),t,w=15,z=.55); lean=lp(1.12+.05*sin(t*11),.05,up_); yaw=lag(lambda q:K(q,(1.05,rad(-88)),(1.65,rad(-8)),(3.2,rad(4))),t,w=14,z=.6)
        dig=sin(t*11.5); pk=sin(t*15); W=lag(lambda q:K(q,(3.28,0),(3.72,1,'io')),t,w=16,z=.6); TH=K(t,(3.94,0),(4.07,1,'i'),(4.4,1.0)); an=sm(t,3.72,3.94)
        dl,dr=(.075,-.34+.03*dig,.33+.05*dig),(-.075,-.34-.03*dig,.33-.05*dig); pl,pr=(.060,-.262+.012*pk,.205+.026*pk),(-.060,-.262-.012*pk,.205-.026*pk)
        mixv=lambda a,b,k: tuple(lp(p,q,k) for p,q in zip(a,b)); L=mixv(dl,pl,up_); R=mixv(dr,pr,up_); L=mixv(L,(.17,-.30,.36),W); R=mixv(R,(-.425,-.035+.04*an,.47+.02*an),W); L=mixv(L,(.27,-.02,.06),TH); R=mixv(R,(-.06,-.315,.33),TH)
        fs=lambda s:(s*.088-(.02 if s<0 else 0),-.075*cos(ph+(0 if s>0 else pi))*walk+(-.10*s*(W*(1-TH))+(.14*s)*TH),.055*max(0,sin(ph+(0 if s>0 else pi)))*walk+(.09*sin(cl((t-3.75)/.32)*pi) if s>0 else 0),0)
        cr=1-up_; smirk=sm(t,1.7,2.2); open_=sm(t,3.90,4.0)
        look=(lp(0,.05*sin(t*2),1),lp(-.7,lp(-.55,.05,sm(t,2.15,2.4)*(1-.0)),up_)); hp=lp(-.15,lp(.20,.0,sm(t,2.15,2.45)),up_)
        P.pose(x=x,y=y,z=gh(x,y)*.6,yaw=yaw,by=lp(.13,0,up_),bob=lp(-.055,0,up_)+.014*abs(sin(ph))*walk-.03*W*(1-TH)-.02*TH,lean=lean-.13*W+.42*TH,twist=-.34*W+.78*TH,side=.035*sin(ph)*walk,hy=.27*W-.58*TH+.05*sin(t*2.2)*up_,hp=hp+.10*W-.25*TH,hr=.10*smirk*(1-W)+.05*sin(t*3),
            L=L,R=R,Lf=(lp(.55,.10,W),.3,.5),Rf=(lp(.55,.62,W)*(1-TH)+.05*TH,.35,.6),Lp=(.8,.3,-.7),Rp=(-.8,lp(.3,.5,W),-.7),fL=fs(1),fR=fs(-1),
            up=bl_((.55,2.05),lp(.55,lp(.70,.92,open_),up_)),lo=lp(.45,.62-.4*open_,smirk),lids=((lp(.66,.50,smirk*(1-W)),.6),(lp(.70,.74,smirk),.5)) if smirk>.02 and open_<.5 and not blinkf(t,(2.05,)) else None,
            look=look,brows=((-.85-.12*smirk+.25*open_,-.30*smirk*(1-open_)),(-.85+.35*smirk+.0*open_,.14*smirk*(1-open_))),m=(lp(.036,.050,smirk),.0+.72*open_+.12*sm(t,3.3,3.6)*(1-open_),lp(.3,.85,smirk)),mk=dict(sk=.45*smirk*(1-open_)))
        M=P_mat(P); g=K(t,(.0,.030),(1.3,.046),(3.1,.066)); hold=M@(V(L).lerp(V(R),.5)+V((0,-.030,-.040))); thr=M@(V(R)+V((-.012,-.052,.045))); c=hold.lerp(thr,sm(t,3.24,3.42)); rel=4.02
        if t>=rel: k=(t-rel)/(HIT-rel); c0=V((-.16,-1.10,1.02)); c1=cam_a(HIT)[0]+V((0,.17,0)); c=c0.lerp(c1,cl(k)**1.15)+V((0,0,.06*sin(cl(k)*pi)))
        A.ball.location=c; A.ball.scale=(g,)*3; A.ball.rotation_euler=(t*5,t*3,0); A.ball.hide_render=t>HIT+.01
        r=np.random.RandomState(1); pos=[];rr=[]
        for i in range(46): t0=.05+i*.075; a=t-t0; ok=0<a<.55; h0=hold+V((r.uniform(-.05,.05),r.uniform(-.05,.05),-.02)); v=V((r.uniform(-.35,.35),r.uniform(-.3,.2),r.uniform(.1,.8) if t0<1.4 else r.uniform(-.1,.2))); pos.append(tuple(h0+v*max(0,a)+V((0,0,-3.2*max(0,a)**2)))); rr.append(r.uniform(.006,.014) if ok else 1e-4)
        A.cr.set(pos,rr); p,tg,ln=cam_a(t); camera(p,tg,ln,2.2 if t<HIT-.1 else 9,t,.75,foc=(x,y-.15,.95)); A.key2.data.energy=0; A.front.data.energy=34
    else:
        A.ball.hide_render=True; A.cr.set(np.zeros((46,3)),1e-4); u=t-5.0; gr=sm(t,6.12,6.32); lau=sm(t,6.38,6.5); sh=abs(sin((t-6.3)*2*pi*2.6))*lau; wv=lag(lambda q:K(q,(6.25,0),(6.5,1,'o')),t,w=16,z=.6)
        P.pose(x=.0,y=-.93,z=.02,lean=.74+.03*sin(t*3)-.05*lau,bob=.012*sh,side=.03*sin(t*2),hp=.66-.05*sh,hr=lp(.10,-.12,gr)+.04*sin(t*4),hy=.06*sin(t*2.3),L=(.27,-.10+.02*sin(t*4),.10),R=(-.27,-.10,.10),Rf=(.03,.7,.7),Rp=(-1,.2,-.4),
            up=bl_((5.98,),lp(1.0,.70,gr)),lo=lp(.12,.70,gr),look=(0,-.06),pu=lp(.80,1.08,gr),brow=(lp(-.45,-.6,gr),lp(.32,.02,gr)),m=(lp(.034,.060,gr),lp(.50,.62+.25*sh,gr),lp(-.25,1.0,gr)),mk=dict(tz=.36))
        p=V((.0,-1.80,.10)); camera(p,(.0,-1.30,.985),23,9,t,1.0,roll=lp(.16,.05,sm(t,5.0,6.8)),foc=(0,-1.40,.90)); A.key2.data.energy=10*sm(t,4.95,5.25); A.front.data.energy=0
    hd=None
    if hitk:
        hd,hw,hh=lens_layer(t); br=K(t,(HIT-.03,1.),(HIT+.12,1.),(4.62,.0,'io'),(4.92,.0),(5.2,.5)); bsdf(A.sm)['Emission Strength'].default_value=.62*br; A.ll.data.energy=.14*br
    wave=t>6.24
    if wave: k_=lag(lambda q:K(q,(6.26,0),(6.52,1,'o')),t,w=16,z=.55); hd=(-.50+.10*sin(t*16)*k_,lp(-1.9,-.64,k_)); hw=cd_h(.20)*9/16; hh=cd_h(.20)
    if 4.9<t<6.2 or wave:
        k=hd or (3.,0.); D=.245; s=D/.20; pos=V((k[0]*hw*s,k[1]*hh*s-.045,-D)); d=V((.34*sin(t*16) if wave else .10*sin(t*9),1,0)).normalized(); aim(A.wh,pos,d,pi); grip(A.wh,.05,.9 if wave else .35,.8); w0=pos-d*.012; setpts(A.ws,[w0,w0+V((-.012 if wave else .02,-.09,-.03)),w0+V((-.03 if wave else .05,-.26,-.10))]); A.wc.location=w0; A.wc.rotation_mode='QUATERNION'; A.wc.rotation_quaternion=(-d).to_track_quat('Z','Y')
def cd_h(D): return D*12/cd.lens
def f_w(i): return A.fw[:,2]
def P_mat(P): return Matrix.LocRotScale(P.root.location,P.root.rotation_euler,P.root.scale)@Matrix.LocRotScale(P.b.location,P.b.rotation_euler,P.b.scale)
def cam_a(t): k=smr(t,0,3.7); return V((lp(.30,-.02,k),lp(-3.55,-3.02,k),lp(1.10,1.0,k))),V((lp(-.12,.0,k),0,lp(.93,1.0,k))),lp(31,29,k)
