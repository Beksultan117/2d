from rbx import *
R_=random.Random
def star(e,rot=0): pass
# ------------------------------------------------ the hall of stars
def hall(crowd=True,weapons=300,seed=3,hole=None,ring=(3.2,6.6)):
    R=R_(seed); O=dict(crowd=[],rings=[empty(None,(0,2.0,0)) for _ in range(3)],orb=[],pil=[]); sky(['#120a2e','#1c1050','#0d1a4a','#070a22'],1.0,[('#7a2fd0',1.6,.50,.80),('#1590b8',2.1,.54,.84),('#e05aa8',2.6,.60,.90)],1.05,-.2,.9)
    fl=rough('#171533','#262052',1.2,.13,.0,.0); mar=rough('#cfd0ee','#eceaff',1.6,.35,.0,.1); g=GOLD(); cy=glow('#4fe0ff',4); li=glow('#ffd98a',4)
    cyl(None,9.5,9.5,.4,fl,(0,2,-.2),seg=72); cyl(None,9.9,9.9,.3,g,(0,2,-.32),seg=72)
    for r,m,w in((1.35,cy,.018),(1.55,g,.03),(3.0,g,.03),(3.12,cy,.012),(5.2,g,.035),(5.4,cy,.014)): torus(None,r,w,m,(0,0,.004),scl=(1,1,.4),n=110,k=6)
    for i in range(24): a=i/24*2*pi; r0,r1=(1.6,2.95) if i%2 else (3.2,5.15); rbox(None,(r1-r0,.03 if i%6 else .07,.012),.003,g if i%3 else cy,((r0+r1)/2*cos(a),(r0+r1)/2*sin(a),.004),(0,0,a))
    for i in range(12): a=i/12*2*pi+.13; ico(None,.07,li,1,(2.25*cos(a),2.25*sin(a),.02),scl=(1,1,.3))
    # crystal pillars joined by a ring
    for i in range(12):
        a=i/12*2*pi+pi/12; x,y=8.4*cos(a),2+8.4*sin(a)
        if y<-4.5: continue
        cyl(None,.62,.50,8.4,mar,(x,y,4.2),(0,0,a),6,.05); cyl(None,.86,.78,.6,g,(x,y,.3),(0,0,a),6,.06); cyl(None,.60,.92,.7,g,(x,y,8.5),(0,0,a),6,.06)
        for k in range(6):
            b=a+k*pi/3; rbox(None,(.05,.05,7.2),.01,cy if k%2 else li,(x+.50*cos(b)*.98,y+.50*sin(b)*.98,4.3))
        ico(None,.5,mat('#b9a8ff',r=.08,em=1.6,emc='#8a6bff'),1,(x,y,9.5),scl=(.7,.7,1.4))
        for z,c in((5.6,'#4a1f8f'),): rbox(None,(.95,.05,3.4),.02,rough(c,'#5e2db0',4,.8),(x*.93,2+(y-2)*.93,z),(0,0,a+pi/2)); obj(pymesh([(-.475,0,0),(.475,0,0),(0,0,-.6)],[(0,1,2)],rough(c,'#5e2db0',4,.8),False),None,(x*.93,2+(y-2)*.93,3.9),(0,0,a+pi/2)); torus(None,.27,.035,g,(x*.92,2+(y-2)*.92,5.7),(pi/2,0,a+pi/2)); ico(None,.14,li,1,(x*.92,2+(y-2)*.92,5.7),scl=(1,1,1.6))
    torus(None,8.4,.22,g,(0,2,8.9),n=90)
    # great astrolabe with a small sun
    A=empty(None,(0,13,6.2)); O['A']=A; O['sun']=ico(A,1.05,glow('#fff0c0',7),3); 
    for r,w,rx,ry in((2.0,.10,1.2,.3),(2.9,.13,1.45,-.5),(3.9,.16,1.62,.35),(5.0,.10,1.35,.1)):
        t=torus(A,r,w,g,(0,0,0),(rx,ry,0),n=80); O['orb'].append(t); 
        for i in range(8): a=i/8*2*pi; ico(t,.17,li if i%2 else cy,1,(r*cos(a),r*sin(a),0))
    O['halo']=puff((0,14,6.2),9,'#ffb765',.55,1.0)
    if crowd:
        cols=[('#5b2a86','#2a1d5c'),('#1b5e7a','#173a5c'),('#a8742a','#5a3a1c'),('#8a2f5a','#43203c'),('#cfcfe4','#5a5a84')]; skins=['#f0b48c','#c98a66','#8a5a40','#f6c6a4']; hs=[('#2a1a18','#6a4a3a','#120a0a'),('#d8b05a','#fff0b0','#8a6a2a'),('#5a2a1a','#a86a40','#2a100a'),('#c9d4e6','#ffffff','#7a86a0')]; ms=[]
        for i in range(8):
            c=cols[i%5]; P=Blok(['dam','ats','apk','dam_gasp'][i%4],mat(skins[i%4],r=.5),rough(*c,5,.7),rough(c[1],c[0],5,.7),mat('#1c1830'),mat('#120f1e')); h=hs[i%4]; hm=hairmat(*h); scalp(P.head,hm,1.06,-.3,.30); K=Locks(hm); K.fan(range(-60,300,24),[80,50,16 if i%2 else 30,-20 if i%2 else 14],[1.08,1.16,1.18,1.14],.27,.11,jit=6,rng=R)
            K2=Locks(hm); [K2.add([sph(az*.6,80,1.08),sph(az,50,1.18),sph(az+6,20,1.12)],.22,.1) for az in range(-50,60,20)]; K2.make(P.head,0); rbox(P.tor,(2.06,1.1,.2),.04,GOLD(),(0,0,.1)); rbox(P.tor,(.3,.1,1.9),.03,GOLD(),(0,-.52,1.0)); P.pose(R=(R.uniform(-8,30),8,0,R.uniform(0,60)),L=(R.uniform(-8,30),8,0,R.uniform(0,60))); ms.append(bake(P.root))
        for sd in(-1,1):
            for row in range(3):
                rbox(None,(1.0,11,.42*(row+1)),.03,rough('#2a2456','#3a3270',2,.4),(sd*(4.7+row*.95),3.6,.21*(row+1))); rbox(None,(.05,11,.05),.01,g,(sd*(4.22+row*.95),3.6,.42*(row+1)))
                for i in range(12): O['crowd'].append(obj(R.choice(ms),None,(sd*(4.75+row*.95),-1.2+i*.88+R.uniform(-.1,.1),.42*(row+1)),(0,0,sd*pi/2*-1+ (0 if sd<0 else 0)+R.uniform(-.3,.3)),ST*R.uniform(.95,1.05)))
    # a thousand weapons circling above
    K=[('sword',3.4),('saber',3.2),('spear',3.2),('axe',3.0),('dagger',3.0),('bow',1),('shield',1),('scythe',3.0),('staff',3.0),('sword',4.4)]; M=[bake(blade(None,L,kind=k,m=[STEEL(),mat('#d6b36a',r=.25,metal=1),mat('#8fb8ff',r=.15,metal=.6,em=.25,emc='#4f8bff'),mat('#b46bff',r=.2,metal=.5,em=.3,emc='#a040ff')][i%4],g=[GOLD(),STEEL()][i%2])) for i,(k,L) in enumerate(K*2)]
    for i in range(weapons):
        q=i%3; a=i/weapons*2*pi*7+R.uniform(-.12,.12); r=[3.6,5.3,7.0][q]+R.uniform(-.45,.45); z=[4.7,6.4,8.4][q]+R.uniform(-.7,.7)+[.5,-.7,.6][q]*sin(a+q)
        p=V((r*cos(a),2.0+r*sin(a),z))
        if hole and (p-V(hole[0])).length<hole[1]: continue
        t=V((R.uniform(-.38,.38),R.uniform(-.3,.3),-1)); o=obj(R.choice(M),O['rings'][q],p-V((0,2.0,0)),scl=ST*R.uniform(.95,1.45)); o.rotation_mode='QUATERNION'; o.rotation_quaternion=t.to_track_quat('Z','Y')@Quaternion((0,0,1),R.uniform(-.7,.7))
    for q,(r,z,c) in enumerate(((3.6,4.7,'#8a6bff'),(5.3,6.4,'#4fc8ff'),(7.0,8.4,'#ff9ad8'))): torus(None,r,.012,glow(c,2.2),(0,2.0,z),([.5,-.7,.6][q]/r,0,0),n=120,k=5)
    B=Bits(170,glow('#ffe6a8',6),1); B.set([(R.uniform(-5,5),R.uniform(-3,9),R.uniform(.2,7)) for _ in range(170)],[R.uniform(.006,.02) for _ in range(170)])
    light('AREA',(0,9,8),1500,'#ffc27a',3.5,(0,0,1)); light('AREA',(-6,-2,7),700,'#8f7bff',3,(0,1,1)); light('AREA',(6,0,6),520,'#46c8ff',3,(0,1,1)); light('AREA',(0,2,11),900,'#c0b0ff',6,(0,2,0)); return O
