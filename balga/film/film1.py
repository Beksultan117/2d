# Shots 1-15: the world of weapons, the sister, the hero's turn, the hammer
from fx import *
def spear(e=1.6): return blade(None,3.8,kind='spear',m=mat('#fff3b0',r=.15,metal=.4,em=e,emc='#ffd23a'),g=GOLDL())
def key(p,e,c,sz,t): return light('AREA',p,e,c,sz,t)
def s_fly():
    O=hall(seed=3,weapons=300); P=damir('dam_gasp'); key((-1.8,-2.2,2.6),90,'#ffd9b0',1.2,(0,0,1.1)); key((1.7,1.5,2.4),120,'#7fa0ff',.8,(0,0,1.3)); beam((0,1.0,9),(0,0,0),.5,1.5,'#ffe2a0',.35)
    H=blade(None,3.6,kind='sword',m=mat('#8fb8ff',r=.15,metal=.6,em=.3,emc='#4f8bff'),g=GOLD()); S=blade(None,3.2,kind='axe',m=mat('#b46bff',r=.2,metal=.5,em=.3,emc='#a040ff'),g=GOLD())
    def f(u,T):
        turn(O,T,.30); crowd(O,T); k=smr(u,.1,2.6); P.pose((0,0,.004*sin(T*3)),0,head=(lp(24,16,k),lp(-14,6,k),0),R=(-4,10,0,18),L=(6,10,0,16),RL=(3,4,2),LL=(-3,4,3)); cloth(P,T,.10,(.2,.3,0)); P.face('dam_bl' if 2.2<u<2.32 else 'dam_gasp')
        put(H,(lp(.5,-1.6,u/1.1),lp(-1.2,-3.4,u/1.1),lp(5.0,5.6,u/1.1)),(sin(u*2.2),.5,cos(u*2.2)),u*2,ST*1.2); put(S,(lp(-1.4,1.3,(u-.5)/1.3),lp(.6,-2.6,(u-.5)/1.3),lp(4.0,3.5,(u-.5)/1.3)),(cos(u*2.4),.4,sin(u*2.4)),u*1.5,ST*1.1)
        q=K(u,(0,(1.7,-3.2,5.7)),(1.2,(.9,-3.9,4.0)),(2.7,(.25,-3.0,.72),'o')); g=K(u,(0,(-.6,6,5.6)),(1.2,(-.1,3,3.9)),(2.7,(0,0,1.62),'o')); camera(q,g,K(u,(0,18),(2.7,23)),5,T,.6,K(u,(0,-.16),(1.6,.07),(2.7,0)),(0,0,1.4) if u>1.5 else (0,3,4.5))
    return f
def s_gift():
    O=hall(seed=5,weapons=220); P=apke('apk',(.7,.9)); key((-1.8,-2.2,2.4),95,'#ffd9c0',1.2,(0,0,1.2)); key((1.8,1.2,2.6),170,'#8f9aff',.8,(0,0,1.4)); beam((0,.3,9),(-.35,0,0),.3,1.1,'#ffe98a',.5); S=spear(2.4); g=(-.52,-.16,1.90); Z=Sparks(g,150,'#ffe27a',(1,4),(-1,4),3,g=4,e=13); W=Ring(g,'#ffe27a',1.8,.5,(pi/2,0,0),9); L=light('POINT',(-.5,-.6,2.0),0,'#ffe27a',.2)
    c=.80; bo=glow('#fff6c0',13); B=[]
    for i in range(7): o0=set(bpy.data.objects); R=R_(i); bolt(g,(g[0]+R.uniform(-1.1,1.1),R.uniform(-.2,.6),g[2]+R.uniform(-.9,1.0)),bo,.007,30+i,.14,9,1); B.append([o for o in bpy.data.objects if o not in o0])
    def f(u,T):
        turn(O,T,.2); crowd(O,T,.03+.05*sm(u,c,c+.2),8); d=u-c; r=K(u,(0,(150,24,0,30)),(c,(158,24,0,6),'o'),(c+.09,(146,26,0,34),'o'),(c+.4,(162,22,0,4))); P.pose((0,0,0),0,lean=K(u,(0,-6),(c+.09,3,'o'),(c+.4,-3)),twist=-10,head=(K(u,(0,24),(c,20),(c+.35,2)),K(u,(0,8),(c+.35,-4)),0),R=r,L=(-10,20,0,30),RL=(4,8,4),LL=(-6,10,6),hipz=K(u,(c,0),(c+.09,-.12,'o'),(c+.4,0))); cloth(P,T,.14,(.2,.3+.9*exp(-4*max(0,d))*(d>0),0))
        P.face('apk_g' if u<c+.1 else 'apk'); bpy.context.view_layer.update(); h=P.A['R'][2].matrix_world@V((0,-.1,-.35)); z=K(u,(0,5.6),(c,0,'i')); put(S,h+V((0,0,z)),(-.10,-.05,1),u*5*(d<0),ST*1.12); Z(d); W(d); L.data.energy=260*exp(-6*d) if d>0 else 0
        for i,b in enumerate(B): [setattr(o,'hide_render',not(0<d<.5 and int(u*24)%4==i%4 and i/8<1-d)) for o in b]
        camera(V((K(u,(0,.7),(1.45,.25)),K(u,(0,-3.3),(c,-3.2),(c+.1,-2.75,'o'),(1.45,-2.6)),.55))+shake(u,c,.05),(-.12,0,K(u,(0,1.75),(1.45,1.55))),25,4,T,.5,K(u,(0,.06),(1.45,-.03)),(0,-.2,1.5))
    return f
