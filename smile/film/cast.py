import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','..','snow','film'))
from chars import *
B=os.path.join(HERE,'..','')
DK='#4a0d14'
def eyeset(H,surf,skin,R=.050,ex=.083,ez=.012,lash=False,iris=('#3b1e0e','#8a4b1f'),line='#2a130c'):
    out=[]
    for x in(-1,1):
        c=surf(x*ex,ez,0); e=empty(H,(c.x,c.y+.028,c.z),(rad(-2),0,rad(9*x)),(1.0,1.0,1.14)); ico(e,R,mat('#fffdf8',.12,coat=1,cr=.02),4); g=empty(e); cap(g,R*1.004,rad(33),mat(iris[0],.2,coat=1,cr=.02)); cap(g,R*1.010,rad(30),mat(iris[1],.15,coat=1,cr=.02,em=.10)); pu=empty(g); cap(pu,R*1.018,rad(17.5),mat('#070506',.08,coat=1,cr=.02))
        hl=empty(e); ico(hl,.0098,glow('#ffffff',3.4),2,(-.0165,-R*.985,.0205),(1,.35,1)); ico(hl,.0050,glow('#ffffff',1.8),2,(.0165,-R*1.0,-.0155),(1,.35,1))
        def dome(up,RR):
            n=30;k=9; vs=[(RR*sin(pi/2*i/k)*cos(j/n*2*pi),RR*sin(pi/2*i/k)*sin(j/n*2*pi),(1 if up else -1)*RR*cos(pi/2*i/k)) for i in range(k+1) for j in range(n)]; fs=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k) for j in range(n)]; return obj(pymesh(vs,fs,skin),e)
        lu=dome(True,R*1.075); lo=dome(False,R*1.030); a=[rad(q) for q in np.linspace(-82,82,11)]
        tube(lu,[(R*1.075*sin(q),-R*1.075*cos(q),0) for q in a],.0042,skin,res=4); tube(lu,[(R*1.10*sin(q),-R*1.10*cos(q),-.0022) for q in a],.0040 if lash else .0028,mat(line,.5),[.35+.75*(i/10 if x>0 else 1-i/10) for i in range(11)],res=4)
        if lash:
            for q,l in((44,.022),(60,.027),(76,.025)): q=rad(q*x); p0=V((R*1.10*sin(q),-R*1.10*cos(q),0)); d=V((sin(q)*.9,-cos(q)*.55,.72)).normalized(); tube(lu,[p0,p0+d*l*.5,p0+d*l+V((0,0,.004))],.003,mat(line,.5),[1.2,.9,.15],res=4)
        out.append((e,g,pu,hl,lu,lo))
    return out
def eyepose(E,look,pu,up,lo,lids=None):
    for i,(e,g,p,hl,lu,l2) in enumerate(E):
        g.rotation_euler=(look[1]*-.42,0,look[0]*.55); p.scale=(pu,1,pu); uu,ll=(lids[i] if lids else (up,lo)); eu=-30+100*uu; el=-14-62*ll; el=min(el,eu-2) if uu>.02 else -30
        lu.rotation_euler=(-rad(eu),0,0); l2.rotation_euler=(-rad(el),0,0); hide(hl,uu<.28)
class Phone:
    """screen faces -y, top +z"""
    def __init__(s,p,scr=None,k=1.,em=1.0):
        s.o=empty(p,scl=k); rbox(s.o,(.105,.014,.205),.012,mat('#20222c',.25,metal=.4,coat=1),seg=4); 
        rbox(s.o,(.034,.006,.034),.003,mat('#3a3d4b',.3),(-.026,.009,.075)); ico(s.o,.008,mat('#0a0a10',.1,coat=1),2,(-.026,.012,.082))
        s.scr=obj(pymesh([(-.046,-.0076,-.095),(.046,-.0076,-.095),(.046,-.0076,.095),(-.046,-.0076,.095)],[(0,1,2,3)],scr or glow('#8fd0ff',1.2),False,[(0,0),(1,0),(1,1),(0,1)]),s.o)
