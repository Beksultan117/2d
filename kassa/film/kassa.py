"""at the till: school English against a foreign customer, who turns out to speak Kazakh. shot(t) poses everything for time t"""
import sys,os,json
D_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(D_,'..','..',d,'film') for d in('snow','smile','qar','shop')]
from shop import *
NF=1043; ENV2=json.load(open(os.path.join(D_,'env.json'))); G=type('NS',(),{})()
CUT=((0,'A'),(5.6333,'B'),(8.0333,'C'),(14.9667,'A'),(19.8333,'B'),(26,'C'),(30,'B'),(33.2333,'C'),(39.0667,'B'),(40.9667,'C'))
def ev(w,t): i=t*100; k=int(i); E_=ENV2[w]; return lp(E_[k],E_[k+1],i-k) if 0<=k<len(E_)-1 else 0
def suit(P,shirt,lapel,sq=None,tie=None,btn='#d9b45a'):
    use(P.name); w_=mat(shirt,.8); q=lambda c:c[1]<0 and abs(c[0])<.21*max(0,c[2]-.115)
    lathe(P.b,[(.1655,.10),(.1675,.18),(.1700,.26),(.1525,.325),(.108,.372),(.062,.400)],w_,200,70,sy=.80,fn=lambda c,a,k:[c[0]*(1 if q(c) else .93),c[1]*(1.012 if q(c) else .93),c[2]]); lap=mat(lapel,.7)
    for s_ in(-1,1): tube(P.b,[(s_*.062,-.085,.385),(s_*.075,-.128,.30),(s_*.045,-.143,.20),(s_*.012,-.142,.10)],.017,lap,[.8,1.5,1.2,.4],res=5)
    for z in(.06,.0): ico(P.b,.011,mat(btn,.3,metal=.6),2,(.018,-.142,z))
    if sq: rbox(P.b,(.075,.008,.030),.005,mat(sq,.5,em=.1),(.092,-.132,.245),(0,0,rad(28)))
    if tie:
        tm=mat(tie,.6); rbox(P.b,(.040,.026,.034),.010,tm,(0,-.108,.362),(rad(-25),0,0),taper=1.3); tube(P.b,[(0,-.112,.350),(0,-.140,.27),(0,-.150,.17),(0,-.147,.115)],.016,tm,[.7,1.15,1.35,.5],res=5)
        for z in(.31,.255,.20): rbox(P.b,(.036,.004,.008),.002,mat('#f2f2f2',.6),(0,-.146+.10*max(0,z-.24),z),(0,rad(32),0))
def shorthair(P,col):
    """close crop with fine curls"""
    use(P.name); m=mat(col,.8,bump=('n_fine.png',14,'box',.9,.012)); top=lambda d:(d.y>.10 and d.z>-.30) or d.z>.66-.06*max(0,-d.y) or (d.y>-.42 and d.z>.02 and abs(d.x)>.72) or (d.y>-.60 and d.z>.50); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if not top(v.co)],context='VERTS')
    for v in bm.verts: v.co=lpt(v.co,.014+.020*max(0,v.co.z))
    o=obj(mesh_from(bm,m),P.H); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.02; q.offset=-1; R=random.Random(8); bm=bmesh.new(); n=0
    for i in range(1500):
        z=1-2*(i+.5)/1500; a=i*2.39996; w=sqrt(1-z*z); d=V((w*cos(a),w*sin(a),z))
        if d.z>.30 and top(d*1.0) and top((d-V((0,.0,.05))).normalized()): bmesh.ops.create_icosphere(bm,subdivisions=1,radius=R.uniform(.013,.018),matrix=Matrix.Translation(lpt(d,.018+.022*max(0,d.z)+R.uniform(0,.006))))
    obj(mesh_from(bm,m),P.H)