def sadaq():
    """the archer: short plum hair, green and gold, bow of starlight"""
    sk=mat('#c98a66',r=.5); g1=rough('#1f5a3a','#2f7a4e',5,.7,bump=.3); br=rough('#5a3a22','#7a5230',4,.6); cr=rough('#efe2c4','#fff4dc',6,.8); g=GOLD(); P=Blok('ats_d',sk,g1,cr,rough('#3a3050','#4c4068',5,.8),br,glove=br,sole=mat('#201820')); T=P.tor
    for m in(-1,1): pl(T,(.10,.10,1.9),g,(m*.24,-.54,1.02),r=.03); pl(T,(.6,.10,.6),br,(m*.62,-.54,1.35),r=.06)
    pl(T,(2.1,1.14,.22),br,(0,0,.12)); pl(T,(.4,.14,.3),g,(0,-.57,.12)); pl(T,(.24,1.12,2.3),br,(0,0,1.05),(0,rad(42),0)); cyl(T,.30,.26,1.6,br,(.55,.78,1.5),(0,rad(-24),0),14,.04)
    for i in range(5): cyl(T,.03,.03,.9,glow('#ffe8a0',3),(.10+i*.12,.72+.05*(i%2),2.5),(0,rad(-24),0),6,0); 
    torus(T,.62,.15,rough('#b8862a','#d8a83a',6,.8),(0,0,2.06),scl=(1.15,1,.8)); P.cape=cape(T,.8,1.2,2.4,rough('#2a6a4a','#3f8a60',4,.85),(-.5,.8),1.9,.62,seed=6)
    def ar(A,m): a,e,h,up,fo=A; pl(a,(1.06,1.08,.40),g1,(0,0,.10),r=.1); pl(a,(1.09,1.11,.07),g,(0,0,-.08),r=.02); pl(e,(.96,1.0,.5),br,(0,0,-.34),r=.06); pl(e,(1.0,1.04,.07),g,(0,0,-.10),r=.02)
    arms(P,ar); H=P.head; hm=hairmat('#b0407a','#ffb0d8','#4a1030'); R=random.Random(12); scalp(H,hm,1.05,-.35,.42); K_=Locks(hm); K_.fan(range(64,300,16),[76,44,10,-26],[1.08,1.18,1.24,1.22],.25,.12,daz=-8,jit=7,rng=R)
    for az,e1,w,d in((-54,-4,.20,-8),(-36,10,.22,-12),(-16,16,.22,-10),(4,10,.21,-14),(22,18,.20,10),(40,6,.21,12),(56,-6,.19,8)): K_.add([sph(az*.4,84,1.08),sph(az*.75,62,1.17),sph(az,40,1.20),sph(az+d,e1,1.10)],w,.12)
    K_.make(H); torus(H,.80,.05,g,(0,0,.42),(rad(6),0,0),(1.04,.98,1)); ico(H,.13,mat('#8fffd0',r=.1,em=1.5),1,(0,-.84,.46)); return P
def nightsky(): 
    sky(['#ff9a7a','#8a3a9a','#2a1a6a','#0a0a30'],1.3,[('#c04a9a',1.5,.52,.86),('#2a7ab8',2.1,.55,.85)],.9,-.08,.55); cl_=mat('#8a6ac0',r=.95,em=.25,emc='#ff8ab0'); 
    for i,(x,y,z,s) in enumerate(((-12,24,-2,4.0),(12,26,-1.6,4.2),(0,22,-4,4),(-6,16,-3.6,2.6),(7,15,-3.8,2.6),(-20,36,3,4),(20,38,5,4))): cloud((x,y,z),s,i+1,cl_)
    st=rough('#4a3a6a','#6a5490',2,.85,0,.5)
    for i,(x,y,z,s) in enumerate(((0,.3,-1.0,1.5),(1.2,.9,-1.3,1.3),(-1.3,.8,-1.4,1.3),(.3,1.9,-1.2,1.5))): ico(None,1,st,3,(x,y,z),scl=(s,s,.98),amp=.10,freq=2,seed=i)
