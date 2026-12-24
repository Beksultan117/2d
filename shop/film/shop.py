"""clothes shop, one take: sweet greeting, no answer, and out she goes. shot(t) poses everything for time t"""
import sys,os,json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(HERE,'..','..',d,'film') for d in('snow','smile','qar')]
from props import *
from chars import *
from cast import Person,Phone
from scene import car
FPS=24; NF=251; A=type('NS',(),{})(); ENV=json.load(open(os.path.join(HERE,'env.json'))); RB=os.path.join(HERE,'..','..','smile','tex','Rubik-Black.ttf')
def env(t): i=t*100; k=int(i); return lp(ENV[k],ENV[k+1],i-k) if 0<=k<len(ENV)-1 else 0
YB=2.70; DX=(-1.42,-.42); DH=1.86
def longhair(P,col,wavy):
    use(P.name); H=P.H; m=mat(col[0],.42,coat=.35,cr=.3,noise=(3,col[1],.8),bump=('hair_b.png',(1,1,1),'uv',.5,.012)); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1); f=lambda d:(d.y>.10 and d.z>-.5) or d.z>.66+.10*max(0,-d.y) or (d.y>-.46 and d.z>-.25 and abs(d.x)>.62)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if not f(v.co)],context='VERTS')
    for v in bm.verts: v.co=lpt(v.co,.020)
    o=obj(mesh_from(bm,m),H); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.022; q.offset=-1; part=V((.10,-.30,.95))
    for s in(-1,1):
        for j in range(6):
            e=V((s*.96,-.50+.15*j,-.30)).normalized(); q=[lpt(slerp(part+V((0,.12*j,0)),e,u),.014+.024*sin(pi*min(1,u*.9+.03))) for u in(0,.2,.4,.6,.8,1)]; tube(H,q,.030,m,[.5,1.05,1.15,1.1,.95,.25],res=5,bev=4)
    P.hl=empty(H,(0,.02,.02)); R=random.Random(3)
    for i in range(17):
        a=rad(72+216*i/16); L=.50+.05*sin(i*2.1)-(.10 if abs(i-8)>6 else 0); q=[]
        for k in range(4): d_=slerp(V((.05,.02,1)),V((sin(a),-cos(a),.30)),.25+.23*k); z_=lpt(d_,.020); q.append((z_.x,z_.y-.02,z_.z-.02))
        for k in range(1,7):
            u=k/6; w=(.030*sin(u*9+i*1.9)*u if wavy else .006*sin(u*5+i)); r_=lp(.232,.205+(.045 if wavy else .01),u)+w; q.append((sin(a)*r_*1.02+w*.6,-cos(a)*r_*.95+.012,.06-L*u))
        tube(P.hl,q,.040,m,[.5,.9,1.05,1.1,1.1,1.15,1.1,1.05,.9,.30],res=5,bev=4)
def garment(p,loc,yaw,c,kind=0,k=1.):
    e=empty(p,loc,(0,0,yaw),k); m=mat(c,.85,bump=('n_fine.png',9,'box',.3,.01),sheen=.3); mt=mat('#c9ccd4',.3,metal=.9); tube(e,[(0,0,-.02),(0,0,.045),(.018,0,.062),(.03,0,.045)],.004,mt,res=4,bev=2)
    if kind<2:
        lathe(e,[(.001,-.46),(.135,-.455),(.145,-.43),(.142,-.25),(.150,-.12),(.125,-.055),(.060,-.025),(.045,-.01)],m,20,16,sy=.42)
        for s in(-1,1): tube(e,[(s*.125,0,-.075),(s*.185,.0,-.22),(s*.20,-.01,-.42)],.040,m,[1.1,1,.85],res=4,bev=3)
        if kind==0: tube(e,[(0,-.060,-.04),(0,-.066,-.25),(0,-.063,-.44)],.005,mt,res=3,bev=2)
        else: tube(e,[(-.055,-.030,-.015),(0,-.064,-.13),(.055,-.030,-.015)],.010,mat('#f1ede4',.8),res=4)
    else: rbox(e,(.17,.05,.60),.022,m,(0,0,-.33),taper=1.08); tube(e,[(-.09,0,-.03),(.09,0,-.03)],.007,mt,res=2)
    return e