def rubble(c,n,r0,r1,m,seed=0,s=(.05,.24)):
    R=R_(seed)
    for i in range(n): a=R.uniform(0,6.283); r=R.uniform(r0,r1); k=R.uniform(*s)*(1.25-.5*(r-r0)/(r1-r0)); rbox(None,(k*R.uniform(.8,1.7),k*R.uniform(.7,1.3),k*R.uniform(.45,.9)),k*.08,m,(c[0]+r*cos(a),c[1]+r*sin(a),k*.25),(R.uniform(-.6,.6),R.uniform(-.6,.6),R.uniform(0,6)),seg=1)
def cracks(c,n,L,m,seed=0,w=.05):
    R=R_(seed)
    for i in range(n):
        a=i/n*2*pi+R.uniform(-.2,.2); p=V((c[0],c[1],.012)); pts=[p.copy()]; l=L*R.uniform(.6,1.2)
        for k in range(6): a+=R.uniform(-.5,.5); p=p+V((cos(a),sin(a),0))*l/6; pts.append(p.copy())
        tube(None,pts,w,m,[1,.9,.75,.6,.4,.25,.02],res=1,bev=1).scale=(1,1,.3)
# ------------------------------------------------ shots for the stills
def sA(t=0):
    "a thousand weapons above the hero"
    camera((.40,-3.7,.42),(-.02,1.6,3.35),17.5,6,foc=(0,0,1.2)); hall(ring=(3,6)); P=damir('dam'); P.pose((0,0,0),180,head=(26,0,0),R=(-6,14,0,14),L=(6,12,0,10),RL=(5,4,2),LL=(-5,4,4)); light('AREA',(-1.8,-2.2,2.6),70,'#9fb4ff',1.2,(0,0,1.1)); beam((0,1.0,9),(0,0,0),.5,1.5,'#ffe2a0',.40)