def s_draw():
    nightsky(); P=sadaq(); key((-1.6,-2.2,2.2),110,'#ffd0b0',1,(0,0,1.2)); key((1.8,1.0,2.8),220,'#ff7ab8',.8,(0,0,1.3)); key((-2,1.4,2.0),130,'#5aa8ff',.8,(0,0,1.2)); BW=blade(None,kind='bow',g=mat('#ffe8b0',r=.2,metal=.6,em=.7,emc='#ffd23a')); BW.children[1].hide_render=True; gl=glow('#fff2b0',11); st=[tube(None,[(0,0,0),(0,0,1)],.007,glow('#bff4ff',5),res=1,bev=1) for _ in(0,1)]; AR=empty(None); cyl(AR,.014,.014,.85,gl,(0,0,.42),seg=8,bev=0); lathe(AR,[(.05,-.02),(.045,.02),(.001,.16)],gl,10,8,(0,0,.85)); GL=light('POINT',(0,0,0),0,'#ffe8a0',.05); Z=Sparks((0,0,0),70,'#fff0b0',(.5,2.5),(-1,2),4,g=0,life=.5); rel=1.12; B=Bits(60,glow('#fff0c0',9),1); R=np.random.default_rng(1); b0=R.normal(size=(60,3)); b0/=np.linalg.norm(b0,axis=1)[:,None]
    ad=V((.74,-.22,.60)).normalized()
    def f(u,T):
        dr=sm(u,.05,.95); k=0 if u>rel else dr; rec=exp(-6*max(0,u-rel))*(u>rel)
        P.pose((0,0,-.03),16,lean=-8-4*rec,twist=-10,head=(8,14,0),RL=(-4,16,6),LL=(10,18,10),hipz=-.08); P.face('ats_d' if u<rel+.12 else 'ats'); cloth(P,T,.14,(-.3,.5,0)); bpy.context.view_layer.update(); sh=P.tor.matrix_world@V((0,-.3,1.85)); bow=sh+ad*(.60+.05*rec); reach(P,'L',bow,(.3,.3,-1)); nock=bow-ad*(.12+.50*k); reach(P,'R',nock if u<rel else bow-ad*.78,(-1,.5,-.1))
        q=ad.to_track_quat('X','Z'); BW.rotation_mode='QUATERNION'; BW.location=bow+ad*.14; BW.rotation_quaternion=q@Quaternion((0,0,1),pi); BW.scale=(ST*1.05*(1+.25*k),ST*1.05,ST*1.05*(1-.08*k)); bpy.context.view_layer.update(); E_=[BW.matrix_world@V((.2,0,s_*1.7)) for s_ in(-1,1)]; sp=nock if u<rel else (E_[0]+E_[1])/2+ad*.05*sin(u*150)*rec
        for o,e in zip(st,E_): setpts(o,[sp,e])
        fl=max(0,u-rel); put(AR,nock+ad*fl*30,ad,0,1); GL.location=nock+ad*(.9+fl*20); GL.data.energy=lp(2,26,k)*(1 if u<rel else exp(-9*fl)*4); w=1-(T*1.7+np.arange(60)*.618)%1.0; B.set(np.array(nock+ad*.85)+b0*w[:,None]*.75,.011*k*(1-w)); Z.p=np.array(bow+ad*.3); Z(u-rel)
        camera((K(u,(0,-.30),(1.1,.0),(1.35,.10)),K(u,(0,-2.5),(1.1,-1.95)),K(u,(0,.62),(1.1,.95))),(.20,-.1,K(u,(0,1.38),(1.35,1.50))),27,2.8,T,.6,.05,(.1,-.3,1.5))
    return f
def star5(r,m,p=None):
    vs=[(0,-.32*r,0),(0,.32*r,0)]+[((r if i%2==0 else r*.45)*sin(i*pi/5),0,(r if i%2==0 else r*.45)*cos(i*pi/5)) for i in range(10)]; return obj(pymesh(vs,[(0,2+i,2+(i+1)%10) for i in range(10)]+[(1,2+(i+1)%10,2+i) for i in range(10)],m,False),p)
def s_star():
    nightsky(); P=sadaq(); P.pose((-.10,0,-.03),180,lean=-12,head=(26,0,0),R=(20,40,0,30),L=(120,24,0,6),RL=(-4,12,4),LL=(8,14,8)); key((1.8,1.5,2.8),240,'#ff9ab8',.8,(-.3,0,1.3)); key((-2,-1.6,2.4),70,'#7fb0ff',1,(-.3,0,1.2)); BW=blade(None,kind='bow',g=mat('#ffe8b0',r=.2,metal=.6,em=.7,emc='#ffd23a')); bpy.context.view_layer.update(); put(BW,P.A['L'][2].matrix_world@V((0,0,-.35)),(0,.35,.9),pi/2,ST*1.05)
    S0=V((1.1,14,8.0)); hit=.40; S=empty(None,S0); star5(1.9,mat('#ffe27a',r=.3,em=1.8,emc='#ffc030'),S); H=puff(S0,5.2,'#ffcf6a',.55,1.3); A=empty(None); cyl(A,.05,.05,2.2,glow('#fff2b0',14),(0,0,-1.1),seg=8,bev=0); a0=V((-.2,.6,1.9)); Z=Sparks(S0,260,'#ffe08a',(3,16),(-8,14),2,size=(.03,.09),life=1.3,g=5,e=14); W=Ring(S0,'#fff0c0',6,.6,(pi/2,0,0),12); fr=[star5(.62,mat('#ffd34a',r=.3,em=2.2,emc='#ffb020')) for _ in range(9)]; R=R_(4); fv=[(V((R.uniform(-5,5),R.uniform(-6,1),R.uniform(1,7))),R.uniform(3,9)) for _ in fr]; tr=[tube(None,[(0,0,0),(0,0,.1),(0,0,.2)],.05,glow('#ffc860',7),[1,.5,.02],res=1,bev=1) for _ in fr]; L=light('POINT',S0-V((0,2,0)),0,'#ffd890',1)
    def f(u,T):
        d=u-hit; cloth(P,T,.14,(-.3,.5,0)); S.rotation_euler=(0,u*1.5,.25*sin(T*3)); hide(S,d>0); H.hide_render=d>.0; put(A,a0.lerp(S0,cl(u/hit)),S0-a0,0,1); hide(A,d>0); Z(d); W(d); L.data.energy=26000*exp(-2.2*d) if d>0 else 500
        for o,t_,(v,w) in zip(fr,tr,fv):
            q=S0+v*max(0,d)*.9-V((0,0,1))*4.5*max(0,d)**2; o.location=q; o.rotation_euler=(d*w,d*w*.7,d*2); o.hide_render=t_.hide_render=d<0
            if d>0: b=[S0+v*max(0,d-x)*.9-V((0,0,1))*4.5*max(0,d-x)**2 for x in(0,.12,.26)]; setpts(t_,b,[1,.5,.02])
        camera(V((.25,-3.0,.72))+shake(u,hit,.05),K(u,(0,(.2,3,2.4)),(hit,(.45,5,4.0),'o'),(1.25,(.40,5,3.35))),22,8,T,.6,K(u,(0,-.05),(1.25,.05)),(-.3,1.5,1.4))
    return f