class Person:
    H0=.44
    def __init__(s,name,skin='#f0b48c',hairc='#1d1310',hair='crop',top=('#ff8a2b',None),pants='#2f3c63',shoe='#f4f1ea',R=.0495,lash=False,nose=1.,belly=1.,skirt=None,blush=.35,lipc='#c9705a',stache=False,glasses=False,phone=None,warm='#ee8b6c',ear='#e0866a'):
        use(name); s.name=name; s.root=empty(); s.b=empty(s.root,(0,0,s.H0)); b=s.b
        s.skin=mat(skin,.5,coat=.08,cr=.4,spots=[((-.128,-.150,-.075),.066,'#ff5d50',blush),((.128,-.150,-.075),.066,'#ff5d50',blush),((0,-.225,-.045),.034,'#ff6a56',blush*.8)],uniq=name); sk=s.sk=mat(skin,.5,uniq=name+'2'); sh=mat(top[0],.85,bump=('n_fine.png',9,'box',.25,.01),sheen=.3); s.top=sh; tr=mat(top[1] or '#ffffff',.85); pm=mat(pants,.85,bump=('n_fine.png',9,'box',.25,.01)); sm_=mat(shoe,.5)
        g=belly; s.torso=lathe(b,[(.001,-.05),(.110,-.055),(.150*g,-.04),(.160*g,.0),(.163*g,.08),(.166*sqrt(g),.18),(.168,.26),(.150,.325),(.105,.372),(.058,.395),(.052,.41)],sh,40,40,sy=.80)
        torus(b,.156*g,.014,tr,(0,0,-.030),scl=(1,.82,1)); torus(b,.060,.017,tr,(0,-.004,.392),(rad(6),0,0),(1,.95,.8)); cyl(b,.046,.050,.08,sk,(0,0,.41))
        s.skirt=None
        if skirt: s.skirt=lathe(b,[(.150*g,.03),(.185*g,-.05),(.225*g,-.16),(.245*g,-.27),(.235*g,-.275)],mat(skirt,.85),36,24,sy=.85)
        s.arm=[tube(b,[(0,0,0)]*3,.052,sh,[1.12,1.0,.92],res=8,bev=5) for _ in(0,1)]; s.sho=[ico(b,.058,sh,3) for _ in(0,1)]; s.cuf=[torus(b,.040,.013,tr,n=24,k=8) for _ in(0,1)]; s.hand=[mkhand(b,.42,sk,1),mkhand(b,.42,sk,-1)]
        s.leg=[tube(s.root,[(0,0,0)]*3,.064,pm,[1.15,1.0,.92],res=8,bev=5) for _ in(0,1)]; s.foot=[]
        for i in(0,1): f=empty(s.root); ico(f,.075,sm_,3,(0,-.035,.045),fn=lambda c:V((c.x*.88,c.y*1.45,max(-.040,c.z*.72)))); s.foot.append(f)
        s.N=empty(b,(0,0,.425)); H=s.H=empty(s.N,(0,-.006,.185)); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1); me=mesh_from(bm,s.skin)
        for v in me.vertices: v.co=lpt(v.co)
        me.update(); s.head=obj(me,H); s.surf=surf_of(s.head)
        for x in(-1,1): ico(H,.050,sk,3,(x*.224,.012,-.022),(.45,.72,1.0)); ico(H,.028,mat(ear,.6),2,(x*.239,-.004,-.022),(.35,.6,.95))
        ico(H,.026*nose,mat(skin,.45,noise=(3,warm,.35),coat=.1,uniq='n'+name),3,s.surf(0,-.045,.006),(1.12,.95,.92))
        s.eye=eyeset(H,s.surf,sk,R,lash=lash); hm=s.hm=mat(hairc,.5,coat=.2,cr=.35,bump=('hair_b.png',(1,1,1),'uv',.5,.012)); s.brow=[]
        for x in(-1,1): e=empty(H); tube(e,[(-.040*x,.006,-.004),(-.012*x,-.003,.006),(.014*x,-.002,.007),(.040*x,.008,-.003)],.0085 if lash else .0125,mat(hairc,.7),[.75,1.1,1.0,.45],res=5); s.brow.append(e)
        s.mouth=Mouth(H,s.surf,0,-.112,mat(DK,.5),mat('#ef6d78',.35,coat=.4),mat(lipc,.45),.0042 if lash else .0030)
        def capmesh(f,off,m):
            bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not f(v.co)],context='VERTS')
            for v in bm.verts: v.co=lpt(v.co,off)
            o=obj(mesh_from(bm,m),H); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=off*1.1; q.offset=-1; return o
        rnd=random.Random(5)
        if hair in('crop','curl'): capmesh(lambda d:(d.y>.12 and d.z>-.42) or d.z>.62-.12*max(0,-d.y) or (d.y>-.40 and d.z>.10+(-.10-d.y)*1.2 and abs(d.x)>.6),.016,hm)
        if hair=='crop':
            for i in range(13):
                a=-1.15+2.3*i/12; d0=V((sin(a)*.80,-cos(a)*.62,.56+.20*cos(a)+.05*sin(i*1.9))); q=[]
                for k in range(5): u=k/4; d=slerp(d0,V((sin(a)*.42+.30,.35,.95)),u*.85); q.append(lpt(d,.004+(.050+.022*sin(i*2.3))*sin(pi*min(1,u*.95+.02))*(.5+.5*cos(a))))
                tube(H,q,.031,hm,[.55,1.15,1.2,.9,.4],res=5,bev=4)
        if hair=='curl':
            n=0
            while n<120:
                d=V((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1))).normalized()
                if (d.z>.50 and d.y<=.0) or (d.y>0 and d.z>-.30) or (d.y>-.35 and d.z>.22 and abs(d.x)>.7): ico(H,rnd.uniform(.034,.050),hm,2,lpt(d,.022+.03*max(0,d.z))); n+=1
        if hair=='bun':
            capmesh(lambda d:d.y>.10 or d.z>.60+.1*max(0,-d.y) or (d.y>-.42 and d.z>.0 and abs(d.x)>.6),.012,hm); T=V((0,.42,.90)).normalized()
            for i in range(21): a=-1.75+3.5*i/20; d0=V((sin(a)*.86,-cos(a)*.70,.52+.12*cos(a)-.25*max(0,abs(a)-1.2))); tube(H,[lpt(slerp(d0,T,u),.010+.020*sin(pi*min(1,u*1.05))) for u in(0,.25,.5,.75,1)],.026,hm,[.6,1.1,1.1,.9,.5],res=4,bev=3)
            q=lpt(T,.05); ico(H,.092,hm,3,q,amp=.006,freq=16); torus(H,.062,.016,mat('#f4c23c',.4,metal=.3),lpt(T,.012),(rad(-25),0,0))
            for x in(-1,1): ico(H,.017,mat('#f4c23c',.2,metal=.9,coat=1),2,(x*.236,-.012,-.080)); 
        if hair=='bald':
            wh=mat('#fbfaf5',.9,bump=('knit_b.png',8,'box',.3,.01))
            for z,r,t in((.105,.026,6),(.135,.026,-7),(.165,.024,4)): w=sqrt(max(.01,1-(z/.225)**2)); torus(H,.212*w,r,wh,(0,0,z),(rad(t),rad(t*.8),0),(1.02,.97,.9))
            ico(H,.205,wh,4,(0,.004,.04),(1.02,.97,1)).hide_render=False
            rbox(H,(.05,.012,.016),.004,mat('#e04545',.6),(.09,-.205,.150),(0,0,rad(24))); rbox(H,(.016,.012,.05),.004,mat('#e04545',.6),(.09,-.206,.150),(0,0,rad(24)))
            for x in(-1,1):
                for j in range(5): ico(H,.030,hm,2,(x*.215,.04+.03*j,-.02+.01*j))
        if stache:
            for x in(-1,1): tube(H,[s.surf(x*.004,-.077,.010),s.surf(x*.035,-.080,.014),s.surf(x*.070,-.096,.008)],.017,hm,[1.1,1.0,.25],res=5)
        if glasses:
            for x in(-1,1): torus(H,.066,.0065,mat('#e8433f',.3,coat=1),s.surf(x*.083,.012,.024)+V((0,-.012,0)),(pi/2,0,rad(12*x)),n=32,k=8)
            tube(H,[s.surf(-.02,.02,.030),s.surf(0,.026,.032),s.surf(.02,.02,.030)],.006,mat('#e8433f',.3,coat=1))
        s.ph=Phone(b,phone); s.mic=empty(b); cyl(s.mic,.017,.021,.15,mat('#17181f',.35,coat=.5),(0,0,-.085),bev=.004); ico(s.mic,.036,mat('#a9afba',.3,metal=.9,bump=('knit_b.png',30,'box',.8,.004)),3); torus(s.mic,.030,.006,mat('#2b2d36',.4),(0,0,-.018),n=24,k=8)
        s.sweat=[ico(H,.013,mat('#bfe6ff',.05,coat=1,spec=1),2,scl=(1,.8,1.5)) for _ in range(3)]
        s.pose()
    def pose(s,x=0,y=0,z=0,yaw=0,bob=0,lean=0,side=0,twist=0,sq=1.,bx=0,by=0,hy=0,hp=0,hr=0,L=None,R=None,Lf=(.18,.3,.5),Rf=(.18,.3,.5),Lr=0,Rr=0,Lx=None,Rx=None,Lp=(.6,.5,-.7),Rp=(-.6,.5,-.7),fL=(.085,0,0,0),fR=(-.085,0,0,0),fy=(.25,-.25),up=.68,lo=.45,lids=None,look=(0,0),pu=1.,brow=(0,0),brows=None,m=(.040,0,.6),mk={},ph=None,mic=False,sweat=0,k=1.):
        s.root.location=(x,y,z); s.root.rotation_euler=(0,0,yaw); s.root.scale=(k,k,k); b=s.b; b.location=(bx,by,s.H0+bob); b.rotation_euler=(lean,side,twist); w=1/sqrt(sq); b.scale=(w,w,sq)
        s.N.rotation_euler=(hp*.4-lean*.35,hr*.4,hy*.35); s.H.rotation_euler=(hp*.6-lean*.25,hr*.6,hy*.65)
        hide(s.mic,not mic); hide(s.ph.o,ph is None)
        if mic:
            q=V((-.030+hy*.05,-.268+.03*abs(hy)-.02*hp,.462-.05*hp)); d=V((-.35,-.30,-1)).normalized(); s.mic.location=q; s.mic.rotation_mode='QUATERNION'; s.mic.rotation_quaternion=(-d).to_track_quat('Z','Y'); R=q+d*.085+V((-.035,.02,-.0)); Rf=(.85,.05,.7); Rx=(rad(80),rad(20),0); Rp=(-.9,.2,-.8)
        if ph: s.ph.o.location=ph[0]; s.ph.o.rotation_euler=ph[1]
        for i,(t,f,ro,ex,pl) in enumerate(((L,Lf,Lr,Lx,Lp),(R,Rf,Rr,Rx,Rp))):
            sg=1 if i==0 else -1; a=V((sg*.150,0,.315)); t=V(t) if t else V((sg*.235,-.03,.0)); e=ik(a,t,.165,.165,pl); setpts(s.arm[i],[a,e,t]); s.sho[i].location=a; d=(t-e).normalized(); s.cuf[i].location=t-d*.004; s.cuf[i].rotation_mode='QUATERNION'; s.cuf[i].rotation_quaternion=(-d).to_track_quat('Z','Y'); aim(s.hand[i],t+d*.010,d,ro,ex=ex); grip(s.hand[i],*f)
        Mb=Matrix.Translation(b.location)@b.rotation_euler.to_matrix().to_4x4()
        for i,f in enumerate((fL,fR)):
            sg=1 if i==0 else -1; a=Mb@V((sg*.078,0,-.02)); f=tuple(f)+(0,)*(4-len(f)); r=Euler((f[3],0,fy[i])); an=V(f[:3])+r.to_matrix()@V((0,.012,.075)); kn=ik(a,an,.19,.19,(0,-1,.12)); setpts(s.leg[i],[a,kn,an]); s.foot[i].location=f[:3]; s.foot[i].rotation_euler=r
        eyepose(s.eye,look,pu,up,lo,lids)
        for i,e in enumerate(s.brow): sg=-1 if i==0 else 1; bz,ba=(brows[i] if brows else brow); e.location=s.surf(sg*.087,.090+bz*.034,.013); e.rotation_euler=(rad(-14),sg*ba,rad(20*sg))
        kw=dict(w=m[0],o=m[1],k=m[2]); kw.update(mk); s.mouth.set(**kw)
        for i,o in enumerate(s.sweat): o.hide_render=sweat<=0; q=(sweat*1.+i*.37)%1.; o.location=s.surf((.15,-.16,.17)[i],.10-.16*q,.006)