def sB(t=0):
    "hero, his turn"
    camera((-.20,-2.95,1.05),(.02,0,1.18),29,2.4,foc=(0,-.25,1.45)); hall(seed=5); P=damir('dam_sad'); P.pose((0,0,0),8,head=(10,-6,3),R=(-4,9,0,16),L=(10,8,0,30),RL=(4,4,2),LL=(-3,4,3)); light('AREA',(-1.9,-2.4,2.6),110,'#ffd9b0',1.2,(0,0,1.3)); light('AREA',(1.6,1.6,2.4),130,'#7fa0ff',.8,(0,0,1.3))
def sC(t=0):
    "the hammer falls"
    camera((.55,-5.4,.60),(.26,0,1.46),24.5,4,foc=(.4,-.2,1.2)); hall(seed=7,weapons=170,hole=((0,2,3.4),2.2)); H=hammer(crack=5); put(H,(-.62+.55,-.30,3.02),(-.16,-.10,-1),.25,ST*1.42); P=damir('dam_gasp'); P.pose((1.06,.25,0),-30,lean=-9,head=(4,8,-6),R=(62,26,0,70),L=(48,34,0,62),RL=(-10,6,6),LL=(16,6,14)); c=(-.42,-.45)
    st=rough('#2a2456','#4a4288',2,.55); rubble(c,95,.75,2.3,st,3,(.07,.30)); rubble(c,120,1.0,3.2,st,4,(.03,.09)); cracks(c,13,2.7,glow('#ff8a2a',7),2,.028)
    for i in range(9): a=i/9*2*pi+.2; rbox(None,(.75,.55,.16),.03,st,(c[0]+.95*cos(a),c[1]+.80*sin(a),.10),(0,-.55,a),seg=1)
    R=R_(5)
    for i in range(26): a=R.uniform(0,6.28); r=R.uniform(.9,3.4); puff((c[0]+r*cos(a),c[1]+1.6+r*.8*sin(a)*.8+.6,R.uniform(.05,.75)),R.uniform(.55,1.25),'#b9a4e0',.20,.55,R.uniform(0,6))
    for i in range(3): puff((c[0]+R.uniform(-1.5,1.5),-1.6,.02),R.uniform(.6,.9),'#c8b4ee',.14,.5,R.uniform(0,6))
    B=Bits(90,glow('#ff9a3c',9),1); B.set([(c[0]+R.gauss(0,1.0),c[1]+R.gauss(0,.8),abs(R.gauss(0,1.2))+.05) for _ in range(90)],[R.uniform(.005,.017) for _ in range(90)])
    light('POINT',(c[0],c[1]-.9,.35),45,'#ff7a22',.3); beam((-.1,.4,9),(-.4,-.3,0),.35,1.5,'#ffd08a',.7); light('AREA',(2.4,-2.4,2.6),110,'#ffe0bf',1.2,(1.0,.3,1.2))