def run(P,ph,loc,rz,lean=26,k=1):
    s=sin(ph); c=cos(ph); P.pose(loc,rz,lean=lean,twist=14*s,head=(lean*.9,-6*s,0),R=(-58*s*k,14,0,62),L=(58*s*k,14,0,62),RL=(20+58*s,3,18+58*max(0,-c)*1.2),LL=(20-58*s,3,18+58*max(0,c)*1.2),hipz=-.18+.16*abs(c))
def blades2(): 
    m=mat('#dff8ff',r=.1,metal=.6,em=1.5,emc='#2ff0ff'); return [blade(None,3.6,.17,m=m,g=mat('#101018',r=.3),kind='saber') for _ in(0,1)]
def grip2(P,S):
    bpy.context.view_layer.update()
    for n,s,k in(('R',S[0],.25),('L',S[1],-.1)): h=P.A[n][2].matrix_world; put(s,h@V((0,-.1,-.4)),h.to_3x3()@V((0,-1,k)),0,ST*.95)
def comet(c='#fff0c0'):
    C=empty(None); ico(C,.055,glow('#ffffff',14),2); 
    for i in range(5): a=i/5*6.28; tube(C,[(0,0,0),(cos(a)*.05,1.2,sin(a)*.05),(cos(a)*.12,3.0,sin(a)*.12)],.022-.002*i,glow(c,6),[1.4,.7,.02],res=3,bev=1)
    return C
def rain(R,rig):
    V_=[];F_=[]
    for i in range(520): x,y,z=R.uniform(-3.4,3.4),R.uniform(-2.8,12),R.uniform(0,6); L=R.uniform(.12,.42); w=.0035; b=len(V_); V_+=[(x-w,y,z),(x+w,y,z),(x+w+.05*L,y,z+L),(x-w+.05*L,y,z+L)]; F_.append((b,b+1,b+2,b+3))
    o=obj(pymesh(V_,F_,glow('#a8c8ff',1.3),False),rig); o.visible_shadow=False; return o
def neonrig(R):
    rig=empty(None); rain(R,rig); [light(k_,p,e,c,s,None,rig).__setattr__('rotation_euler',(V(t)-V(p)).to_track_quat('-Z','Y').to_euler()) for k_,p,e,c,s,t in(('AREA',(-2.4,-1.6,2.2),120,'#ff4fc0',1.0,(0,0,1)),('AREA',(2.4,-1.2,2.2),120,'#3fe0ff',1.0,(0,0,1)),('AREA',(0,2.6,3.6),260,'#c89aff',1.6,(0,0,1)),('AREA',(.2,-3.0,2.4),50,'#ffe0f0',1.0,(0,0,1.2)))]
    for i in range(26): x=R.uniform(-.75,.65); z=R.uniform(.15,1.6); y=R.uniform(.5,1.2); L=R.uniform(1.4,5); o=rbox(rig,(.012,L,.012),0,glow(R.choice(['#ff2fb0','#2ff0ff','#ff8ad8']),6),(x,y+L/2,z))
    return rig
def s_neon():
    R=city(); rig=neonrig(R); P=kol(); S=blades2(); C=comet()
    def f(u,T):
        y=34-u*11; rig.location=(0,y,0); run(P,u*15+.6,(-.10,y,0),4); cloth(P,T,.20,(.4,1.4,.9),9); grip2(P,S); C.location=(K(u,(0,1.05),(1.45,1.25)),y+K(u,(0,-1.4),(1.45,1.9),'io'),1.05+.08*sin(u*9))
        camera((K(u,(0,.75),(1.45,-.25)),y-3.5,K(u,(0,.30),(1.45,.50))),(.12,y+.2,1.10),K(u,(0,21),(1.45,24)),3,T,.8,K(u,(0,-.09),(1.45,.05)),(0,y,1.0))
    return f
def s_dash():
    R=city(); P=kol(); S=blades2(); C=comet('#ffd890'); key((-2.2,.2,2.4),150,'#ff4fc0',1,(-.2,1.35,1)); key((2.0,.2,2.2),130,'#3fe0ff',1,(-.2,1.35,1)); key((.2,3.4,3.0),220,'#c89aff',1.4,(-.2,1.35,1)); key((.2,-1.6,2),40,'#ffe0f0',1,(-.2,1.35,1)); ln=[rbox(None,(.02,6,.02),0,glow(c,8),(0,0,0)) for c in('#ff2fb0','#2ff0ff','#ff8ad8','#2ff0ff','#ff2fb0')]; q_=[(-.2,.5),(.15,.9),(-.1,1.25),(.25,.3),(0,1.5)]; Z=Sparks((-.35,2.4,.05),90,'#8ff4ff',(1,5),(0,3),3); 
    def f(u,T):
        k=E((u-.05)/.55,'o'); y=lp(24,1.35,k); on=u<.42
        if on: run(P,u*24,(-.18,y,0),0,34)
        else: q=sm(u,.42,.56); P.pose((-.18,y,0),K(u,(.42,0),(.56,-22),(1.1,-14)),lean=lp(34,14,q),twist=lp(0,10,q),head=(10,K(u,(.5,0),(.66,24),(1.0,30)),K(u,(.6,0),(.8,6))),R=(-40,40,0,40),L=(50,30,0,80),RL=(66,10,60),LL=(-34,16,10),hipz=-.62)
        cloth(P,T,.16,(.2,1.8*(1-k)+.3,.9*(1-k)),9); grip2(P,S); C.location=(K(u,(0,.9),(1.1,.62)),lp(26,4.2,u/1.1),1.25); Z.p=np.array((-.2,1.2,.05)); Z(u-.40)
        for o,(x,z) in zip(ln,q_): o.location=(-.18+x,y+3.4,z); o.scale=(1,1-k*.96,1); o.hide_render=u>.62
        camera(V((.30,-2.1,.42))+shake(u,.42,.05),(.02,3,K(u,(0,1.2),(.5,1.02))),23,3.5,T,.6,K(u,(0,.07),(.42,-.06),(1.1,-.02)),(0,1.35,1))
    return f