def puffer():
    e=G.J=empty(); m=mat('#c9ab82',.55,coat=.25,cr=.3,bump=('n_fine.png',7,'box',.35,.01)); br=mat('#8a5128',.4,coat=.4,cr=.25); fur=mat('#5b3a22',.95,sheen=.5,bump=('n_fine.png',16,'box',1.,.02)); G.jb=empty(e)
    pr=[]
    for i in range(7): z=-.50+.066*i; r=.165+.006*(3-abs(i-3)); pr+=[(r-.014,z),(r+.012,z+.020),(r+.012,z+.046),(r-.014,z+.066)]
    lathe(G.jb,[(.001,-.51)]+pr+[(.10,-.02),(.07,.0)],m,40,60,sy=.44); lathe(G.jb,[(.001,-.515),(.140,-.514),(.150,-.505)],br,30,10,sy=.42)
    for s in(-1,1):
        q=[(s*(.145+.03*u+.02*u*u),-.01,-.075-.38*u) for u in np.linspace(0,1,15)]; tube(G.jb,q,.050,m,[1.12 if k%2 else .88 for k in range(15)],res=4,bev=5); ico(G.jb,.043,br,2,q[-1],(1,1,.6))
    torus(G.jb,.085,.040,fur,(0,.0,.005),(rad(12),0,0),(1.05,.75,1.)); tube(G.jb,[(0,-.082,-.02),(0,-.092,-.25),(0,-.086,-.49)],.007,mat('#7a5a34',.3,metal=.7),res=4)
    rbox(G.jb,(.05,.006,.07),.004,mat('#ffffff',.6),(.12,-.085,-.40),(0,rad(12),0))
    use('dr'); d=G.D=empty(); f=lambda c,a,k:[c[0]*(1+.16*max(0,-c[2]/.45)**1.5*sin(a*7+1)+.05*sin(a*3)*max(0,-c[2])),c[1]*(1+.16*max(0,-c[2]/.45)**1.5*sin(a*7+1)),c[2]+.035*sin(a*4+.6)*max(0,-c[2]/.45)]
    pr=[(.001,.262),(.10,.248),(.175,.205),(.228,.14),(.258,.06),(.266,.05),(.274,-.03),(.262,-.05),(.270,-.06),(.284,-.15),(.270,-.17),(.280,-.18),(.300,-.28),(.284,-.30),(.294,-.31),(.318,-.42),(.306,-.43)]
    lathe(d,pr,m,72,90,sy=1.,fn=f); lathe(d,[(.300,-.425),(.10,-.40),(.001,-.40)],br,60,20,fn=f); torus(d,.10,.042,fur,(.03,.13,.225),(rad(-38),rad(8),0),(1.1,.8,1.))
    for s_ in(-1,1): q=[(s_*(.235+.07*u),-.09-.03*u,-.02-.44*u) for u in np.linspace(0,1,15)]; tube(d,q,.050,m,[1.12 if k%2 else .88 for k in range(15)],res=4,bev=5); ico(d,.043,br,2,q[-1],(1,1,.6))
    tube(d,[(0,-.262,.06),(0,-.285,-.10),(0,-.300,-.26),(0,-.318,-.41)],.007,mat('#7a5a34',.3,metal=.7),res=4)