def sD(t=0):
    "father shouts"
    camera((-.12,-2.15,1.40),(.0,0,1.76),24,2.8,foc=(0,-.40,1.95),roll=.03); hall(seed=9); P=ake('ake_yell'); P.pose((0,0,0),4,lean=12,head=(-2,0,0),R=(58,30,0,78),L=(20,46,0,40),RL=(8,6,4),LL=(-8,6,6)); light('AREA',(-1.8,-2.0,2.9),95,'#ffd2a6',.9,(0,-.2,1.9)); light('AREA',(1.9,.9,2.8),200,'#58c8ff',.8,(0,0,1.9)); light('AREA',(-1.9,1.0,2.6),160,'#b070ff',.8,(0,0,1.8)); light('POINT',(0,-1.2,1.0),12,'#58e6ff',.2)
def cloud(p,s,seed,m):
    R=R_(seed)
    for i in range(16): x=R.gauss(0,.8); ico(None,1,m,3,(p[0]+x*s*1.5,p[1]+R.uniform(-.5,.5)*s,p[2]+R.uniform(0,.55)*s*(1.3-min(1.2,abs(x)))),scl=s*R.uniform(.40,.72)*(1.25-min(.8,abs(x)*.5)),amp=.13,freq=2.6,seed=seed*31+i)
def ground(m,fn,x0,x1,y0,y1,nx,ny):
    vs=[(lp(x0,x1,i/nx),lp(y0,y1,j/ny),fn(lp(x0,x1,i/nx),lp(y0,y1,j/ny))) for j in range(ny+1) for i in range(nx+1)]; return obj(pymesh(vs,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],m,False))
def bolt(a,b,m,w,seed,amp=.08,n=14,fork=3):
    R=R_(seed); a,b=V(a),V(b); L=(b-a).length; P=[a.lerp(b,i/n)+(V((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-1,1)))*L*amp if 0<i<n else V((0,0,0))) for i in range(n+1)]; tube(None,P,w,m,res=1,bev=1)
    for k in range(fork): i=R.randrange(3,n-2); bolt(P[i],P[i]+(b-a)*.28+V((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-.6,.6)))*L*.25,m,w*.5,seed*7+k,amp,7,0)
def mount():
    O=dict(half={}); sky(['#ffc9a8','#ff9ec0','#6fb4ff','#2a6fe0','#1746b8'],0,None,1.0,-.03,.75); R=R_(2)
    rk=rough('#6a5a9a','#8a7ac0',.35,.85,0,.3,'#5a4a8a'); sn=rough('#ffffff','#dfe6ff',.4,.7,0,.2); gr=rough('#3f9a4a','#7cc85a',2.2,.9,0,.3); st=rough('#5a5570','#7d7896',2,.8,0,.4)
    # the mountain in two halves with light in the cut
    for sd in(-1,1):
        vs=[];fs=[];n=34;k=26;H=30
        for j in range(k+1):
            v=j/k; z=-3+v*(H+3); w=30*(1-v)**.92+.6
            for i in range(n+1): u=i/n; x=sd*(.9+1.3*v+u*w); q=V((x*.16,v*4.5,sd*3)); d=(mnoise.fractal(q,1,2,5)*3.2*(1-v*.5)*min(1,u*5)); vs.append((x+d*.35*sd,46+d*1.4+u*u*4-(1-u)*1.8,z+d*.5*(1-v)))
        for j in range(k):
            for i in range(n): a=j*(n+1)+i; fs.append((a,a+1,a+n+2,a+n+1))
        me=pymesh([(a,b-46,c+3) for a,b,c in vs],fs,rk,False); me.materials.append(sn)
        for p in me.polygons: p.material_index=1 if p.center.z>19+2.2*sin(p.center.x*.9)+1.5*sin(p.center.x*2.3) else 0
        O['half'][sd]=empty(None,(0,46,-3)); obj(me,O['half'][sd])
    O['cut']=obj(pymesh([(-1.3,47.5,-3),(1.3,47.5,-3),(2.4,47.5,27),(-2.4,47.5,27)],[(0,1,2,3)],glow('#fff2a8',5),False)); O['beam']=beam((0,45,-2),(0,45,60),1.2,2.6,'#ffe98a',1.1); O['rocks']=[]
    for i in range(26): sd=R.choice((-1,1)); z=R.uniform(8,31); k=R.uniform(.25,.95); O['rocks'].append((ico(None,k,rk,1,(sd*R.uniform(1.5,3.5+z*.14),R.uniform(39,43),z),amp=.3*k,freq=1.2/k,seed=i),sd))
    bo=glow('#fff6c0',12); n0=len(bpy.data.objects); old=set(bpy.data.objects); bolt((.2,42,34),(0,43,-1),bo,.16,4,.045,18,5); bolt((-5,40,34),(-3.4,41,12),bo,.08,9,.06,12,2); bolt((6,40,35),(4.6,41,14),bo,.08,12,.06,12,2); O['bolts']=[o for o in bpy.data.objects if o not in old]
    cl_=mat('#ffe6ea',r=.95,em=.12,emc='#ff9ab0')
    for i,(x,y,z,s) in enumerate(((-17,38,1,4.0),(17,37,.6,4.0),(-9,34,-3.0,3.2),(9,33,-3.2,3.4),(0,31,-4,3.4),(-17,50,19,3.2),(17,52,23,3.6),(-10,55,27,2.4))): cloud((x,y,z),s,i+1,cl_)
    ground(rough('#2f7a5a','#58a868',.3,.9),lambda x,y:-4.2+1.6*mnoise.noise(V((x*.12,y*.12,3))),-40,40,4,45,60,36)
    ground(gr,lambda x,y: .05*mnoise.noise(V((x*1.3,y*1.3,0)))-.02-max(0,((x*x*.8+(y+.3)**2)**.5-2.0))**1.6*.9,-4.2,4.2,-3.6,4.2,60,56)
    for i in range(24): a=R.uniform(0,6.28); r=R.uniform(1.9,3.1); k=R.uniform(.1,.34); ico(None,k,st,1,(r*cos(a)*1.1,r*sin(a)-.2,-.15-(r-2)*.4),amp=.3*k,freq=1.5/k,seed=i)
    gm=mat('#8fdc5c',r=.8); gv=[];gf=[]
    for i in range(900):
        x,y=R.uniform(-2.6,2.6),R.uniform(-2.8,2.2)
        if x*x*.8+(y+.3)**2>5 : continue
        h=R.uniform(.05,.17); a=R.uniform(0,3.14); b=len(gv); gv+=[(x-.010*cos(a),y-.010*sin(a),0),(x+.010*cos(a),y+.010*sin(a),0),(x+.35*h,y+.1*h,h)]; gf.append((b,b+1,b+2))
    obj(pymesh(gv,gf,gm,False)); 
    for i in range(34): x,y=R.uniform(-2.2,2.2),R.uniform(-2.6,1.6); ico(None,.026,glow(R.choice(['#ffd34a','#ff7ab8','#ffffff']),1.2),1,(x,y,.13),scl=(1,1,.6)); cyl(None,.004,.004,.13,gm,(x,y,.065),seg=5,bev=0)
    s=light('SUN',(0,0,5),3.4,'#fff0d8',.03,(0,0,0)); s.rotation_euler=(rad(48),0,rad(-34)); O['bo']=bo; return O