def s_bolt():
    O=mount(); hide(O['cut']); hide(O['beam']); [hide(b) for b in O['bolts']]; 
    for sd in(-1,1): O['half'][sd].rotation_euler=(0,sd*-.045,0); O['half'][sd].location=(-sd*.95,46,-3)
    for o,sd in O['rocks']: o.hide_render=True
    P=apke('apk',(-.9,.9)); S=spear(1.6); L=light('POINT',(0,0,2.4),18,'#ffe27a',.15); key((-2.2,-2.4,1.8),70,'#ffd0dc',1.2,(0,0,1.3)); bo=O['bo']; B=[]
    for i in range(6): o0=set(bpy.data.objects); E_=empty(None); bolt((0,0,0),(R_(i).uniform(-.5,.5),R_(i+9).uniform(-.2,.3),R_(i+5).uniform(-.5,.5)),bo,.005,20+i,.13,8,1); B.append([o for o in bpy.data.objects if o not in o0]); [setattr(o,'parent',E_) for o in B[-1] if o!=E_]
    def f(u,T):
        a=K(u,(0,(30,34,0,70)),(.7,(38,36,0,64)),(1.35,(150,24,0,10),'back')); P.pose((.10,0,0),-14,lean=K(u,(0,2),(1.35,-5)),twist=K(u,(0,8),(1.35,-6)),head=(K(u,(0,-6),(1.2,4)),K(u,(0,-12),(1.3,8)),2*sin(T*2)),R=a,L=(-14,24,0,44),RL=(-4,8,4),LL=(8,8,8)); cloth(P,T,.18,(-.3,.4,.2),6); P.face('apk_bl' if .5<u<.62 else 'apk'); bpy.context.view_layer.update(); h=P.A['R'][2].matrix_world@V((0,-.1,-.35)); k=sm(u,.7,1.3); d=V((lp(-.75,-.30,k),lp(-.35,-.05,k),lp(.62,1,k))); d.normalize(); put(S,h,d,u*(1-k)*9,ST*1.1); tip=h+d*1.2; L.location=tip+V((0,-.3,0)); L.data.energy=14+22*(int(T*24)%3==0)+30*k
        for i,b in enumerate(B): b[0].location=tip-d*.25; [setattr(o,'hide_render',int(T*12)%6!=i) for o in b[1:]]
        camera((K(u,(0,.75),(2.4,-.55)),K(u,(0,-1.75),(2.4,-2.55)),K(u,(0,1.42),(2.4,1.0))),(K(u,(0,.05),(2.4,-.08)),0,K(u,(0,1.42),(2.4,1.62))),K(u,(0,27),(2.4,25)),3.2,T,.6,.03,(0,-.2,1.5))
    return f
def s_split():
    O=mount(); hit=1.02; c=(0,42,18); P=apke('apk',(-.9,1.0)); S=spear(2.2); key((-2.2,-2.4,1.8),60,'#ffd0dc',1.2,(0,0,1.3)); D=Dust((0,41,8),18,'#fff0e8',.55,.95,3,(5,10),(8,22),(0,6),life=1.6); Z=Sparks((0,40,14),240,'#fff0a0',(6,30),(-10,22),2,size=(.06,.2),life=1.4,g=9,e=15); W=Ring((0,40,14),'#fff6d0',20,.6,(pi/2,0,0),10); L=light('POINT',(0,34,16),0,'#fff0b0',2); LL_=light('AREA',(0,3,3.5),0,'#fff0b0',2,(0,0,1)); big=[]
    for i in range(3): o0=set(bpy.data.objects); bolt((R_(i).uniform(-6,6),42,46),(0,43,-1),O['bo'],.26,50+i,.05,18,5); big.append([o for o in bpy.data.objects if o not in o0])
    pos=[o.location.copy() for o,_ in O['rocks']]; R=R_(5); vel=[V((sd*R.uniform(2,9),R.uniform(-12,-3),R.uniform(1,10))) for _,sd in O['rocks']]
    def f(u,T):
        d=u-hit; op=E(d/.45,'bk') if d>0 else 0
        for sd in(-1,1): k=1-op; O['half'][sd].rotation_euler=(0,sd*-.045*k+sd*.02*op,0); O['half'][sd].location=(-sd*.95*k+sd*.7*op,46,-3)
        for q in(O['cut'],O['beam']): q.hide_render=d<0
        O['cut'].scale=(cl(op*1.2),1,1)
        for i,b in enumerate(big+[O['bolts']]): [setattr(o,'hide_render',not(0<=d<.42 and (int(d*24)%3==i%3)) if i<3 else not(d>.42 and int(T*14)%3==0)) for o in b]
        for (o,_),p,v in zip(O['rocks'],pos,vel): o.hide_render=d<0; o.location=p+v*max(0,d)-V((0,0,3.5))*max(0,d)**2; o.rotation_euler=(d*2,d*3,0)
        D(d); Z(d); W(d); L.data.energy=90000*exp(-3*d) if d>0 else 0; LL_.data.energy=420*exp(-3*d) if d>0 else 0
        r=K(u,(0,(176,22,0,28)),(.55,(196,24,0,46)),(.80,(96,10,0,0),'i'),(1.1,(82,10,0,4))); P.pose((.14,0,0),158,lean=K(u,(0,-6),(.55,-13),(.82,16,'i'),(1.4,10)),twist=K(u,(0,-8),(.55,-24),(.82,18,'i')),head=(K(u,(0,8),(.82,-6)),0,0),R=r,L=(20,40,0,20),RL=(-18,8,14),LL=(20,8,16),hipz=-.10); cloth(P,T,.2,(-.3,.4+1.2*exp(-3*max(0,d-.12))*(d>.12),.2),7); bpy.context.view_layer.update(); h=P.A['R'][2].matrix_world@V((0,-.1,-.35)); k=sm(u,.5,.82); dr=V((lp(.10,-.10,k),lp(.25,1,k),lp(1,.12,k))).normalized(); put(S,h,dr,0,ST*1.1)
        camera(V((K(u,(0,-.75),(2.3,-.35)),K(u,(0,-3.7),(hit,-3.9),(2.3,-4.5)),K(u,(0,.62),(2.3,.95))))+shake(u,hit,.09,4),(.02,5,K(u,(0,2.5),(hit,2.75),(2.3,2.9))),K(u,(0,24),(hit,25),(2.3,22.5)),9,T,.7,K(u,(0,-.03),(2.3,.03)),(.3,2,1.3))
    return f