YL='#ffc61a'
class Limbs:
    """little arms + legs for the emoji people"""
    def __init__(s,root,b,m,glove,shoe,r=.020):
        s.arm=[tube(b,[(0,0,0)]*3,r,m,res=7,bev=4) for _ in(0,1)]; s.hand=[mkhand(b,.52,glove,1),mkhand(b,.52,glove,-1)]; s.leg=[tube(root,[(0,0,0)]*3,r*1.1,m,res=7,bev=4) for _ in(0,1)]; s.foot=[]
        for i in(0,1): f=empty(root); ico(f,.075,shoe,3,(0,-.03,.045),fn=lambda c:V((c.x*.95,c.y*1.4,max(-.042,c.z*.8)))); s.foot.append(f)
    def set(s,b,A,Hp,L,R,fL,fR,Lf,Rf,Lp,Rp,Lx=None,Rx=None,al=.17,ll=.12,grow=1.):
        for i,(t,f,pl,ex) in enumerate(((L,Lf,Lp,Lx),(R,Rf,Rp,Rx))):
            sg=1 if i==0 else -1; a=V((sg*A[0],A[1],A[2])); t=V(t); t=a.lerp(t,max(.02,grow)); e=ik(a,t,al,al,pl); setpts(s.arm[i],[a,e,t]); d=(t-e); d=d.normalized() if d.length>1e-4 else V((sg,0,0)); aim(s.hand[i],t,d,ex=ex); s.hand[i]['o'].scale=(.52*max(.01,grow),)*3; grip(s.hand[i],*f); hide(s.hand[i]['o'],grow<.05); s.arm[i].hide_render=grow<.05
        M=Matrix.Translation(b.location)@b.rotation_euler.to_matrix().to_4x4()@Matrix.Diagonal((*b.scale,1))
        for i,f in enumerate((fL,fR)):
            sg=1 if i==0 else -1; a=M@V((sg*Hp[0],0,Hp[1])); f=tuple(f)+(0,)*(4-len(f)); r=Euler((f[3],0,sg*.35)); an=V(f[:3])+r.to_matrix()@V((0,.01,.07)); kn=ik(a,an,ll,ll,(sg*.35,-1,.1)); setpts(s.leg[i],[a,kn,an]); s.foot[i].location=f[:3]; s.foot[i].rotation_euler=r; hide(s.foot[i],grow<.05); s.leg[i].hide_render=grow<.05; s.foot[i].scale=(max(.05,grow),)*3