def sE(t=0):
    "sister and the split mountain"
    camera((-.55,-4.3,.62),(.02,0,1.75),23,5,foc=(0,0,1.3)); R=R_(2); O=mount(); bo=O['bo']
    P=apke('apk',(-.9,.9)); P.pose((.42,0,.0),-20,lean=-3,head=(5,10,0),R=(150,26,0,10),L=(-14,24,0,40),RL=(-8,8,4),LL=(16,8,16),hipz=-.03); bpy.context.view_layer.update(); h=P.A['R'][2].matrix_world@V((0,-.1,-.35)); S=blade(None,3.8,kind='spear',m=mat('#fff3b0',r=.15,metal=.4,em=1.6,emc='#ffd23a'),g=GOLDL()); put(S,h,(-.32,-.05,1),0,ST*1.12); tip=h+V((-.32,-.05,1)).normalized()*1.25
    for i in range(4): d=V((R.uniform(-.5,.5),R.uniform(-.3,.3),R.uniform(-.5,.9))); bolt(tip-V((0,0,.25)),tip+d*.8,bo,.006,20+i,.13,8,1)
    light('POINT',tuple(tip+V((-.1,-.3,0))),28,'#ffe27a',.15); light('AREA',(-2.5,-2.8,2),70,'#ffc0d0',1.5,(0,0,1.2))