def s_turn():
    O=hall(seed=5,weapons=160); P=damir('dam'); key((-1.9,-2.4,2.6),110,'#ffd9b0',1.2,(0,0,1.3)); key((1.6,1.6,2.4),150,'#7fa0ff',.8,(0,0,1.3))
    def f(u,T):
        turn(O,T); crowd(O,T,.02,4); P.pose((0,0,0),6,lean=K(u,(0,-2),(.7,2)),head=(K(u,(0,-10),(.6,6),(1.4,12)),K(u,(0,10),(.8,-8)),3*sin(T*1.7)),R=(K(u,(0,-4),(.9,28)),9,0,K(u,(0,16),(.9,70))),L=(K(u,(0,4),(.9,26)),9,0,K(u,(0,18),(.9,72))),RL=(4,4,2),LL=(-3,4,3),hipz=.02*sin(T*3)); cloth(P,T,.07); P.face('dam_bl' if .42<u<.54 or 1.05<u<1.13 else 'dam_sad')
        camera((K(u,(0,-.55),(1.4,-.15)),K(u,(0,-2.6),(1.4,-1.95)),K(u,(0,1.0),(1.4,1.22))),(.02,0,K(u,(0,1.24),(1.4,1.40))),29,2.4,T,.5,.0,(0,-.25,1.45))
    return f
def s_ring():
    O=hall(seed=3,weapons=300); P=damir('dam'); key((-1.8,-2.2,2.6),70,'#9fb4ff',1.2,(0,0,1.1)); beam((0,1.0,9),(0,0,0),.5,1.5,'#ffe2a0',.38); key((0,3.0,3.5),160,'#ffd9a0',1.4,(0,0,1.3))
    def f(u,T):
        turn(O,T,.42+.0*u); crowd(O,T); sw=sin(T*1.6); P.pose((0,0,0),180,lean=-3,head=(K(u,(0,14),(1.4,30)),K(u,(0,-14),(1.3,14),(2.4,-16),(3.5,8)),2*sw),R=(-6,14+3*sw,0,14),L=(6,12+3*sw,0,10),RL=(5,4,2),LL=(-5,4,4)); cloth(P,T,.13,(.25,.25,.1))
        camera(K(u,(0,(1.05,-3.3,.34)),(3.6,(-.75,-4.1,.55))),K(u,(0,(-.02,1.6,2.55)),(3.6,(0,1.6,3.55))),K(u,(0,20),(3.6,16.5)),6,T,.6,K(u,(0,.06),(3.6,-.05)),(0,0,1.2))
    return f
def s_dread():
    O=hall(seed=5,weapons=140); P=damir('dam_sad'); k1=key((-1.9,-2.4,2.6),110,'#ffd9b0',1.2,(0,0,1.3)); k2=key((1.6,1.6,2.4),150,'#7fa0ff',.8,(0,0,1.3)); k3=key((.1,-.9,3.4),0,'#ff5a1e',.7,(0,-.1,1.4)); B=Bits(40,glow('#ff9a3c',9),1); R=np.random.default_rng(2); b=R.uniform(-1,1,(40,3))
    def f(u,T):
        k=sm(u,.55,1.55); turn(O,T); crowd(O,T,.0); k3.data.energy=85*k*(.85+.15*sin(T*23)); k1.data.energy=110*(1-.75*k); j=.012*k*sin(T*70); P.pose((j,0,0),2,lean=K(u,(0,3),(1.6,-7)),head=(K(u,(0,-2),(.55,-2),(1.0,16,'back')),K(u,(0,0),(1,5)),2),R=(30,10,0,95),L=(30,10,0,95)); cloth(P,T,.06,(0,.3*k,0)); P.face('dam_bl' if u<.45 else 'dam_sad' if u<.80 else 'dam_gasp')
        q=np.stack([b[:,0]*.9,b[:,1]*.5-.3,1.2+((b[:,2]*.5+.5-u*.7)%1)*1.3-.2],-1); B.set(q,.008*k); camera(V((K(u,(0,.18),(1.7,.05)),K(u,(0,-1.45),(1.7,-1.05)),K(u,(0,1.36),(1.7,1.28))))+shake(u,1.35,.03,1),(0,0,K(u,(0,1.42),(1.7,1.50))),32,1.8,T,.5,K(u,(0,0),(1.7,.05)),(0,-.26,1.45))
    return f
def fallen(seed=7,w=170,cr=5): 
    """the hall after the hammer fell"""
    O=hall(seed=seed,weapons=w,hole=((0,2,3.4),2.2)); return O
def crater(c,st):
    rubble(c,60,.75,2.3,st,3,(.07,.26)); cracks(c,13,2.7,glow('#ff8a2a',7),2,.028)
    return [rbox(None,(.75,.55,.16),.03,st,(c[0]+.95*cos(a),c[1]+.80*sin(a),.10),(0,-.55,a),seg=1) for a in [i/9*2*pi+.2 for i in range(9)]]