class Smile:
    def __init__(s,name='smile',tears=True):
        use(name); s.root=empty(); b=s.b=empty(s.root,(0,0,.50)); s.m=mat(YL,.32,coat=.5,cr=.15,em=.16,gradz=(-.32,.05,'#ffd83a'),spots=[((-.19,-.21,-.06),.085,'#ff7a2e',.75),((.19,-.21,-.06),.085,'#ff7a2e',.75)],uniq=name)
        s.head=ico(b,.30,s.m,5,fn=lambda c:V((c.x*1.03,c.y*.9,c.z))); s.surf=surf_of(s.head); br=mat('#3b1a08',.25,coat=1,cr=.05); s.eye=[]; s.arc=[]; s.brow=[]
        for x in(-1,1):
            e=empty(b,s.surf(x*.098,.065,-.004)); e.rotation_euler=(rad(-10),0,rad(20*x)); q=empty(e); ico(q,.040,br,3,scl=(.8,.45,1.25)); hl=ico(e,.011,glow('#ffffff',3),2,(-.010,-.018,.022),(1,.5,1)); s.eye.append((e,q,hl)); s.arc.append(tube(e,[(-.052,-.004,-.014),(-.027,-.014,.017),(0,-.018,.027),(.027,-.014,.017),(.052,-.004,-.014)],.0105,br,res=6))
            w=empty(b); tube(w,[(-.045,.004,-.004),(0,-.004,.008),(.045,.004,-.004)],.0095,br,[.6,1,.6],res=5); s.brow.append(w)
        s.mouth=Mouth(b,s.surf,0,-.085,mat('#5a1208',.5),mat('#ff6b6b',.35,coat=.4),br,.006); s.mouth.tk=.007
        s.li=Limbs(s.root,b,mat('#f0a800',.5),mat('#ffffff',.6),mat('#e8433f',.4,coat=.5)); wt=s.wt=mat('#7fd0ff',.08,coat=1,cr=.02,spec=1,em=.25)
        s.tear=[ico(b,.060,wt,3,fn=lambda c:V((c.x*(1-.5*max(0,c.z/.06)),c.y*.6,c.z*1.5))) for _ in(0,1)]; s.bits=Bits(60,wt,1); s.pose()
    def pose(s,x=0,y=0,z=0,yaw=0,k=1.,bob=0,bx=0,roll=0,pitch=0,sq=1.,tw=0,L=(.36,-.10,-.10),R=(-.36,-.10,-.10),Lf=(.3,.3,.5),Rf=(.3,.3,.5),Lp=(.4,.4,-.6),Rp=(-.4,.4,-.6),fL=(.11,0,0,0),fR=(-.11,0,0,0),shut=None,eye=1.,look=(0,0),brow=(0,0),m=(.075,0,1.),mk={},tear=0,grow=1.,spray=None,Lx=None,Rx=None):
        s.root.location=(x,y,z); s.root.rotation_euler=(0,0,yaw); s.root.scale=(k,k,k); b=s.b; b.location=(bx,0,lp(.30,.50,grow)+bob); w=1/sqrt(sq); b.scale=(w,w,sq); b.rotation_euler=(pitch,roll,tw)
        s.li.set(b,(.285,0,-.02),(.10,-.27),L,R,fL,fR,Lf,Rf,Lp,Rp,Lx,Rx,grow=grow)
        for i in(0,1):
            sg=-1 if i==0 else 1; e,q,hl=s.eye[i]; e.location=s.surf(sg*.098+look[0]*.03,.065+look[1]*.03,-.004); c=shut is not None; hide(q,c); hl.hide_render=c or eye<.4; q.scale=(1,1,max(.08,eye)); s.arc[i].hide_render=not c; s.arc[i].scale=(1,1,1) if shut=='happy' else (1,1,-.6); s.arc[i].rotation_euler=(0,-sg*.4 if shut=='squeeze' else 0,0)
            s.brow[i].location=s.surf(sg*.102+look[0]*.02,.155+brow[0]*.05,.012); s.brow[i].rotation_euler=(0,sg*brow[1],rad(20*sg)); T=s.tear[i]; T.hide_render=tear<=0; T.location=s.surf(sg*.185,.02,.028); T.rotation_euler=(0,-sg*.9,0); T.scale=(max(.01,tear),)*3
        kw=dict(w=m[0],o=m[1],k=m[2],tz=.3); kw.update(mk); s.mouth.set(**kw)
        P=[];Z=[]
        if spray is not None:
            for j in range(60):
                u=(spray*1.7+j*.6180)%1.; sg=1 if j%2 else -1; h=((j*73)%17)/17; v=.55+.5*h; P.append((x+k*(sg*(.20+v*u*1.0)),y-.12-.25*u*h,z+k*(.55+bob+(1.1+.5*h)*u-2.6*u*u))); Z.append(k*.024*(1-.5*u)*(.6+.6*h))
        s.bits.set(P+[(0,0,-50)]*(60-len(P)),np.array(Z+[.001]*(60-len(P))))