def build():
    use('set'); p=empty(); wh=mat('#f3e9d8',.85); bk=mat('#1d2027',.45,coat=.3); wood=mat('#c48f58',.5,noise=(2.2,'#a8733f',.8),coat=.25,cr=.25); mt=mat('#262931',.35,metal=.6); teal=mat('#12a0b4',.8,sheen=.4,bump=('n_fine.png',6,'box',.3,.01)); gold=mat('#ffd23c',.5,em=.3); R=random.Random(4)
    rbox(p,(6,7,.1),0,mat('#e6e6e2',.12,coat=.5,cr=.05,noise=(1.3,'#e9eef0',.9)),(.3,-.8,-.05)); v=mat('#a9b4ba',.3)
    for i in range(-3,4): rbox(p,(.004,6.6,.002),0,v,(i*.9,-.8,.0005)); rbox(p,(5.6,.004,.002),0,v,(.3,i*.9-.5,.0005))
    rbox(p,(6,.1,3.3),0,wh,(.3,1.95,1.6)); rbox(p,(.1,7,3.3),0,wh,(-2.05,-.8,1.6)); rbox(p,(.1,7,3.3),0,wh,(3.05,-.8,1.6)); rbox(p,(6,.1,3.3),0,wh,(.3,-4.2,1.6)); rbox(p,(6,7,.1),0,mat('#f3f1ec',.9),(.3,-.8,3.1))
    # till counter
    c=G.ct=empty(p); rbox(c,(.44,2.0,.045),.008,wood,(0,.35,.545)); rbox(c,(.40,1.94,.50),.006,wood,(0,.35,.265))
    for y in(-.64,1.34): rbox(c,(.45,.03,.55),.006,wood,(0,y,.275)); [rbox(c,(.03,.034,.55),.004,bk,(x_,y,.275)) for x_ in(-.215,.215)]
    rbox(c,(.45,2.0,.025),.004,bk,(0,.35,.013))
    # till monitor, printer, bits
    e=empty(c,(-.03,1.02,.57),(0,0,rad(-60))); rbox(e,(.34,.025,.23),.012,bk,(0,0,.24)); rbox(e,(.30,.004,.19),.004,glow('#7cc4ff',.9),(0,-.014,.24)); cyl(e,.02,.03,.14,mt,(0,.01,.07)); cyl(e,.09,.10,.015,mt,(0,.01,.008))
    rbox(c,(.17,.15,.12),.025,mat('#f1f2f3',.4,coat=.4),(.05,.68,.63)); rbox(c,(.12,.005,.07),.002,mat('#ffffff',.8),(.05,.60,.70),(rad(-20),0,0)); cyl(c,.035,.032,.09,mat('#e2483a',.5),(-.14,.72,.61)); 
    for i,q in enumerate(('#ffd23c','#2b4a78','#3f8f5a')): cyl(c,.006,.006,.13,mat(q,.5),(-.145+.013*i,.72,.68),(rad(8*(i-1)),rad(10*i-8),0),bev=0)
    # back wall (seen in the side view): tall wood shelf, yellow boxes, heads with hats, air conditioner, jackets
    for x in(-1.30,-.62): rbox(p,(.035,.42,2.0),.004,wood,(x,1.68,1.0))
    for z in(.35,.72,1.10,1.48,1.99): rbox(p,(.70,.42,.035),.004,wood,(-.96,1.68,z))
    rbox(p,(.68,.02,2.0),0,wood,(-.96,1.88,1.0)); [rbox(p,(.31,.36,.27),.012,mat('#f2c51d',.6),(-1.13+.34*i,1.68,2.15)) for i in(0,1)]
    for i,z in enumerate((.37,.74,1.12,1.50)):
        for j in range(3):
            for k in range(2+(i+j)%2): rbox(p,(.17,.26,.055),.022,mat(['#2b4a78','#7a2430','#e9dcc3','#3f6b5a','#30343f','#d9772b','#8d95a5'][(i*3+j+k*2)%7],.9,bump=('knit_b.png',6,'box',.4,.01)),(-1.16+.20*j,1.58,z+.045+.056*k))
    rbox(p,(1.7,.36,.035),.004,wood,(.42,1.72,1.16)); hd=mat('#efece4',.6)
    for i,(x,q) in enumerate(((-.12,'#30343f'),(.24,'#7a2430'),(.60,'#8a5a34'),(.96,'#2b4a78'))):
        cyl(p,.05,.07,.10,hd,(x,1.66,1.23)); ico(p,.105,hd,3,(x,1.66,1.38),(.88,1,1.15)); h=empty(p,(x,1.65,1.44)); m=mat(q,.9,bump=('knit_b.png',7,'box',.5,.01)); lathe(h,[(.118,-.02),(.128,.02),(.118,.07),(.07,.105),(.001,.115)],m,30,14)
        if i%2==0: ico(h,.10,m,3,(0,-.11,-.005),(1,.8,.12))
        else: ico(h,.034,mat('#f1ede4',.95),2,(0,0,.125))
    cols=['#1c1e26','#30343f','#22365e','#7a2430','#3f6b5a','#8a5a34','#c9b79a','#d9772b']
    tube(p,[(-.42,1.72,1.02),(1.25,1.72,1.02)],.011,mt,res=2); [garment(p,(-.36+.145*i,1.70,.965),rad(70)+R.uniform(-.1,.1),cols[(i*5+1)%8],i%2,.95) for i in range(11)]
    rbox(p,(.52,.20,.20),.03,mat('#f6f6f4',.4,coat=.3),(.45,1.80,1.95)); [rbox(p,(.44,.006,.010),0,mat('#aab0b8',.5),(.45,1.697,1.88+.02*i)) for i in range(3)]
    rbox(p,(1.55,.03,.62),.01,teal,(1.95,1.87,2.0)); rbox(p,(.42,.44,1.9),.02,mat('#f4f4f2',.4,coat=.3),(1.75,1.66,.95))
    # wall behind the assistant: slats, roller blind, teal banner
    rbox(p,(.02,2.4,1.55),0,mat('#fbf4e6',.8,em=.22),(-1.98,-.05,1.45))
    for i in range(12): cyl(p,.030,.030,2.4,mat('#f4ead8',.8,em=.12),(-1.965,-.05,.75+.125*i),(pi/2,0,0),seg=12,bev=0)
    for i in range(7): rbox(p,(.05,.045,3.0),.004,wood if i%2==0 else bk,(-1.95,1.30+.075*i,1.5)); rbox(p,(.05,.045,3.0),.004,wood if i%2==0 else bk,(-1.95,-1.30-.075*i,1.5))
    rbox(p,(.03,3.2,.55),.01,teal,(-1.90,0,2.32),(0,rad(4),0))
    for i in range(22): e=empty(p,(-1.86,-1.5+.143*i,2.10),(pi/4,0,0)); rbox(e,(.01,.036,.036),.004,gold)
    for y in(-.65,.75): # chairs behind her
        e=empty(p,(-1.45,y,0)); rbox(e,(.07,.40,.50),.05,mat('#23262e',.4,coat=.4),(-.12,0,.72)); rbox(e,(.38,.40,.09),.04,mat('#23262e',.4,coat=.4),(.05,0,.45)); cyl(e,.02,.02,.4,mt,(.05,0,.22)); [rbox(e,(.24,.03,.03),.01,mt,(.05+.11*cos(a),.11*sin(a),.03),(0,0,a)) for a in(0,2.1,4.2)]
    # shop floor behind the customer: racks, mannequin, column
    def rail(x,z,y0,y1,n,kind,s0): tube(p,[(x,y0,z),(x,y1,z)],.011,mt,res=2); [garment(p,(x,lp(y0,y1,(i+.5)/n),z-.055),rad(20)+R.uniform(-.12,.12),cols[(i*5+s0)%8],kind if kind==2 else (i+s0)%2) for i in range(n)]
    rail(2.72,1.80,-2.2,1.5,24,0,0); rail(2.72,1.0,-2.2,1.5,24,2,3); rbox(p,(.34,3.9,.04),.006,wood,(2.78,-.35,2.10))
    for y in(-2.25,-.35,1.55): rbox(p,(.03,.03,2.2),.004,mt,(2.75,y,1.1))
    for i in range(9):
        for k in range(2+i%2): rbox(p,(.24,.28,.065),.028,mat(cols[(i*3+k*2+3)%8],.9,bump=('knit_b.png',6,'box',.4,.01)),(2.74,-2.0+.42*i,2.155+.066*k))
    tube(p,[(1.95,-1.7,1.18),(1.95,-.75,1.18)],.011,mt,res=2); [tube(p,[(1.95,y,0),(1.95,y,1.18)],.013,mt,res=2) for y in(-1.7,-.75)]; [garment(p,(1.95,-1.62+.11*i,1.125),rad(20)+R.uniform(-.12,.12),cols[(i*3+2)%8],i%2) for i in range(8)]
    M=Person('mq',skin='#d8b98f',hair='none',top=('#8a5a34','#6b4426'),pants='#30343f',shoe='#3a2a20',blush=0); M.pose(x=2.0,y=.62,yaw=rad(-75)); [hide(e[0]) for e in M.eye]; [hide(b) for b in M.brow]; [setattr(o,'hide_render',True) for o in(M.mouth.a,M.mouth.te,M.mouth.to,M.mouth.lip)]
    use('set')
    for y in(-1.6,.4):
        rbox(p,(4.6,.045,.035),.006,bk,(.4,y,3.02)); [ (cyl(p,.045,.055,.13,bk,(x,y,2.93),(rad(25),0,0),bev=.006),ico(p,.040,glow('#fff1d8',6),2,(x,y-.028,2.865),(1,1,.4))) for x in(-1.2,-.2,.8,1.8)]
    use('Ls'); G.k1=light('AREA',(.2,-2.9,2.6),95,'#fff0dc',1.6,(0,.2,.7)); light('AREA',(0,.9,2.85),55,'#fff2de',1.5,(0,.2,.6)); light('AREA',(1.9,-.6,2.8),60,'#fff0dc',1.4,(2.5,.0,.9)); light('AREA',(-1.2,-.4,2.8),40,'#e6f0ff',1.2,(-1.6,.0,1.0)); G.fr=light('AREA',(1.4,-1.4,1.3),24,'#fff0e2',1.2,(-.5,0,.9)); G.rm=light('AREA',(-1.2,1.3,2.2),26,'#ffe0b8',.8,(0,0,.9))
    for l_ in(G.k1,G.fr): l_.visible_glossy=False
    # cast
    S=G.S=Person('S',skin='#ffd9bd',hair='none',hairc='#17141b',top=('#27407a','#1f3466'),pants='#262834',shoe='#15161c',lash=True,nose=.8,lipc='#d3404e',blush=.6); longhair(S,('#15131a','#2c2633'),False); use('S'); rbox(S.b,(.062,.008,.028),.005,mat('#ffd23c',.5,em=.2),(.082,-.134,.235),(0,0,rad(24)))
    H=G.H=Person('H',skin='#8c5636',hair='none',hairc='#17110f',top=('#651a2e','#551526'),pants='#4a1322',shoe='#2a1a14',nose=1.05,lipc='#8f4a40',blush=.12,warm='#9a5a3c',ear='#7a4530'); suit(H,'#fbf7ef','#7d2239',sq='#fbf7ef',tie='#2456a6',btn='#2a1218'); shorthair(H,'#1b1412'); use('H')
    F=G.F=Person('F',skin='#f3c49c',hair='crop',hairc='#1a1412',top=('#c02a34','#ffffff'),pants='#23252e',shoe='#f1efe9'); use('F'); bg=G.bag=empty(); pw=mat('#fbfaf6',.7); rbox(bg,(.24,.12,.30),.008,pw,(0,0,-.19)); rbox(bg,(.10,.002,.10),.002,mat('#12a0b4',.6),(0,-.062,-.20),(0,pi/4,0)); [tube(bg,[(-.05,s*.055,-.045),(-.04,s*.04,.005),(.04,s*.04,.005),(.05,s*.055,-.045)],.005,mat('#c8a064',.6),res=5) for s in(-1,1)]
    use('jk'); puffer(); use('hg'); G.hg=empty(); tube(G.hg,[(-.17,0,-.05),(-.08,0,-.01),(0,0,.01),(.08,0,-.01),(.17,0,-.05)],.013,mat('#f4f1ea',.4,coat=.4),[.8,1.1,1.2,1.1,.8],res=6); tube(G.hg,[(0,0,.01),(0,0,.05),(.025,0,.075),(.045,0,.05)],.005,mt,res=5)
    world('#e9edf5',.62)