def s_fall():
    O=fallen(); st=rough('#2a2456','#4a4288',2,.55); H=hammer(crack=5); c=(-.42,-.45); hit=.50; o0=set(bpy.data.objects); crater(c,st); C=[o for o in bpy.data.objects if o not in o0]; P=damir('dam_gasp'); B=Boom((c[0],c[1],.05),hit,st,150,3,'#b9a4e0','#ff9a3c',R=4.5,power=1.15,nd=24,life=1.8,da=.34); key((2.4,-2.4,2.6),110,'#ffe0bf',1.2,(1.0,.3,1.2)); G=light('POINT',(c[0],c[1]-.9,.45),0,'#ff7a22',.3); beam((-.1,.4,9),(-.4,-.3,0),.35,1.5,'#ffd08a',.5); T_=Trail(lambda u:(V((-.75,-.32,z:=max(.4,14*(1-(cl(u/hit))**1.6)+.4))),V((.05,-.32,z))),span=.22,e=5)
    def f(u,T):
        d=u-hit; turn(O,T); crowd(O,T,.02+.10*exp(-3*max(0,d))*(d>0),9); on=d>=0; [setattr(o,'hide_render',not on) for o in C]; z=lp(13,0,cl(u/hit)**1.6) if d<0 else 0; b=.10*exp(-7*d)*abs(sin(d*22)) if d>0 else 0
        put(H,(-.07,-.30,3.02+z+b),V((-.16+.03*exp(-4*max(0,d))*sin(d*30),-.10,-1)),.25,ST*1.42); B(u); T_(u); T_.o.hide_render=d>.12; G.data.energy=(45+200*exp(-4*d)) if d>0 else 0
        w=K(u,(0,(.55,.15,0)),(hit,(.55,.15,0)),(hit+.38,(1.10,.28,0),'o')); jz=.55*sin(pi*cl(d/.38)) if d>0 else 0; P.pose((w[0],w[1],jz),K(u,(0,-10),(hit+.4,-30)),lean=K(u,(0,-6),(hit,-10),(hit+.15,-34,'o'),(hit+.6,-4,'back')),head=(K(u,(0,26),(hit,26),(hit+.7,4)),K(u,(0,-8),(hit+.6,10)),0),R=K(u,(0,(80,30,0,40)),(hit+.12,(140,50,0,20),'o'),(hit+.8,(62,26,0,70))),L=K(u,(0,(80,30,0,40)),(hit+.12,(130,60,0,20),'o'),(hit+.8,(48,34,0,62))),RL=K(u,(0,(4,6,4)),(hit+.15,(60,8,50),'o'),(hit+.5,(-10,6,6))),LL=K(u,(0,(-4,6,4)),(hit+.15,(40,14,60),'o'),(hit+.5,(16,6,14))),hipz=K(u,(hit+.36,0),(hit+.48,-.3,'o'),(hit+.8,0))); cloth(P,T,.12,(.3+1.2*exp(-3*max(0,d))*on,.3,0),7); P.face('dam_bl' if hit+.02<u<hit+.2 or 1.9<u<2.02 else 'dam_gasp')
        camera(V((.55,K(u,(0,-6.0),(hit,-5.6),(2.5,-4.85)),K(u,(0,.62),(2.5,.72))))+shake(u,hit,.17,4.2),(.24,0,K(u,(0,1.95),(hit,1.55,'o'),(2.5,1.45))),24.5,4,T,.6,K(u,(0,.04),(2.5,-.03)),(.4,-.2,1.2))
    return f
def s_tug():
    O=fallen(); st=rough('#2a2456','#4a4288',2,.55); H=hammer(crack=4); c=(.55,.15); crater(c,st); P=damir('dam_grit'); key((-2.0,-2.4,2.6),110,'#ffe0bf',1.2,(0,.0,1.1)); key((1.8,1.8,2.6),150,'#7fa0ff',.8,(0,0,1.2)); light('POINT',(c[0],c[1]-.8,.4),40,'#ff7a22',.3); slip=1.02
    def f(u,T):
        j=(1 if u<slip else 0)*.012*sin(T*62); turn(O,T); crowd(O,T,.07,11); s=max(0,u-slip); up=.035*abs(sin(u*9))*(u<slip); d=V((-.72,-.10,.62)).normalized(); o=V((c[0],c[1],.33+up))-d*(-5.35*ST*1.2); put(H,V((c[0],c[1],.40+up))+d*5.35*ST*1.2,-d,.2,ST*1.2)
        ha=V((c[0],c[1],.40+up))+d*4.6*ST*1.2; x=ha.x-.42; P.pose((x-.22*E(s/.3,'o')+j,-.02,.0),82,lean=K(u,(0,-14),(slip,-24),(slip+.14,-52,'o')),head=(K(u,(0,-8),(slip,10),(slip+.2,-16)),K(u,(0,-46),(slip,-52)),0),R=(80,20,0,20),L=(80,20,0,20),RL=(28,10,20),LL=(10,12,30),hipz=K(u,(0,-.22),(slip,-.35),(slip+.2,-.9,'i'))); cloth(P,T,.08)
        if u<slip: reach(P,'R',ha+d*.06,(-.6,.4,-.8)); reach(P,'L',ha-d*.16,(.9,.2,-.6))
        P.face('dam_grit' if u<slip else 'dam_gasp'); camera(V((K(u,(0,-.05),(1.5,-.45)),K(u,(0,-4.7),(1.5,-4.5)),.70))+shake(u,slip+.18,.05),(-.58,0,K(u,(0,1.12),(1.5,1.02))),22,4,T,.5,K(u,(0,-.03),(1.5,.04)),(-.4,-.2,1.0))
    return f