G_={ # finger centre-lines in palm space: thumb, index, middle, ring, pinky ; hand seen palm first, thumb on the viewer's right
 'palm':[[(.13,-.02,-.05),(.21,-.04,.02),(.25,-.05,.09),(.275,-.05,.15)],[(.105,0,.14),(.12,-.005,.24),(.132,-.01,.33),(.14,-.015,.40)],[(.035,0,.16),(.038,-.005,.27),(.042,-.01,.37),(.044,-.015,.46)],[(-.036,0,.15),(-.042,-.005,.26),(-.05,-.01,.35),(-.054,-.015,.43)],[(-.105,0,.12),(-.122,-.005,.20),(-.136,-.01,.27),(-.146,-.015,.33)]],
 'ok':[[(.13,-.02,-.05),(.235,-.03,-.02),(.315,-.04,.055),(.300,-.045,.135)],[(.115,-.005,.12),(.155,-.03,.235),(.245,-.045,.245),(.297,-.05,.165)],[(.035,0,.16),(.055,-.005,.27),(.078,-.01,.37),(.095,-.015,.45)],[(-.036,0,.15),(-.048,-.005,.27),(-.055,-.01,.37),(-.058,-.015,.45)],[(-.105,0,.12),(-.140,-.005,.21),(-.170,-.01,.29),(-.190,-.015,.36)]],
 'rock':[[(.13,-.02,-.05),(.175,-.08,.03),(.10,-.135,.10),(.0,-.15,.115)],[(.105,0,.14),(.13,-.005,.24),(.152,-.01,.34),(.165,-.015,.42)],[(.035,0,.16),(.038,-.07,.235),(.038,-.125,.205),(.036,-.105,.14)],[(-.036,0,.15),(-.036,-.07,.225),(-.036,-.125,.195),(-.034,-.105,.13)],[(-.105,0,.12),(-.140,-.005,.21),(-.170,-.01,.29),(-.190,-.015,.36)]]}