def MB(P): return Matrix.LocRotScale(P.root.location,P.root.rotation_euler,P.root.scale)@Matrix.LocRotScale(P.b.location,P.b.rotation_euler,P.b.scale)
def L2(x,y,yaw,k,w,bz=0): d=V(w)-V((x,y,(.44+bz)*k)); d.rotate(Euler((0,0,-yaw))); return tuple(d/k)       # world point -> body space
def mx(a,b,k): return tuple(lp(p,q,k) for p,q in zip(a,b))
def win(t,a,b,u=.18,v=.22): return sm(t,a,a+u)*(1-sm(t,b,b+v))
def fing(h,n,thumb=False):
    """n straight fingers, the rest folded"""
    for i in range(4):
        c=.02 if i<n else 1.; h['g'][i*2].rotation_euler=(-c*1.55,(1.5-i)*.5*.34*h['m']*(i<n),0); h['g'][i*2+1].rotation_euler=(-c*1.7-.05,0,0)
    if not thumb: h['t'].rotation_euler=(-.9,.1*h['m'],-.7*h['m'])
def shot(t):
    c=[q for a,q in CUT if a<=t+1e-3][-1]; S,H,F=G.S,G.H,G.F; es,eh=ev('S',t),ev('H',t); J=lambda a,d=.24: sin(cl((t-a)/d)*pi)
    vis=['set','Ls','mq','S','jk']; vis+=['H'] if t>2.2 else []; vis+=['F'] if t<3 else []; vis+=['dr'] if t>=41.745 else []
    # ------------------------------ first customer and his bag
    if t<3:
        q=K(t,(1.15,0),(2.5,1,'lin')); x,y=lp(.52,2.5,q),lp(0,-.75,q); yw=K(t,(.95,rad(-72)),(1.35,rad(70))); v=win(t,1.15,2.6); g1,g2=gait(q*2.1*13,v,1.1); hw=K(t,(0,(.03,-.05,.90)),(.45,(.10,-.08,.92)),(.95,(.27,-.10,.93))) ; h=mx(L2(x,y,yw,1.08,hw),(.235,-.10,.06),sm(t,1.1,1.45))
        F.pose(x=x,y=y,yaw=yw,k=1.08,bob=.014*abs(sin(q*27))*v,lean=.05*v,L=(.235,-.05,.02) if t>1.1 else (.22,-.10,.06),R=mx(L2(x,y,yw,1.08,hw),(-.25,-.12,.10),sm(t,1.1,1.45)),Rf=(.75,.1,.7),fL=g1,fR=g2,up=bl(t,(.7,),.7),lo=.5,look=(0,-.1),hp=.03+.05*J(.5,.4),brow=(.5,.05),m=(.05,.0,.9))
        G.bag.location=MB(F)@V(F.hand[1]['o'].location) + V((0,0,-.05))
    # ------------------------------ assistant S : faces +x
    ang=sm(t,33.25,33.45); shock=win(t,32.45,33.2,.12,.1); nice=1-ang; y0=rad(72); 
    ys=y0+{'A':rad(-14),'B':0,'C':rad(4)}[c]; xs=-.50+.05*win(t,33.3,38.6)+.05*win(t,41.2,42.4); L0=(.19,-.20,.16); R0=(-.19,-.20,.16); wd=lambda x,y,z:L2(xs,0,ys,1,(x,y,z))
    L=R=None; L,R=wd(-.17,.17,.60),wd(-.17,-.17,.60); lf=rf=(.10,.5,.6); hp=0; hy=0; look=(0,0); fl=fr=None; hr=0
    k=1-sm(t,.95,1.3); R=mx(R,wd(*K(t,(0,(-.14,-.06,.88)),(.45,(-.07,-.08,.90)),(.95,(.0,-.09,.90)))),k); rf=(.7*k+.1,.2,.7)
    wv=win(t,1.35,2.3); R=mx(R,(-.27,-.17,.50+.0*t),wv); 
    k=win(t,3.9,5.5); R=mx(R,wd(*K(t,(3.9,(-.12,-.05,.80)),(4.25,(.04,-.05,.92)),(4.9,(-.10,-.06,.98)),(5.5,(-.08,-.10,.66)))),k); rf=(max(rf[0],.8*k),.2,.7)
    k=win(t,6.35,7.8); L=mx(L,wd(-.02,.30,.70+.02*sin(t*7)),k); R=mx(R,wd(.0,-.24,.72+.02*sin(t*7+1)),k)
    k=win(t,8.25,9.2); R=mx(R,(-.27,-.15,.52),k); fr=(1,k) if k>.5 else None                       # one ...
    k=win(t,9.9,11.9); R=mx(R,wd(*K(t,(9.9,(-.02,-.05,.66)),(10.4,(-.02,-.06,.62)),(11.0,(-.12,-.12,.86)),(11.9,(-.20,-.38,.70)))),k); rf=(max(rf[0],.8*k),.2,.7); hp+=.22*win(t,9.6,12.0,.3); 
    k=win(t,12.35,13.4); R=mx(R,(-.27,-.15,.52),k); fr=(1,k) if k>.5 else fr
    k=win(t,13.5,14.8); L=mx(L,wd(-.05,.12,.68+.03*sin(t*9)),k); R=mx(R,wd(-.05,-.14,.68-.03*sin(t*9)),k); hp+=.18*k
    k=win(t,16.1,17.25); R=mx(R,(-.03,-.185,.25+.01*sin(t*8)),k)                                      # my name is ...
    shk=win(t,17.3,19.1,.3,.3); hs=(-.01,-.10,.76+.030*sin(t*17)*win(t,17.7,18.9)); R=mx(R,wd(hs[0]-.05,hs[1],hs[2]),shk); rf=(max(rf[0],.45*shk),.1,.7)
    k=win(t,21.85,23.2); R=mx(R,(-.05,-.205,.27+.03*es),k); L=mx(L,(.27,-.20,.30+.04*es),k)
    k=win(t,23.9,25.9); R=mx(R,(-.26,-.16,.53),k); n=1+(t>24.75)+(t>25.1); fr=(n,k) if k>.5 else fr
    k=win(t,25.9,26.65,.1); R=mx(R,(-.27,-.16,.53+.02*J(26.05)),k); fr=(3,k) if k>.5 else fr; L=mx(L,(.10,-.23,.26),k)
    cnt=win(t,26.6,28.75); L=mx(L,(.05,-.235,.24),cnt); R=mx(R,(-.035+.02*sin(t*13),-.255,.285+.018*abs(sin(t*13))),cnt); hp+=.24*cnt; fr=(1,1) if cnt>.5 else fr; fl=(1+int((t-26.6)*2.4)%4,1) if cnt>.5 else None
    k=win(t,28.8,31.95); R=mx(R,(-.27,-.16,.53+.025*(J(28.9)+J(30.4)+J(30.9))),k); k2=win(t,29.2,31.95); L=mx(L,(.27,-.16,.53+.025*(J(29.25)+J(30.6)+J(31.1))),k2); fr=(3,1) if k>.5 and t>28.8 else fr; fl=(4,1) if k2>.5 else fl
    k=win(t,33.3,34.45); sh_=sin(t*30)*.012; R=mx(R,(-.10,-.235,.24+.05*es),k); L=mx(L,(.27,-.20,.26+.05*es),k)
    k=win(t,34.45,35.5); R=mx(R,(-.28,-.22,.42+.07*es),k); L=mx(L,(.28,-.22,.42+.07*es),k)
    up_=K(t,(35.5,0),(35.85,1,'o'),(37.05,1),(37.3,0,'i'))                                             # holds the coat up, slams it down
    if 35.4<t<37.45: R=mx(R,wd(-.10,-.12,.62+.16*up_),win(t,35.4,37.2)); L=mx(L,wd(-.10,.14,.62+.16*up_),win(t,35.4,37.2)); lf=rf=(.85,.1,.7)
    th=K(t,(41.05,0),(41.4,1),(41.62,2,'i'),(42.0,2.),(42.4,3)); kk=win(t,41.0,42.05,.15,.3)
    if kk>0: h=K(th,(0,(-.10,-.02,.66)),(1,(-.42,-.12,1.10)),(2,(-.06,-.06,1.02)),(3,(-.17,-.10,.62))); R=mx(R,wd(h[0],h[1]-.09,h[2]),kk); L=mx(L,wd(h[0],h[1]+.11,h[2]),kk); lf=rf=(.85 if t<41.6 else .1,.2,.7)
    done=sm(t,42.75,42.95); crs=0
    hy=lag(lambda q:K(q,(0,0),(8.1,0),(8.4,.0)),t) if 0 else .06*sin(t*1.7); hp+=.05*sin(t*5)*es+.10*(c=='C' and 9<t<9.6); hr=.06*sin(t*1.3)+.08*J(16.3,.8)-.10*shock
    if c=='A': hy+=.12*win(t,0,99)
    if t>42.8: hy=lp(hy,-.85,done)
    blk=(1.2,3.4,5.2,8.9,11.1,13.3,15.6,18.2,19.4,24.0,27.2,28.4,29.9,34.42,38.2,40.98,42.9)
    think=win(t,23.3,24.1)+cnt; sm_=1 if t<33.2 else 0
    S.pose(x=xs,y=0,yaw=ys,bob=.012*J(4.4)+.02*J(16.25)+.03*J(24.1)+.025*J(33.27)+.02*J(34.5)+.03*J(41.4)+.005*sin(t*2.2),lean=.05+.05*es*nice+.13*win(t,33.3,38.4)*max(.4,es)+.16*win(t,41.45,42.3)-.10*win(t,41.05,41.4)-.08*shock+.06*shk,side=.02*sin(t*1.9),twist=.0,hy=hy,hp=hp,hr=hr,L=L,R=R,Lf=lf,Rf=rf,Rp=(-.35,.25,-1) if fr else (-.6,.5,-.7),Lp=(.35,.25,-1) if fl else (.6,.5,-.7),
        up=bl(t,blk,lp(lp(.76,.95,shock),.60,ang)),lo=lp(lp(.55,.2,shock),.40,ang),pu=lp(lp(1.05,.62,shock),.76,ang),look=(.12*sin(t*2.7)*think,-.55*cl(hp*4)*(1-ang)+.55*win(t,23.35,24.0)),
        brow=(lp(lp(.75,1.25,shock),lp(-.35,.3,done),ang),lp(lp(.05,.12,shock)+.18*win(t,8.0,14)+.16*think,lp(-.42,-.08,done),ang)),m=(lp(lp(.054,.034,shock),.046+.016*es,ang),lp(.08+.55*es,.05+1.0*es,ang) if not shock>.5 else .62,lp(lp(.95,.15,min(1,think+.6*win(t,8,14))),lp(-.6,.8,done),ang)),mk=dict(tz=.36),sweat=t if 26.4<t<32.4 or 10<t<14 else 0)
    if fr: fing(S.hand[1],fr[0])
    if fl: fing(S.hand[0],fl[0],fl[0]==4)
    S.hl.rotation_euler=(.4*hp,.03*sin(t*1.9)+.12*win(t,41.4,41.9),.04*sin(t*2.1))
    # ------------------------------ customer H : faces -x
    if t>2.2:
        q=K(t,(2.35,0),(3.75,1,'o')); kH=1.10; x,y=lp(2.1,.50,q),lp(-.60,0,q); v=win(t,2.3,3.5); g1,g2=gait(q*1.7*12.5,v,1.05); yh=rad(-72)+{'A':rad(14),'B':0,'C':0}[c]; wh_=lambda a,b,d:L2(x,y,yh,kH,(a,b,d))
        fold=1-win(t,2.0,4.5,.01,.5); L=mx((.235,-.03,.02),(.035,-.205,.075),fold); R=mx((-.235,-.03,.02),(-.045,-.212,.065),fold); lf=rf=(.45,.1,.7); hpH=.04; hyH=.05*sin(t*1.4+1); lk=(0,-.05); hrH=.04*sin(t*1.1)
        k=1-sm(t,4.35,4.7); L=mx(L,L2(x,y,yh,kH,mx((x-.16,y-.16,.93),(.10,-.06,.93),sm(t,3.6,4.1))),k); lf=(lp(.45,.85,k),.1,.7)
        L=mx(L,wh_(hs[0]+.05,hs[1],hs[2]),0); R=mx(R,wh_(hs[0]+.05,hs[1]+.0,hs[2]),shk)
        k=win(t,14.95,15.8); L=mx(L,(.16,-.29,.22+.03*eh),k)
        k=win(t,20.15,21.5); L=mx(L,(.10,-.31,.13+.05*eh),k); lf=(lp(lf[0],.1,k),.3,.7); kp=k
        fp=win(t,23.35,24.75,.2,.3); R=mx(R,(-.035,-.262,.555),fp); rf=(lp(.45,.12,fp),.35,.5); hpH+=.24*fp
        k=win(t,32.1,33.4); L=mx(L,(.27,-.23,.30+.04*eh),k); R=mx(R,(-.27,-.23,.30+.04*eh),k); lf=rf if k<.3 else (.08,.4,.6); rf=(lp(rf[0],.08,k),.4,.6)
        k=win(t,37.2,38.6); L=mx(L,(.16,-.29,.24+.03*eh),k)
        k=win(t,39.1,40.6); L=mx(L,(.18,-.29,.34+.04*eh),k); fH=(1,1) if k>.5 else None
        cat_=sm(t,41.70,41.82); sho=win(t,41.45,43.6,.15); fz=.03*sin(t*15); R=mx(R,(-.36,-.12,.36+fz),sho); L=mx(L,(.36,-.12,.36-fz),sho); lf=rf=(lp(lf[0],.05,sho),.6,.6) if sho>0 else rf
        lau=win(t,30.4,32.05); rev=win(t,32.1,33.4); tz=win(t,39.0,40.95); conf=win(t,15.9,20.0)*.6+win(t,21.9,23.4)+win(t,8,14,.01)*.5
        H.pose(x=x,y=y,yaw=yh,k=kH,bob=.012*abs(sin(q*21))*v+.010*lau*sin(t*19)+.02*J(32.12)+.03*J(41.72),lean=.03+.04*eh-.12*cat_*(1-sm(t,42.0,42.6)),side=.02*sin(t*1.6),hy=hyH+.0,hp=hpH+.04*sin(t*5.5)*eh+.03*lau,hr=hrH+.10*conf+.12*tz,L=L,R=R,Lf=lf,Rf=rf,fL=g1,fR=g2,
            up=bl(t,(3.1,6.9,14.4,17.0,20.05,22.7,25.4,31.1,33.1,39.0,40.8),lp(lp(.72,.90,.7*conf),.42,.8*lau+.35*tz)) if fp<.5 else .10,lo=lp(.48,.85,.8*lau+.4*tz),pu=lp(1.,.85,conf),look=lk,brow=(.45+.5*conf+.45*rev-.3*fp+.3*tz,.04+.14*conf-.10*fp),
            m=(.052+.010*lau,.06+.62*eh+.35*lau*(1-eh),lp(lp(.85,.0,min(1,conf)),-.3,fp)),mk=dict(tz=.36))
        if fH: fing(H.hand[0],1)
        if kp>.5: fing(H.hand[0],1)
    # ------------------------------ the coat
    j=G.J; b=G.jb; b.scale=(1,1,1); flat=(-.02,.02,.605); FL=(rad(-90),0,rad(90)); show(*vis,*(['hg'] if 10.3<t<12.0 else []))
    lie=lambda: (setattr(j,'location',flat),setattr(j,'rotation_euler',FL))
    if t<2.35: hide(j) if 0 else None; j.location=(9,9,0)
    elif t<4.5: hw=MB(H)@V(H.hand[0]['o'].location); hS=MB(S)@V(S.hand[1]['o'].location); k=sm(t,4.2,4.5); j.location=V(hw).lerp(V(hS),k)+V((0,0,-.03)); j.rotation_euler=(.10*sin(t*8)*(1-sm(t,3.7,4.1)),.06*sin(t*7),rad(-70)*(1-k)+rad(20)*k)
    elif t<5.6: hS=MB(S)@V(S.hand[1]['o'].location); k=sm(t,4.95,5.4); j.location=(V(hS)+V((0,0,-.03))).lerp(V((-.02,.32,.62)),k); j.rotation_euler=mx((.08*sin(t*9),0,rad(20)),(rad(-90),0,rad(0)),k)
    elif t<35.5 or 37.32<t<41.05: j.location=(-.02,.30,.625); j.rotation_euler=(rad(-90),0,rad(0)); b.scale=(1,.62,1); b.rotation_euler=(0,0,.05*sin(t*6)*win(t,9.8,14.6))
    elif t<37.4: j.location=mx((-.02,.30,.625),(-.02,.03,.86),up_); j.rotation_euler=mx((rad(-90),0,0),(.05*sin(t*20)*up_,0,rad(80)),up_); b.scale=(1,lp(.62,1,up_),1); b.location=(0,0,0)
    else:
        hS=(MB(S)@V(S.hand[1]['o'].location)+MB(S)@V(S.hand[0]['o'].location))/2; hd=MB(H)@Matrix.Translation(H.N.location)@V((0,-.03,.42)); k=cl((t-41.58)/.17); a=sm(t,41.05,41.2); p0=V((-.02,.30,.625)).lerp(V(hS)+V((0,0,-.03)),a); pf=V(hd)+V((-.10,0,.10))
        q=p0.lerp(pf,k); q.z+=.12*sin(k*pi); j.location=q; j.rotation_euler=(lp(lp(rad(-90),.5,a),lp(.5,.08,k),k),lp(0,2*pi,k)*0+.05*sin(t*20)*win(t,41.75,42.4),lp(lp(0,rad(80),a),rad(80),k)); b.scale=(1,1,1)
    if t>=41.745:
        u=t-41.745; w=exp(-u*4)*cos(u*17); hide(G.jb); G.D.matrix_world=MB(H)@Matrix.Translation(H.N.location)@H.N.rotation_euler.to_matrix().to_4x4()@Matrix.Translation((0,-.006,.185+.03*max(0,w)))@Euler((.10*w,.09*sin(u*9)*exp(-u*.9),.12*sin(u*7))).to_matrix().to_4x4()@Matrix.Diagonal((1.05+.10*w,1.05+.10*w,1.17-.10*w,1))
    else: hide(G.jb,False)
    G.hg.location=MB(S)@V(S.hand[1]['o'].location)+V((0,-.02,-.05)); G.hg.rotation_euler=(.2,.3,rad(70))
    # ------------------------------ cameras
    a0=[a for a,q in CUT if a<=t+1e-3][-1]; u=t-a0; kick=.012*sum(exp(-(t-a)*9)*sin((t-a)*60) for a in(33.27,34.5,37.3,41.75) if t>a)
    if c=='A': camera((lp(.10,.02,u/5),lp(-3.35,-3.05,u/5),1.12),(0,.1,.86),28,4,t,.7,foc=(0,-.1,.9))
    elif c=='B':
        z=K(t,(19.8,0),(26,1),(30,.35),(32.05,.45),(32.4,1.1,'o'),(33.2,1.2),(39,.5),(41,1.1)); camera(V((-1.50,-1.0,1.17)).lerp(V((-1.28,-.90,1.17)),z),(.42,-.02,.90),lp(32,34,cl(z)),3.2,t,.7,foc=(.40,-.1,1.1))
    else:
        pl=smr(t,41.28,41.80); z=K(t,(8,0),(15,.7),(26,.2),(30,.8),(33.2,.2),(33.6,1.0,'o'),(38,1.2),(40.9,.2),(41.5,.1),(42.3,.1),(43.4,.9)); camera(V((1.50,-1.12,1.17)).lerp(V((1.30,-1.02,1.13)),z).lerp(V((.18,-3.30,1.14)),pl),V((-.40,-.02,.86)).lerp(V((.07,0,.88)),pl)+V((0,kick,kick*.6)),lp(lp(31,33,cl(z)),29.5,pl),3.2,t,.7,roll=kick*.6,foc=(-.42,-.1,1.0))
    G.fr.location=(1.4,-1.5,1.3) if c=='C' and t<41.5 else (0,-3.1,1.2) if t>41.5 else (-1.3,-1.5,1.4) if c=='B' else (0,-3.1,1.2); G.fr.rotation_euler=(V((-.5 if c=='C' else .5 if c=='B' else 0,0,.95))-G.fr.location).to_track_quat('-Z','Y').to_euler()