def forest(near=True):
    bk=0; sky(['#0a2440','#0c1c4a','#0a0f2c','#050716'],.8,[('#1a6a90',1.4,.52,.85),('#6a2a9a',2,.58,.88)],.9,-.05,.7); R=R_(6); bk=rough('#1a1c34','#2c3054',1.4,.9,0,.6); gd=rough('#16283a','#1f4048',1.3,.95,0,.4)
    ground(gd,lambda x,y:.16*mnoise.noise(V((x*.6,y*.6,1)))+.05*mnoise.noise(V((x*2.3,y*2.3,1)))+max(0,abs(x)-3)*.12-.03,-14,14,-4,30,90,100)
    for i in range(46):
        x=R.choice((-1,1))*R.uniform(2.1,10); y=R.uniform(1.0,24)
        if y<4 and abs(x)<2.5: x*=1.5
        r=R.uniform(.22,.55); P=[V((x,y,-.2))]; a=V((R.uniform(-.12,.12),R.uniform(-.1,.1),1))
        for k in range(6): P.append(P[-1]+(a+V((R.uniform(-.22,.22),R.uniform(-.15,.15),0)))*2.0)
        tube(None,P,r,bk,[1.7,1.05,.9,.8,.7,.6,.5],res=5,bev=2)
        for k in range(3): b=R.randrange(2,6); d=V((R.uniform(-1,1),R.uniform(-.5,.5),R.uniform(.1,.6))); tube(None,[P[b],P[b]+d*1.0,P[b]+d*2.0+V((0,0,.3))],r*.3,bk,[1,.7,.1],res=4,bev=1)
        for k in range(4): b=R.uniform(0,6.28); tube(None,[V((x,y,.35)),V((x+cos(b)*r*1.9,y+sin(b)*r*1.9,.12)),V((x+cos(b)*r*3.6,y+sin(b)*r*3.6,-.08))],r*.35,bk,[1,.8,.2],res=4,bev=1)
    def mush(x,y,h,c,sd=0):
        cap=mat(c,r=.35,em=2.4,emc=c); stem=mat('#cfe8f0',r=.6,em=.35,emc=c); tube(None,[(x,y,-.05),(x+h*.08,y,h*.5),(x,y,h)],h*.11,stem,[1.2,.8,.9],bev=3); lathe(None,[(.001,h*.36),(h*.22,h*.30),(h*.42,h*.10),(h*.46,-h*.02),(h*.30,-h*.0),(.001,h*.05)],cap,24,22,(x,y,h*.92),(R.uniform(-.15,.15),R.uniform(-.15,.15),0)); 
        for i in range(5): a=i*1.26+sd; ball(None,h*.05,mat('#ffffff',em=1.5),(x+h*.27*cos(a),y+h*.27*sin(a),h*1.17),seg=8)
    C=['#25e0d0','#ff4fc0','#7a6bff','#35b8ff']
    for x,y,h,c in((-1.55,-1.7,.36,0),(.55,-1.75,.20,1),(.75,-1.55,.30,3),(-1.25,-1.9,.17,3),(.25,.9,.30,0),(.02,1.5,.22,1),(.5,2.1,.42,2),(2.0,.6,.62,3),(-1.75,-.75,.42,0),(-2.0,-.45,.26,1),(1.55,-1.1,.36,1),(1.8,-.85,.22,0),(-2.4,1.4,1.0,2),(2.7,1.3,1.2,0),(3.2,2.6,1.7,1),(-3.1,3.2,1.8,3),(-2.0,4.8,.9,0),(2.2,6.2,1.1,2),(-4.2,6.5,2.6,1),(4.4,7,2.8,3)): mush(x,y,h,C[c],x)
    for i in range(40): mush(R.choice((-1,1))*R.uniform(1.0,5),R.uniform(-1.4,10),R.uniform(.06,.2),R.choice(C),i)
    for i in range(16): y=R.uniform(3,20); puff((R.uniform(-6,6),y,R.uniform(.1,1.5)),R.uniform(1.8,3.6),R.choice(['#2a8ab8','#3a5ac0','#6a3ab0']),.30,.75,R.uniform(0,6))
    B=Bits(120,glow('#a8fff0',7),1); B.set([(R.uniform(-4,4),R.uniform(-2,9),R.uniform(.1,4)) for _ in range(120)],[R.uniform(.007,.02) for _ in range(120)])
    beam((2.5,12,14),(.9,6,0),.6,2.6,'#8fd8ff',.16); beam((-3,14,14),(-1.5,8,0),.5,2.0,'#8f9aff',.12)
    light('AREA',(0,-3.2,4),60,'#4a9ac0',2,(0,0,0))