def s_three():
    O=fallen(w=150); P=damir('dam_grit'); H=hammer(crack=4); key((-2.0,-2.4,2.6),120,'#ffe0bf',1.2,(0,.0,1.1)); key((1.8,1.8,2.8),200,'#7fa0ff',.8,(0,0,1.4)); seg=[];on=[]
    for i in range(3):
        for m,L in((glow('#5a4a8a',.8+i*.01),seg),(glow('#ff9a3c',9+i*.1),on)): a=[-pi/2+.10+(i+k/16*.93)*2*pi/3 for k in range(17)]; L.append(tube(None,[(1.72*cos(-q),1.0,1.35+1.72*sin(-q)) for q in a],.055,m,res=1,bev=2))
    TT=(.42,1.15,1.80); Z=Sparks((0,-.6,.05),60,'#ffb04a',(1,4),(0,3),2)
    def a(u):
        k=K(u,(0,0),(.35,.04),(1.80,.62,'io'),(2.05,1,'i')); az=lp(150,8,k**1.3); el=K(k,(0,(-38,)),(.5,(62,)),(1,(-34,)))[0]; return V((lp(-.14,.02,k),lp(-.06,-.36,k),K(k,(0,1.05),(.5,1.42),(1,.98)))),dirp(az,el)
    def f(u,T):
        turn(O,T,.05); crowd(O,T,.0); j=.010*sin(T*60)*(u<1.9); A,d=a(u); k=cl(u/2); P.pose((j,0,0),14,lean=K(u,(0,8),(1.6,-13),(2.05,20,'i')),twist=K(u,(0,-26),(1.7,-6),(2.05,14,'i')),head=(K(u,(0,-6),(1.6,8),(2.05,-10)),K(u,(0,12),(2,0)),0),RL=(18,12,18),LL=(-18,14,16),hipz=-.22); hd,_=hold(P,H,A,d,.4,ST*1.0); cloth(P,T,.08); P.face('dam_grit')
        for i in range(3): on[i].hide_render=u<TT[i]; seg[i].hide_render=u>=TT[i]
        camera(V((K(u,(0,.65),(2.2,-.35)),K(u,(0,-4.5),(2.2,-4.1)),.62))+shake(u,2.05,.06),(0,.2,1.32),24,5,T,.5,K(u,(0,.04),(2.2,-.03)),(0,-.2,1.2))
    return f
def s_blades():
    O=fallen(w=120); P=damir('dam_gasp'); H=hammer(crack=3); put(H,(.75,.55,1.75),(.10,.05,-1),.2,ST*1.0); k1=key((-1.8,-2.4,2.6),120,'#ffe0bf',1.2,(0,.0,1.1)); k2=key((1.8,1.6,2.8),180,'#7fa0ff',.8,(0,0,1.4)); rd=key((0,-1.6,3.0),0,'#ff2a3a',1.2,(0,0,1.3)); W=[('sword',3.6),('spear',3.2),('saber',3.6),('sword',4.2),('spear',3.4),('saber',3.4),('sword',3.6)]; M=[mat('#aebfd4',r=.2,metal=.8,em=.10,emc='#ff3a4a')]; B=[blade(None,L,kind=k,m=M[0],g=GOLD()) for k,L in W]; go=1.62; ln=[L*(1 if k!='spear' else .55)+(1.5 if k=='spear' else 0) for k,L in W]; az=[-74,-50,54,82,112,-116,176]; el=[14,38,30,8,26,22,44]
    def f(u,T):
        t=u-go; turn(O,T,.03); crowd(O,T,0); P.pose((0,0,0),K(u,(0,-6),(3,4)),lean=K(u,(0,0),(go,-3),(go+.10,-8,'o')),head=(K(u,(0,0),(go+.1,10,'o')),K(u,(0,-16),(.7,16),(1.3,-6),(go,0)),0),R=K(u,(0,(16,16,0,40)),(go,(30,16,0,60)),(go+.1,(66,34,0,100),'o')),L=K(u,(0,(16,16,0,40)),(go,(30,16,0,60)),(go+.1,(66,34,0,100),'o')),RL=(4,6,4),LL=(-3,6,4),hipz=K(u,(go,0),(go+.1,-.1,'o'))); cloth(P,T,.06)
        for i,b in enumerate(B): a=az[i]+18*(1-cl(u/go))*(1 if i%2 else -1); d=dirp(a,el[i]); r=K(u,(0,3.2),(.55+.07*i,1.15,'o'),(go-.06,1.32),(go+.06,.33,'i')) ; tg=V((0,-.02,1.14)); tip=tg+d*(r+.012*sin(T*50+i)*(u>go+.06)*exp(-5*max(0,t))); s=ST*1.05; put(b,tip+d*ln[i]*s,-d,i*.7,s); hide(b,u<.03*i)
        q=sm(u,2.25,2.6); rd.data.energy=30*sm(t,0,.1)+90*q; k1.data.energy=120*(1-.8*q); k2.data.energy=180*(1-.6*q); P.face('dam' if u<.5 else 'dam_sad' if u<go else 'dam_cutbl' if 0 else 'dam_gasp')
        camera(V((K(u,(0,-.9),(3,.75)),K(u,(0,-3.7),(go,-3.4),(go+.1,-2.7,'o'),(3,-2.3)),K(u,(0,1.55),(3,1.15))))+shake(u,go+.05,.05),(0,0,K(u,(0,1.15),(3,1.30))),27,4,T,.4,K(u,(0,-.05),(3,.06)),(0,-.25,1.35))
    return f