class Hand:
    def __init__(s,name='okh',shoe='#2f7bf0'):
        use(name); s.root=empty(); b=s.b=empty(s.root,(0,0,.42)); s.m=mat(YL,.32,coat=.5,cr=.15,em=.16,spots=[((-.105,-.09,-.095),.05,'#ff7a2e',.7),((.105,-.09,-.095),.05,'#ff7a2e',.7)],uniq=name); 
        s.pal=ico(b,.2,s.m,5,(0,0,0),fn=lambda c:V((lambda n:(n[0]*.172,n[1]*.095,n[2]*.195))([np.sign(q)*abs(q)**.72 for q in (c/.2)]))); s.surf=surf_of(s.pal); br=mat('#3b1a08',.25,coat=1,cr=.05)
        s.fg=[tube(b,G_['palm'][i],(.046,.043,.045,.043,.038)[i],s.m,[1.05,1.,.98,.9],res=8,bev=6) for i in range(5)]; s.tip=[ico(b,(.046,.043,.045,.043,.038)[i]*.90,s.m,3) for i in range(5)]
        s.eye=[];s.arc=[];s.brow=[]
        for x in(-1,1):
            e=empty(b,s.surf(x*.062,.0,-.002)); q=empty(e); ico(q,.027,br,3,scl=(.8,.45,1.25)); hl=ico(e,.0075,glow('#ffffff',3),2,(-.007,-.0125,.015),(1,.5,1)); s.eye.append((e,q,hl)); s.arc.append(tube(e,[(-.034,0,-.010),(-.018,-.006,.011),(0,-.008,.018),(.018,-.006,.011),(.034,0,-.010)],.0072,br,res=6)); w=empty(b); tube(w,[(-.030,.002,-.002),(0,-.002,.004),(.030,.002,-.002)],.0070,br,[.6,1,.6],res=5); s.brow.append(w)
        s.mouth=Mouth(b,s.surf,0,-.095,mat('#5a1208',.5),mat('#ff6b6b',.35,coat=.4),br,.0045); s.mouth.tk=.005; s.li=Limbs(s.root,b,mat('#f0a800',.5),mat('#ffffff',.6),mat(shoe,.4,coat=.5),.018); s.pose()
    def pose(s,x=0,y=0,z=0,yaw=0,k=1.,bob=0,bx=0,roll=0,pitch=0,sq=1.,tw=0,ga='palm',gb=None,u=0.,wig=0.,L=(.30,-.08,-.08),R=(-.30,-.08,-.08),Lf=(.3,.3,.5),Rf=(.3,.3,.5),Lp=(.4,.4,-.6),Rp=(-.4,.4,-.6),fL=(.09,0,0,0),fR=(-.09,0,0,0),shut=None,eye=1.,look=(0,0),brow=(0,0),m=(.045,0,1.),mk={},grow=1.,Lx=None,Rx=None):
        s.root.location=(x,y,z); s.root.rotation_euler=(0,0,yaw); s.root.scale=(k,k,k); b=s.b; b.location=(bx,0,lp(.20,.42,grow)+bob); w=1/sqrt(sq); b.scale=(w,w,sq); b.rotation_euler=(pitch,roll,tw)
        s.li.set(b,(.16,0,-.09),(.07,-.18),L,R,fL,fR,Lf,Rf,Lp,Rp,Lx,Rx,al=.14,ll=.12,grow=grow)
        for i in range(5):
            P=[V(p) for p in G_[ga][i]]
            if gb: P=[a.lerp(V(q),u) for a,q in zip(P,G_[gb][i])]
            if wig and i>0: P=[p+V((wig*.05*j*sin(i*1.3),0,-abs(wig)*.012*j)) for j,p in enumerate(P)]
            setpts(s.fg[i],P); s.tip[i].location=P[-1]
        for i in(0,1):
            sg=-1 if i==0 else 1; e,q,hl=s.eye[i]; e.location=s.surf(sg*.062+look[0]*.016,.0+look[1]*.016,-.002); c=shut is not None; hide(q,c); hl.hide_render=c or eye<.4; q.scale=(1,1,max(.08,eye)); s.arc[i].hide_render=not c; s.arc[i].scale=(1,1,1) if shut=='happy' else (1,1,-.6)
            s.brow[i].location=s.surf(sg*.064,.055+brow[0]*.03,.006); s.brow[i].rotation_euler=(0,sg*brow[1],0)
        kw=dict(w=m[0],o=m[1],k=m[2],tz=.3); kw.update(mk); s.mouth.set(**kw)
def mkcast():
    P={}
    P['me']=Person('me',skin='#f8c8a2',hair='crop',hairc='#1a1210',top=('#ff7a2b','#ffe9d2'),pants='#33426e',shoe='#e9ecf4')
    P['fr']=Person('fr',skin='#f4bd96',hair='curl',hairc='#5b2c14',top=('#7a3ff0','#ffd23c'),pants='#1f8f86',shoe='#ffd23c',glasses=True,belly=1.12)
    P['au']=Person('au',skin='#f7c6a8',hair='bun',hairc='#2a1712',top=('#d8326b','#ffffff'),pants='#f7c6a8',shoe='#8a1f49',lash=True,nose=.85,skirt='#d8326b',belly=1.10,lipc='#d3344a',blush=.5)
    P['un']=Person('un',skin='#efb68e',hair='bald',hairc='#4b4442',top=('#9fd3ea','#ffffff'),pants='#9fd3ea',stache=True,nose=1.25,belly=1.2)
    P['sm']=Smile('sm'); P['s2']=Smile('s2'); P['s3']=Smile('s3'); P['ok']=Hand('ok'); return P