def golem(loc=(1.35,4.0,-.05),rz=18,sc_=.70):
    """stone giant: body, head, arms and legs on their own joints ; .rocks = every stone"""
    G=empty(None,loc,(0,0,rad(rz)),sc_); rs=rough('#2c2f4c','#454a70',1.1,.85,0,.6,'#22243c'); ey=glow('#ff3a5a',14); mo=rough('#1f6a5a','#35a088',3,.95,0,.6); bk=rough('#1a1c34','#2c3054',1.4,.9,0,.6); G_=dict(root=G,rocks=[]); B=empty(G,(0,0,1.35)); G_['body']=B; Hd=empty(B,(0,-.1,2.0)); G_['head']=Hd
    def rk(P,o0,p,s,r=(0,0,0),m=rs): o=ico(P,1,m,2,V(p)-V(o0),scl=s,amp=.16,freq=1.5,seed=p[0]*3+p[2]); o.rotation_euler=r; [setattr(q,'use_smooth',False) for q in o.data.polygons]; G_['rocks'].append(o); return o
    b=(0,0,1.35); h=(0,-.1,3.35); rk(B,b,(0,0,2.6),(1.25,.85,1.15)); rk(B,b,(0,.05,1.35),(.85,.7,.7)); rk(Hd,h,(0,-.55,3.65),(.62,.55,.55))
    for m,n in((-1,'R'),(1,'L')):
        L=empty(G,(m*.62,0,1.15)); G_['l'+n]=L; rk(L,(m*.62,0,1.15),(m*.62,0,.6),(.48,.55,.75)); A=empty(B,V((m*1.55,-.1,3.1))-V(b)); G_['a'+n]=A; a0=(m*1.55,-.1,3.1); rk(A,a0,a0,(.75,.7,.62)); rk(A,a0,(m*1.95,-.45,2.0),(.42,.42,.8)); rk(A,a0,(m*2.0,-.8,.95),(.62,.62,.62)); rk(A,a0,(m*1.5,-.05,3.62),(.55,.5,.16),m=mo)
        e=ico(Hd,.14,ey,2,V((m*.24,-1.08,3.70))-V(h),scl=(1.25,.4,.55)); e.rotation_euler=(0,m*.35,0); T=lambda *P:[V(q)-V(h) for q in P]; tube(Hd,T((m*.4,-.5,4.0),(m*.95,-.5,4.4),(m*1.0,-.55,5.1)),.16,bk,[1,.7,.05]); tube(Hd,T((m*.8,-.5,4.3),(m*1.35,-.5,4.55)),.09,bk,[1,.1])
    tube(Hd,T((-.3,-1.06,3.35),(-.12,-1.12,3.42),(.12,-1.12,3.42),(.3,-1.06,3.35)),.03,ey)
    for i in range(7): a=i/7*6.28; tube(B,[V(q)-V(b) for q in((cos(a)*.15,-.86,2.75+sin(a)*.15),(cos(a+.3)*.42,-.90,2.75+sin(a+.3)*.42),(cos(a)*.72,-.80,2.75+sin(a)*.7))],.028,ey,[1.2,.8,.2])
    return G_
def sF(t=0):
    "exile: the monster comes, one, two"
    camera((-.45,-4.3,.62),(.10,.9,1.45),22,3.6,foc=(-.6,0,1.2)); forest(); golem()
    light('POINT',(1.3,2.8,2.2),110,'#ff4a5a',.3)
    light('AREA',(2.6,1.6,4.2),260,'#6fb8ff',1.4,(1.3,4,2))
    P=damir('dam_det',True); P.pose((-.72,0,.02),150,lean=6,twist=-18,head=(4,-18,0),RL=(26,8,28),LL=(-20,10,14),hipz=-.14)
    Hh=hammer(crack=7); a=V((-.62,.10,1.30)); d=V((-.30,-.35,.98)).normalized(); put(Hh,a-d*.42,d,.9,ST*.98); reach(P,'R',a-d*.02,(-.6,.4,-.8)); reach(P,'L',a+d*.36,(.9,.2,-.6))
    light('AREA',(-2.6,-1.8,2.6),120,'#7fd0ff',1.0,(-.7,0,1.2)); light('AREA',(1.0,1.4,2.8),190,'#4fe8ff',.8,(-.7,0,1.1)); light('POINT',tuple(a+d*1.6+V((-.1,-.3,-.35))),22,'#ff8a2a',.2)