def build():
    use('set'); p=A.set=empty(); wh=mat('#f3e9d8',.85); bk=mat('#1d2027',.45,coat=.3); wood=mat('#a8693c',.5,tex=('darkwood.png',2.,'box'),tint='#c98a55',coat=.15); mt=mat('#262931',.35,metal=.6)
    fl=mat('#e6e6e2',.12,coat=.5,cr=.05,noise=(1.3,'#e9eef0',.9)); rbox(p,(5.4,7.6,.1),0,fl,(.1,-.95,-.05))
    vein=mat('#a9b4ba',.3); R=random.Random(5)
    for i in range(20):
        x,y=R.uniform(-1.9,2.2),R.uniform(-2.2,2.5); q=[(x,y,-.0012)]; d=R.uniform(0,6.3)
        for k in range(5): d+=R.uniform(-.7,.7); x+=.16*cos(d); y+=.16*sin(d); q.append((x,y,-.0012))
        tube(p,q,.0025,vein,[.2,1,.8,1,.6,.1],res=4,bev=1)
    for i in range(-2,3): rbox(p,(.004,7.4,.002),0,vein,(i*1.05,-1,.0005))
    for i in range(-3,4): rbox(p,(5.2,.004,.002),0,vein,(0,i*1.05-.4,.0005))
    def wall(x0,x1,z0,z1): rbox(p,(x1-x0,.16,z1-z0),0,wh,((x0+x1)/2,YB+.08,(z0+z1)/2))
    wall(-2.5,DX[0]-.10,0,3.3); wall(DX[1]+.42,2.5,0,3.3); wall(DX[0]-.10,DX[1]+.42,DH+.28,3.3); rbox(p,(.16,7.6,3.3),0,wh,(2.42,-.95,1.65)); rbox(p,(.16,7.6,3.3),0,wh,(-2.25,-.95,1.65)); rbox(p,(5.4,7.6,.1),0,mat('#f3f1ec',.9),(.1,-.95,3.2)); rbox(p,(5.4,.1,3.3),0,wh,(.1,-4.7,1.65))
    # door: black frame, fascia, side panel, glass leaf opened outwards
    for x in(DX[0]-.05,DX[1]+.05): rbox(p,(.10,.20,DH+.10),.012,bk,(x,YB+.06,(DH+.1)/2))
    rbox(p,(DX[1]-DX[0]+.62,.22,.26),.012,bk,((DX[0]+DX[1])/2+.21,YB+.05,DH+.15)); text(p,'КИІМ ӘЛЕМІ',.125,mat('#ffffff',.5,em=.9),((DX[0]+DX[1])/2+.2,YB-.068,DH+.15),ext=.004,bev=0,f=RB)
    rbox(p,(.36,.18,DH),.012,bk,(DX[1]+.24,YB+.05,DH/2)); [text(p,c,.17,mat('#f4f0e6',.5,em=.5),(DX[1]+.24,YB-.048,1.48-.25*i),ext=.003,bev=0,f=RB) for i,c in enumerate('СӘНДІ')]
    dr=A.door=empty(p,(DX[0]+.02,YB+.14,0)); gl=mat('#cfe8f2',.05,coat=1,alpha=.16)
    for x in(.03,.91): rbox(dr,(.06,.045,DH-.04),.008,bk,(x,0,DH/2))
    for z in(.06,DH-.05): rbox(dr,(.92,.045,.09),.008,bk,(.47,0,z))
    dr.rotation_euler=(0,0,rad(104)); rbox(dr,(.84,.012,DH-.16),0,gl,(.47,0,DH/2)); tube(dr,[(.82,-.06,.75),(.82,-.075,1.0),(.82,-.06,1.25)],.014,mat('#c8a064',.25,metal=.9))
    # teal banner with ornament
    bn=mat('#12a0b4',.8,sheen=.4,bump=('n_fine.png',6,'box',.3,.01)); rbox(p,(2.0,.03,.70),.01,bn,(-1.02,YB-.05,2.62),(rad(3),0,0)); gold=mat('#ffd23c',.5,em=.35); None
    for i in range(15):
        for z in(2.33,2.90): e=empty(p,(-1.95+.133*i,YB-.075,z),(0,pi/4,0)); rbox(e,(.038,.01,.038),.004,gold)
    # racks on the back wall and right wall
    cols=['#7a2430','#22365e','#1c1e26','#2b4a78','#30343f','#8a5a34','#1c1e26','#3f6b5a','#c9b79a','#22365e','#d9772b','#30343f']
    def rail(a,b,z,n,kind,yaw0,s0=0):
        a,b=V(a),V(b); tube(p,[tuple(a+V((0,0,z))),tuple(b+V((0,0,z)))],.011,mt,res=2)
        for i in range(n): q=a.lerp(b,(i+.6)/(n+.2)); garment(p,(q.x,q.y,z-.055),yaw0+(rad(62)+R.uniform(-.12,.12) if i not in(0,) else 0),cols[(i*5+s0)%12],(kind if kind==2 else (i+s0)%2),.98)
    rail((.18,YB-.24,0),(2.2,YB-.24,0),1.82,12,0,0,0); rail((.18,YB-.24,0),(2.2,YB-.24,0),1.02,13,2,0,4); rail((2.13,2.2,0),(2.13,-1.2,0),1.82,15,0,pi/2,2); rail((2.13,2.2,0),(2.13,-1.2,0),1.02,16,2,pi/2,7)
    for x in(.14,1.2,2.24): rbox(p,(.03,.03,2.35),.005,mt,(x,YB-.10,1.18))
    rbox(p,(2.1,.30,.04),.008,wood,(1.18,YB-.17,2.12)); rbox(p,(.30,3.4,.04),.008,wood,(2.18,.5,2.12))
    for i,x in enumerate((.42,.80,1.20,1.62,1.98)):
        for j in range(3 if i%2 else 2): rbox(p,(.27,.22,.065),.028,mat(cols[(i*3+j*2)%12],.9,bump=('knit_b.png',6,'box',.4,.01)),(x,YB-.18,2.175+.066*j))
    # left side: cabinet, plant, stool, floor rack
    rbox(p,(.42,.44,1.95),.03,mat('#f4f4f2',.4,coat=.3),(-1.92,2.30,.975)); [rbox(p,(.32,.012,.018),.004,mat('#9aa0a8',.5),(-1.92,2.075,1.75-.035*i)) for i in range(6)]
    cyl(p,.15,.11,.24,mat('#d98a4c',.7),(-1.86,1.55,.12)); 
    for i in range(15): a=i*2.4; r_=.10+.17*((i*7)%5)/5; h=.45+.30*((i*3)%5)/5; tube(p,[(-1.86,1.55,.22),(-1.86+r_*.5*cos(a),1.55+r_*.5*sin(a),.22+h*.7),(-1.86+r_*1.3*cos(a),1.55+r_*1.3*sin(a),.22+h)],.030,mat('#2f8a4a',.5,coat=.3),[.25,1.1,.1],res=5)
    A.seat=empty(p,(-1.75,-.55,0)); cyl(A.seat,.20,.20,.09,mat('#f0b429',.7),(0,0,.42),bev=.03); [cyl(A.seat,.014,.014,.38,mt,(.13*cos(k*pi/2+.8),.13*sin(k*pi/2+.8),.19),bev=0) for k in range(4)]
    cyl(p,.11,.11,.60,mat('#f3f5f6',.4,coat=.4),(.08,YB-.30,.30)) if 0 else None
    # ceiling track lights
    for y in(1.3,-.6):
        rbox(p,(3.6,.045,.035),.006,bk,(.1,y,3.12))
        for x in(-1.3,-.4,.5,1.4): cyl(p,.045,.055,.13,bk,(x,y,3.03),(rad(25),0,0),bev=.006); ico(p,.040,glow('#fff1d8',6),2,(x,y-.028,2.965),(1,1,.4))
    # mannequin
    M=A.man=Person('mq',skin='#d8b98f',hair='none',top=('#8b8d94','#6f727a'),pants='#5a4a44',shoe='#9c6a3a',blush=0); use('mq'); [hide(e[0]) for e in M.eye]; hide(M.head,False)
    M.pose(x=-1.42,y=.62,yaw=rad(32),L=(.24,-.05,.02),R=(-.24,-.05,.02)); [hide(e[0]) for e in M.eye]; [hide(b) for b in M.brow]; [setattr(o,'hide_render',True) for o in(M.mouth.a,M.mouth.te,M.mouth.to,M.mouth.lip)]
    lathe(M.H,[(.236,.06),(.243,.10),(.225,.17),(.15,.235),(.03,.262),(.001,.264)],mat('#7a2430',.95,bump=('knit_b.png',8,'box',.6,.012)),36,20)
    # street in the doorway
    use('street'); s=empty(); obj(pymesh([(-9,YB+.17,-.02),(9,YB+.17,-.02),(9,16,-.02),(-9,16,-.02)],[(0,1,2,3)],SNOWG()),s); quad_=lambda x0,x1,z0,z1,y,m: obj(pymesh([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[(0,1,2,3)],m),s); quad_(-14,14,-1,14,17,glow('#a9d4f5',1.25)); 
    for i,(x,w,h,c) in enumerate(((-6.4,2.8,5.4,'#e8b08a'),(-3.2,2.9,7.2,'#f2c79c'),(.2,3,5.8,'#dd9c86'))):
        rbox(s,(w,.6,h),.03,mat(c,.9,em=.28),(x,12.5,h/2))
        for a in range(5):
            for b in range(int(h/.75)-1): rbox(s,(.30,.03,.40),.01,mat('#7fa3c4',.2,coat=1,em=.15),(x-w/2+.38+a*(w-.76)/4,12.18,.9+.75*b))
    car(s,(-2.7,6.4,0),.05,'#e2483a',False,3); car(s,(-.4,6.7,0),pi,'#f0f1f3',False,9); pine(s,2.0,.62,(-3.9,8.6,0),2); pine(s,2.4,.7,(-1.6,9.2,0),5)
    for o in COLS['street'].objects: o.visible_shadow=False
    use('Ls'); light('SUN',(-3,8,5),6.5,'#ffd9a0',.02,None).rotation_euler=V((.34,-1,-.50)).to_track_quat('-Z','Y').to_euler()
    light('AREA',(.9,-2.6,2.9),88,'#fff0dc',1.6,(0,.6,.8)); light('AREA',(-1.2,-1.4,2.9),34,'#dfeaff',1.5,(0,.8,.8)); light('AREA',(.6,1.0,3.05),60,'#fff2de',1.4,(.2,1.0,0)); light('AREA',(-.9,YB+.4,1.2),44,'#ffe6c4',.9,(-.3,0,.8)); A.fr=light('AREA',(.2,-3.2,1.1),30,'#fff0e2',1.5,(0,.5,1.0))
    # cast
    S=A.S=Person('S',skin='#ffd9bd',hair='none',hairc='#17141b',top=('#262834','#2f3240'),pants='#262834',shoe='#15161c',lash=True,nose=.8,lipc='#d3404e',blush=.6); longhair(S,('#15131a','#2c2633'),False); use('S'); 
    vs=[(-.052,-.118,.375),(.052,-.118,.375),(.030,-.137,.22),(-.030,-.137,.22),(0,-.141,.12)]; w_=mat('#fbf7ef',.8); lathe(S.b,[(.1655,.10),(.1675,.18),(.1700,.26),(.1525,.325),(.108,.372),(.062,.400)],w_,200,70,sy=.80,fn=lambda c,a,k:[c[0]*(1 if (c[1]<0 and abs(c[0])<.21*max(0,c[2]-.115)) else .93),c[1]*(1.012 if (c[1]<0 and abs(c[0])<.21*max(0,c[2]-.115)) else .93),c[2]])
    lap=mat('#343846',.7)
    for s_ in(-1,1): tube(S.b,[(s_*.062,-.085,.385),(s_*.075,-.128,.30),(s_*.045,-.143,.20),(s_*.012,-.142,.10)],.016,lap,[.8,1.4,1.2,.4],res=5); ico(S.b,.011,mat('#d9b45a',.3,metal=.9),2,(.018,-.142,.06-.06*(s_+1)/2)) if s_>0 else None
    rbox(S.b,(.075,.008,.030),.005,mat('#ffd23c',.5,em=.2),(.092,-.132,.245),(0,0,rad(28)))
    C=A.C=Person('C',skin='#f9cfae',hair='none',hairc='#5a3420',top=('#27407a','#e23b48'),pants='#23252e',shoe='#f1efe9',lash=True,nose=.9,lipc='#cf5a5a',blush=.5); longhair(C,('#4d2c1a','#8a5530'),True); use('C')
    torus(C.b,.158,.010,mat('#ffffff',.85),(0,0,-.006),scl=(1,.82,1)); prof=[(.160,.0),(.163,.08),(.166,.18),(.168,.26),(.150,.325),(.105,.372)]; tube(C.b,[(0,-r_*.80-.004,z) for r_,z in prof],.006,mat('#e8c56a',.3,metal=.9),res=5)
    A.bag=empty(C.b,(-.19,-.03,-.06)); rbox(A.bag,(.06,.16,.12),.02,mat('#8a4a2c',.45,coat=.4),(0,0,-.02)); rbox(A.bag,(.066,.14,.05),.015,mat('#a85e38',.45,coat=.4),(-.002,0,.02)); ico(A.bag,.014,mat('#ffd98a',.25,metal=1),2,(-.036,0,0)); tube(C.b,[(-.19,-.06,.0),(-.115,-.150,.20),(.05,-.125,.345),(.10,-.02,.385),(.06,.10,.34),(-.10,.145,.20),(-.19,.02,.0)],.0065,mat('#e8c56a',.3,metal=.9),res=6)
    use('phone'); A.ph=Phone(None,glow('#8fd0ff',1.0),1.05)
    use('fx'); A.st=Bits(40,mat('#ffffff',.9,em=.55,uniq='steam')); A.sw=Bits(10,mat('#bfe6ff',.05,coat=1,em=.2,uniq='sweat'))
    world('#dfe9f5',.62)
def gait(ph,w,s=1.,wide=.075):
    f=lambda k:(k*wide,-.095*s*cos(ph+(0 if k>0 else pi))*w,.055*max(0,sin(ph+(0 if k>0 else pi)))*w,.25*sin(ph+(0 if k>0 else pi))*w); return f(1),f(-1)
def L_(t,w,z,*k):
    if isinstance(k[0][1],tuple): return tuple(lag(lambda q:K(q,*k)[i],t,w=w,z=z) for i in range(len(k[0][1])))
    return lag(lambda q:K(q,*k),t,w=w,z=z)
def M_(P): return Matrix.LocRotScale(P.root.location,P.root.rotation_euler,P.root.scale)@Matrix.LocRotScale(P.b.location,P.b.rotation_euler,P.b.scale)
def bl(t,ts,u): return .05 if blinkf(t,ts) else u
CP=((-.3,(-.95,3.05)),(2.65,(-.20,-.30),'lin'),(3.35,(-.36,.10)),(4.3,(-.47,.34)),(5.35,(-.50,.36)),(7.35,(-.92,2.55),'lin'),(8.0,(-1.06,3.40),'lin'),(8.7,(-1.02,3.12)))
SP=((0,(.44,1.62)),(2.05,(.46,1.62)),(3.0,(.47,.80)),(4.0,(.42,.36)),(5.5,(.40,.36)),(7.9,(-.17,1.82)),(9.62,(-.17,1.82)),(10.4,(-.02,1.40)))
def spd(P,t): a=V(K(t-.04,*P)); b=V(K(t+.04,*P)); return (b-a).length/.08
def dist(P,t):
    s=0; n=int(max(0,t)/.05)
    for i in range(n): s+=(V(K((i+1)*.05,*P))-V(K(i*.05,*P))).length
    return s+(V(K(t,*P))-V(K(n*.05,*P))).length
PK=dict(rel=6.72,land=6.98,up=9.0,thr=9.42,cat=9.66)
def shot(t):
    show('set','street','Ls','mq','S','C','phone','fx'); S,C=A.S,A.C; e=env(t)
    # ------------------------------ customer
    x,y=L_(t,14,.8,*CP); v=cl(spd(CP,t)/.55); run=sm(t,5.4,5.7)*(1-sm(t,7.6,8.0)); ph=dist(CP,t)*lp(13.5,14.5,run); fL,fR=gait(ph,v,1+.35*run)
    yw=L_(t,13,.62,(0,rad(13)),(2.75,rad(12)),(3.25,rad(58),'o'),(5.35,rad(50)),(5.75,rad(190)),(8.05,rad(182)),(8.5,rad(375)))
    sc_=sm(t,2.95,3.15); fear=sm(t,3.95,4.12); snob=1-sm(t,2.75,2.95); out=sm(t,8.2,8.5); got=sm(t,9.64,9.70); J=lambda a,d=.22: sin(cl((t-a)/d)*pi)
    jump=.055*J(3.14)+.05*J(4.06)+.05*J(5.38)
    arm=.10*cos(ph)*v
    RH=(-.20,-.17,.12+.02*sin(ph)); LH=(.235,-.03-arm,.02)
    if t>2.9: a=sm(t,2.95,3.2)*(1-sm(t,5.4,5.7)); LH=tuple(lp(p,q,a) for p,q in zip(LH,(.17,-.25,.28+.012*sin(t*40)*fear)))
    if t>5.4: RH=(-.27,-.12+.12*cos(ph)*run,.24); LH=(.27,-.10-.12*cos(ph)*run,.24)
    if t>8.0: g=out; RH=tuple(lp(p,q,g) for p,q in zip(RH,(-.10,-.27,.24+.05*sm(t,9.42,9.6)))); LH=tuple(lp(p,q,g) for p,q in zip(LH,(.10,-.27,.24+.05*sm(t,9.42,9.6))))
    C.pose(x=x,y=y,yaw=yw,bob=.014*abs(sin(ph))*v+jump,lean=lp(.02,-.10*fear,sc_)+.26*run+.10*out,side=.035*sin(ph)*v,twist=.10*cos(ph)*v,hy=lp(lag(lambda q:K(q,(.5,0),(.9,-.42),(1.8,-.45),(2.3,.20)),t),lp(.0,.15,sc_),1-snob)+.0,hp=lp(.0,-.13,snob)+.10*out,hr=.05*sin(ph)*v+.07*snob,
        fL=fL,fR=fR,L=LH,R=RH,Lf=(.18,.5,.6) if t<2.9 else (.08,.8,.8),Rf=(.55,.2,.7) if t<PK['rel'] or t>PK['cat'] else (.08,.7,.7),up=lp(bl(t,(.6,1.9),.44),bl(t,(3.75,4.9,9.0),1.0),1-snob),lo=lp(.62,.10,1-snob),look=(lp(-.25,.15,1-snob),lp(.25,0,1-snob)),pu=lp(1,.72,1-snob),brow=(lp(.25,1.0,1-snob),lp(-.10,.34,1-snob)),
        m=(lp(.024,.034,sc_),lp(0,.42+.45*fear+.2*got,sc_),lp(-.35,-.4,sc_)),sweat=t if 3.9<t<8 else 0)
    C.hl.rotation_euler=(.10*sin(ph*2)*v-.22*run+.10*jump*8,.05*sin(ph)*v,-.25*(yw-L_(t-.07,13,.62,(0,rad(13)),(2.75,rad(12)),(3.25,rad(58),'o'),(5.35,rad(50)),(5.75,rad(190)),(8.05,rad(182)),(8.5,rad(375))))); A.bag.rotation_euler=(.18*sin(ph)*v,0,0)
    # ------------------------------ shop assistant
    x2,y2=L_(t,13,.8,*SP); v2=cl(spd(SP,t)/.5); ph2=dist(SP,t)*13.5; g1,g2=gait(ph2,v2,1.1)
    yw2=L_(t,14,.65,(0,rad(-64)),(1.2,rad(-52)),(2.1,rad(-34)),(3.2,rad(-48)),(3.95,rad(-44)),(4.1,rad(-30)),(5.5,rad(-34)),(6.2,rad(-138)),(7.6,rad(-150)),(8.2,rad(-104)),(9.05,rad(-104)),(9.3,rad(-122)),(9.62,rad(-122)),(10.05,rad(8)))
    ang=sm(t,2.10,2.24)*(1-sm(t,9.72,9.95)); done=sm(t,9.75,9.95); nice=1-sm(t,2.0,2.2); cr=L_(t,14,.75,(7.75,0.),(8.35,1.),(8.95,1.),(9.25,0.)); thr=K(t,(9.22,0),(9.38,-1),(9.46,1,'i'),(9.62,1),(9.8,0)); pt=max(sm(t,2.12,2.28)*(1-sm(t,2.75,2.95)),sm(t,4.0,4.1)*(1-sm(t,5.0,5.2)),sm(t,5.34,5.46)*(1-sm(t,5.9,6.15))); fist=sm(t,3.05,3.18)*(1-sm(t,3.9,4.0)); sh=sin(t*46)*.012*(sm(t,3.1,3.2)*(1-sm(t,3.95,4.0)))
    mixv=lambda a,b,k: tuple(lp(p,q,k) for p,q in zip(a,b)); R0=(-.235,-.03+.10*cos(ph2)*v2,.02); L0=(.235,-.03-.10*cos(ph2)*v2,.02)
    wel=sm(t,.05,.35)*nice; R1=mixv(R0,(-.27,-.24,.20+.02*sin(t*5)),wel); L1=mixv(L0,(.07,-.235,.16),wel); 
    R1=mixv(R1,(-.16,-.30,.42+.03*e),0 if pt==0 else 0); L1=mixv(L1,(.24,-.03,.10),ang*(1-fist)); R1=mixv(R1,(-.30,-.02,.10),ang*(1-fist))
    far=(-.42,.16,.36); near_=(-.43,-.13+.03*sin(t*22),.43); R1=mixv(R1,near_,pt); L1=mixv(L1,(.215,-.12,.02),pt)
    R1=mixv(R1,(-.20,-.25,.42+.035*sin(t*30)),fist); L1=mixv(L1,(.20,-.25,.42-.035*sin(t*30)),fist); sho=sm(t,6.36,6.46)*(1-sm(t,6.95,7.2)); R1=mixv(R1,(-.24,-.20,.55+.04*sin(t*28)),sho)
    R1=mixv(R1,(-.05,-.31,.10),cr); L1=mixv(L1,(.16,-.19,.03),cr)
    if thr<0: R1=mixv(R1,(-.31,.02,.58),-thr)
    elif thr>0: R1=mixv(R1,(-.16,-.32,.44),thr)
    if done>0: cl_=abs(sin((t-9.95)*2*pi*2.3)); R1=mixv(R1,(-.045,-.255,.235+.05*cl_),done); L1=mixv(L1,(.045,-.255,.235-.05*cl_),done)
    S.pose(x=x2,y=y2,yaw=yw2,bob=-.215*cr+.012*abs(sin(ph2))*v2+.03*J(2.18)+.03*J(4.04)+.02*J(5.36),by=.07*cr,lean=.05+.05*wel+.13*ang*(1-cr)*max(e,.4)+.70*cr+(.22*thr if thr else 0),side=.03*sin(ph2)*v2+sh,twist=.10*cos(ph2)*v2+(.05*pt)+(-.5*thr if thr<0 else .35*thr),
        hy=lp(lag(lambda q:K(q,(0,-.25),(1.2,-.10),(2.0,.10)),t),.18*0,1-nice)-.34*sm(t,4.0,4.15)*(1-sm(t,5.6,6.0)),hp=lp(.02+.04*sin(t*6)*e,-.02-.10*e,1-nice)+.20*cr,hr=.10*wel*sin(t*2.6+.5)+sh*2,fL=g1,fR=g2,L=L1,R=R1,Lf=(lp(.12,.98,max(fist,.7*ang*(1-cr)*(1-pt))),.4,.6),Rf=(lp(.10,1.0,max(fist,sho,.7*ang*(1-pt)*(1-cr))),.5,.6),
        up=bl(t,(.75,1.75,3.02,5.2,7.4,8.6,10.0),lp(lp(.76,.60,ang),.62,done)),lo=lp(lp(.62,.42,ang),.78,done),pu=lp(1.08,.74,ang),look=(lp(-.10,0,ang),-.1*cr),brow=(lp(.75,-.40,ang),lp(.06,-.44,ang)),
        m=(lp(lp(.056,.046+.016*e,ang),.056,done),lp(lp(.10+.50*e,.10+1.0*e,ang),.0,done),lp(lp(.95,-.55,ang),1.0,done)),mk=dict(tz=.36))
    S.hl.rotation_euler=(.06*sin(ph2*2)*v2-.55*cr*0+.5*cr,.04*sin(ph2)*v2+sh*3,-.22*(yw2-A.__dict__.get('_y',yw2)))
    # ------------------------------ phone she drops, and gets back
    mc,ms=M_(C),M_(S); hc=mc@(V(RH)+V((.0,-.035,-.035))); hs=ms@(V(R1)+V((0,-.03,-.05))); P=A.ph.o; fx=V((-.50,1.78,.012))
    if t<PK['rel']: P.location=hc; P.rotation_euler=(-.5,.1,yw)
    elif t<PK['land']+.34:
        if 'd0' not in A.__dict__: A.d0=V((-.84,1.72,.62))
        k=cl((t-PK['rel'])/(PK['land']-PK['rel'])); b=cl((t-PK['land'])/.34); q=A.d0.lerp(fx,.75*k+.25*b); q.z=lp(A.d0.z,.012,k*k)+.10*4*b*(1-b)*(k>=1); P.location=q; P.rotation_euler=(lp(-.5,-pi/2,max(k*.5,b)),5*k*(1-k)+3*b*(1-b),k+b*1.5)
    elif t<PK['up']-.25: P.location=fx; P.rotation_euler=(-pi/2,0,2.5)
    elif t<PK['thr']: k=sm(t,PK['up']-.25,PK['up']-.05); P.location=fx.lerp(hs,k); P.rotation_euler=(lp(-pi/2,-.3,k),0,lp(2.5,yw2,k))
    elif t<PK['cat']: k=(t-PK['thr'])/(PK['cat']-PK['thr']); a=V((-.42,2.06,.98)); b=V((-1.0,2.86,.74)); q=a.lerp(b,k); q.z+=.42*sin(k*pi); P.location=q; P.rotation_euler=(k*9,k*5,.4)
    else: P.location=mc@V((0,-.295,.27)); P.rotation_euler=(-.35,0,yw)
    # steam from the ears, only while she boils
    hw=S.root.matrix_world if 0 else None; H=ms@Matrix.Translation(S.N.location)@S.N.rotation_euler.to_matrix().to_4x4()@Matrix.Translation(S.H.location)@S.H.rotation_euler.to_matrix().to_4x4(); r=np.random.RandomState(2); po=[];rr=[]
    for i in range(40):
        t0=3.05+i*.023; a=(t-t0)/.55; sd=1 if i%2 else -1; w=r.uniform(-1,1,3); po.append(tuple(H@V((sd*(.27+.34*max(0,a)**.7),.03+.05*w[1]*max(0,a),.02+.16*max(0,a)+.05*w[2]*max(0,a))))); rr.append((.016+.040*a)*(1-a)**.5 if 0<a<1 else 1e-4)
    A.st.set(po,rr); A.sw.set(np.zeros((10,3)),1e-4)
    # ------------------------------ camera
    p=L_(t,5,.95,(0,(.42,-1.55,1.12)),(.3,(.42,-1.65,1.10)),(2.6,(.16,-2.72,1.02)),(3.2,(.02,-2.40,1.02)),(5.3,(-.02,-2.02,1.02)),(6.0,(.15,-1.7,1.05)),(8.2,(.34,-.62,1.02)),(9.6,(.34,-.66,.98)),(10.4,(.22,-.74,1.0)))
    g=L_(t,5,.95,(0,(-.18,1.5,.90)),(2.6,(-.02,.1,.94)),(3.2,(.0,.4,.98)),(5.3,(-.02,.4,.98)),(6.2,(-.25,1.1,.92)),(8.2,(-.52,2.0,.74)),(9.0,(-.55,2.0,.78)),(9.9,(-.40,1.8,.90)),(10.4,(-.34,1.7,.92)))
    kick=.02*sum(exp(-(t-a)*9)*sin((t-a)*60) for a in(2.18,3.14,4.06,5.38,6.44) if t>a); camera(p,V(g)+V((kick,0,kick*.6)),26,4.5,t,.8,roll=kick*.5,foc=K(t,(0,(-.2,1.5,.9)),(2.2,(0,.3,.9)),(5.3,(0,.36,1)),(7.5,(-.6,1.9,.8)),(10.4,(-.3,1.6,.9))))