def city():
    sky(['#3a1450','#1c1048','#0c0c2c','#05060f'],.3,[('#a02a8a',1.5,.50,.85)],.8,-.05,.6); R=R_(4)
    rd=rough('#0e0f1c','#1a1b30',1.6,.10,0,.05); rbox(None,(9,70,.2),.01,rd,(0,28,-.1)); w1=rough('#1c1d3a','#2a2a50',.7,.6); NE=['#ff2fb0','#2ff0ff','#ffb02f','#8a5bff','#3fff9a','#ff4a4a']; F=os.path.join(HERE,'..','fonts','Montserrat-Black.ttf'); W=['ТҮН','КӨЛЕҢКЕ','ШАЙ','ОЙЫН','ДҮКЕН','КИНО','НАН','24/7','ҚАЛА','ӘУЕН','КАФЕ']
    for sd in(-1,1):
        y=-2.5
        while y<52:
            d=R.uniform(3.2,5.4); h=R.uniform(7,17)+y*.12; x=sd*(3.5+R.uniform(0,.5)); rbox(None,(4,d-.15,h),.05,w1,(x+sd*2,y+d/2,h/2)); wn=[glow(c,k) for c,k in(('#ffcf8a',2.2),('#7fd8ff',1.8),('#ff9ad8',1.6),('#2a2c50',.4))]
            for a in range(int(d/.75)):
                for b in range(int((min(h,13)-2.6)/.95)):
                    if R.random()<.72: rbox(None,(.04,.46,.60),0,R.choice(wn),(x-.02*sd,y+.5+a*.75,2.9+b*.95))
            c=R.choice(NE); rbox(None,(.10,d-.5,.10),.02,glow(c,7),(x-.1*sd,y+d/2,2.35)); rbox(None,(.05,d-.8,1.6),.02,glow(R.choice(['#ffb87a','#6fd0ff','#ff8ad0']),1.5),(x-.02*sd,y+d/2,1.15)); rbox(None,(.9,d-.4,.07),.02,mat(c,r=.5),(x-.45*sd,y+d/2,2.2),(0,sd*.18,0))
            s=R.choice(W); c=R.choice(NE); z=R.uniform(3.2,5.6); L=max(1.1,len(s)*.46); g=empty(None,(x-sd*.62,y+R.uniform(.6,d-.6),z)); rbox(g,(1.05,.14,L),.05,mat('#0c0d1a',r=.4)); 
            for i,ch in enumerate(s): text(g,ch,.46,glow(c,8),(0,-.09,L/2-.30-i*.44),(pi/2,0,0),.01,0,F)
            for a in(-1,1): rbox(g,(.04,.05,L),.01,glow(c,6),(a*.52,-.07,0))
            y+=d
    for i in range(5): tube(None,[(-3.6,4+i*5,6.5+i*.4),(0,4+i*5,5.7+i*.4),(3.6,4+i*5,6.3+i*.4)],.02,mat('#0a0a14')); [ico(None,.13,glow(R.choice(NE),6),2,(x,4+i*5,6.3+i*.4-.75*(1-(x/3.6)**2)-.1)) for x in(-2.7,-1.8,-.9,0,.9,1.8,2.7)]
    ball(None,6,glow('#ffd0ee',1.6),(3.5,66,24),seg=40); puff((3.5,65,24),13,'#ff7ad0',.30,.9)
    for i in range(10): puff((R.uniform(-3,3),6+i*3.5,R.uniform(.2,2.2)),3.2,R.choice(['#a02a8a','#2a5ab0','#5a2ab0']),.18,.6,R.uniform(0,6))
    return R
def sG(t=0):
    "shadow in the neon city"
    camera((.42,-3.5,.36),(.05,.2,1.12),22,2.8,foc=(0,0,1.0),roll=-.05); R=city()
    P=kol(); P.pose((-.05,0,0),14,lean=26,head=(24,4,0),R=(-46,16,0,46),L=(62,14,0,70),RL=(58,4,62),LL=(-38,4,34),hipz=-.24); bpy.context.view_layer.update(); mb_=mat('#dff8ff',r=.1,metal=.6,em=1.5,emc='#2ff0ff')
    for n,c in(('R','#2ff0ff'),('L','#2ff0ff')): h=P.A[n][2].matrix_world; p=h@V((0,-.1,-.4)); S=blade(None,3.6,.17,m=mb_,g=mat('#101018',r=.3),kind='saber'); put(S,p,(h.to_3x3()@V((0,-1,.25 if n=='R' else -.1))),0,ST*.95)
    # afterimages of light behind the runner
    for i in range(26): x=R.uniform(-.75,.65); z=R.uniform(.15,1.6); y=R.uniform(.5,1.2); L=R.uniform(1.4,5); rbox(None,(.012,L,.012),0,glow(R.choice(['#ff2fb0','#2ff0ff','#ff8ad8']),6),(x,y+L/2,z))
    V_=[];F_=[]
    for i in range(520): x,y,z=R.uniform(-3.4,3.4),R.uniform(-2.8,12),R.uniform(0,6); L=R.uniform(.12,.42); w=.0035; b=len(V_); V_+=[(x-w,y,z),(x+w,y,z),(x+w+.05*L,y,z+L),(x-w+.05*L,y,z+L)]; F_.append((b,b+1,b+2,b+3))
    o=obj(pymesh(V_,F_,glow('#a8c8ff',1.3),False)); o.visible_shadow=False
    light('AREA',(-2.4,-1.6,2.2),120,'#ff4fc0',1.0,(0,0,1)); light('AREA',(2.4,-1.2,2.2),120,'#3fe0ff',1.0,(0,0,1)); light('AREA',(0,2.6,3.6),260,'#c89aff',1.6,(0,0,1)); light('AREA',(.2,-3.0,2.4),45,'#ffe0f0',1.0,(0,0,1.2))
S=dict(A=sA,B=sB,C=sC,D=sD,E=sE,F=sF,G=sG)
if __name__=='__main__':
    k,W,spp,th=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); t0=time.time(); S[k](); t1=time.time(); setup(W,W*16//9,spp,th,bloom=.35,exposure=.35); cd.clip_end=400; render(os.path.join(HERE,'..','test','s_%s.png'%k)); print('S',k,'build',round(t1-t0,1),'render',round(time.time()-t1,1))
