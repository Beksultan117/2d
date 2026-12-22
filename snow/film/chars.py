from math import hypot
from lib import *
# ---------------------------------------------------------------- shared parts
def surf_of(o,y0=-1.0):
    me=o.data; T=BVHTree.FromPolygons([v.co.copy() for v in me.vertices],[tuple(p.vertices) for p in me.polygons])
    def f(x,z,off=0.):
        h=T.ray_cast(V((x,y0,z)),V((0,1,0)))
        if h[0] is None:
            q=T.find_nearest(V((x,-.2,z))); return q[0]+q[1]*off
        return h[0]+h[1]*off
    return f
def capsule(p,r,L,m,loc=(0,0,0),rot=(0,0,0),r2=None,seg=14):
    r2=r if r2 is None else r2; vs=[];fs=[]; prof=[]
    for i in range(6): a=pi/2*i/5; prof.append((r*sin(a),r*cos(a)))
    for i in range(6): a=pi/2*i/5; prof.append((r2*cos(a),-L-r2*sin(a)))
    n=len(prof)
    for q,z in prof:
        for j in range(seg): a=j/seg*2*pi; vs.append((q*cos(a),q*sin(a),z))
    for i in range(n-1):
        for j in range(seg): fs.append((i*seg+j,(i+1)*seg+j,(i+1)*seg+(j+1)%seg,i*seg+(j+1)%seg))
    return obj(pymesh(vs,fs,m),p,loc,rot)
def torusuv(p,R,r,m,loc=(0,0,0),rot=(0,0,0),scl=None,n=64,k=16,us=6,vs_=1.,fn=None):
    vs=[];uv=[];fs=[]
    for i in range(n+1):
        a=i/n*2*pi
        for j in range(k+1):
            b=j/k*2*pi; rr=r*(1+(fn(a,b) if fn else 0)); vs.append(((R+rr*cos(b))*cos(a),(R+rr*cos(b))*sin(a),rr*sin(b))); uv.append((j/k*vs_,i/n*us))
    w=k+1
    for i in range(n):
        for j in range(k): fs.append((i*w+j,(i+1)*w+j,(i+1)*w+j+1,i*w+j+1))
    return obj(pymesh(vs,fs,m,True,uv),p,loc,rot,scl)
def cap(p,R,a1,m,a0=0,n=28,k=6):
    vs=[(R*sin(a0+(a1-a0)*i/k)*cos(j/n*2*pi),-R*cos(a0+(a1-a0)*i/k),R*sin(a0+(a1-a0)*i/k)*sin(j/n*2*pi)) for i in range(k+1) for j in range(n)]
    fs=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k) for j in range(n)]; return obj(pymesh(vs,fs,m),p)
class Ribbon:
    """soft strip along a centreline; rounded cross-section; v range lets stripes sit on the same strip"""
    def __init__(s,p,m,w,th,v0=0,v1=1,n=18,us=1.,vs=6.):
        s.w=w; s.th=th; s.v0=v0; s.v1=v1; s.n=n; k=12; s.k=k; a=np.arange(k+1)/k*2*pi; c,q=np.cos(a),np.sin(a); s.cx=np.sign(c)*np.abs(c)**.45*w/2; s.cy=np.sign(q)*np.abs(q)**.7*th/2
        uv=[((j/k*2 if j<=k/2 else (k-j)/k*2)*us,(v0+(v1-v0)*i/n)*vs) for i in range(n+1) for j in range(k+1)]; W=k+1
        fs=[(i*W+j,i*W+j+1,(i+1)*W+j+1,(i+1)*W+j) for i in range(n) for j in range(k)]+[tuple(range(k,0,-1)),tuple(n*W+j for j in range(k))]
        s.o=obj(pymesh(np.zeros(((n+1)*W,3)),fs,m,True,uv),p)
    def set(s,pts,side=(1,0,0)):
        c=np.array(cat(pts,60)); f=np.linspace(s.v0,s.v1,s.n+1)*60; i=np.clip(f.astype(int),0,59); u=(f-i)[:,None]; P=c[i]*(1-u)+c[i+1]*u; T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
        S=np.asarray(side,float); S=S if S.ndim==2 else np.repeat(S[None],s.n+1,0); S=S-T*(S*T).sum(1)[:,None]; S/=np.linalg.norm(S,axis=1)[:,None]+1e-9; Nn=np.cross(T,S)
        q=P[:,None]+S[:,None]*s.cx[None,:,None]+Nn[:,None]*s.cy[None,:,None]; s.o.data.vertices.foreach_set('co',q.astype('f4').ravel()); s.o.data.update()
class Mouth:
    def __init__(s,p,surf,x0,z0,dark,tongue,lip=None,lr=.0032):
        s.surf=surf; s.x0=x0; s.z0=z0; s.M=25; s.lip=None; s.tk=.0022; s.lr=lr; M=s.M
        def grid(r,m): return obj(pymesh(np.zeros((M*r,3)),[(i*r+j,(i+1)*r+j,(i+1)*r+j+1,i*r+j+1) for i in range(M-1) for j in range(r-1)],m),p)
        s.a=grid(6,dark); s.te=grid(3,mat('#fffaf0',.25,coat=.5)); s.to=grid(4,tongue)
        if lip: s.lip=tube(p,[(0,0,0)]*20,lr,lip,cyc=True,res=3,bev=3)
    def set(s,w=.05,o=0.,k=.5,sk=0.,rnd=2.4,teeth=1.,tz=.33,dz=0.,dx=0.,off=.0012):
        M=s.M; S=np.linspace(-1,1,M); e=(np.clip(1-np.abs(S)**rnd,0,1))**(1/rnd); c=k*w*(S**2-.35)*.62+sk*S*w*.35; H=o*w*1.15; th=(.0022+(s.tk-.0022)*cl(1-H/.02))*(e**.5+.25)
        top=c+H*.32*e+th; bot=c-H*.68*e-th; x=s.x0+dx+w*S; z=s.z0+dz
        def fill(ob,rows,f):
            v=[]
            for i in range(M):
                for j in range(rows): a=f(i,j/(rows-1)); v.append(s.surf(a[0],a[1],a[2])[:])
            ob.data.vertices.foreach_set('co',np.asarray(v,'f4').ravel()); ob.data.update()
        fill(s.a,6,lambda i,u:(x[i],z+top[i]+(bot[i]-top[i])*u,off))
        op=H>.012; s.te.hide_render=not(op and teeth>0); s.to.hide_render=not(op and H>.028)
        if op:
            ht=min(H*tz,.02)*teeth
            fill(s.te,3,lambda i,u:(s.x0+dx+w*S[i]*.86,z+np.interp(S[i]*.86,S,top)-.002-u*min(ht,max(0,np.interp(S[i]*.86,S,top)-np.interp(S[i]*.86,S,bot)-.004)),off+.0016))
            fill(s.to,4,lambda i,u:(s.x0+dx+w*S[i]*.62,z+np.interp(S[i]*.62,S,bot)+.003+u*H*.36*sqrt(max(0,1-S[i]**2)),off+.0014))
        if s.lip:
            if s.tk>.003: s.lip.data.bevel_depth=max(.0004,s.lr*cl((H-.004)/.022))
            q=[]
            for i in range(10): u=-1+2*i/9.; q.append(s.surf(s.x0+dx+w*u,z+np.interp(u,S,top),off))
            for i in range(10): u=1-2*(i+.5)/10.; q.append(s.surf(s.x0+dx+w*u,z+np.interp(u,S,bot),off))
            setpts(s.lip,q)
def mkhand(p,k,m,mir=1):
    """four fingers + thumb, pointing -z, palm facing -y"""
    h=empty(p,scl=k); g=[]; rbox(h,(.17,.085,.17),.041,m,(0,0,-.075),seg=5,taper=1.06)
    for i in range(4):
        L=[.062,.078,.074,.055][i]; f=empty(h,((-.063+.042*i)*mir,0,-.145)); capsule(f,.0285,L,m); e=empty(f,(0,0,-L)); capsule(e,.0275,L*.75,m,r2=.024); g+=[f,e]
    t=empty(h,(-.078*mir,-.01,-.055)); capsule(t,.031,.055,m); e=empty(t,(0,0,-.055)); capsule(e,.029,.04,m,r2=.026); return dict(o=h,g=g,t=t,te=e,m=mir)
def grip(H,c=.2,sp=.3,th=.5):
    m=H['m']
    for i in range(4): H['g'][i*2].rotation_euler=(-c*1.55,(1.5-i)*sp*.34*m,0); H['g'][i*2+1].rotation_euler=(-c*1.7-.08,0,0)
    H['t'].rotation_euler=(-c*.7,-th*m*(1-.35*c)-.15*m,-.5*m*c); H['te'].rotation_euler=(-c*.9,.18*m,0)
def aim(H,pos,d,roll=0,up='Y',ex=None):
    q=(-V(d).normalized()).to_track_quat('Z',up)@Quaternion((0,0,1),roll)
    if ex: q=q@Euler(ex).to_quaternion()
    H['o'].location=pos; H['o'].rotation_mode='QUATERNION'; H['o'].rotation_quaternion=q
# ---------------------------------------------------------------- SNOWMAN
class Snowman:
    def __init__(s):
        use('snowman'); s.root=empty(); b=s.b=empty(s.root)
        s.snow=mat('#e9f1fb',.62,sss=.35,ssc=.05,ssr=(.7,.85,1.),bump=('n_fine.png',2.6,'box',.35,.012),sheen=.15,uniq='snowbody')
        s.hsnow=mat('#eef4fc',.6,sss=.35,ssc=.05,ssr=(.75,.88,1.),bump=('n_fine.png',2.8,'box',.3,.010),sheen=.15,spots=[((-.155,-.2,-.065),.075,'#ff8f98',.62),((.155,-.2,-.065),.075,'#ff8f98',.62),((-.196,-.232,-.099),.060,'#ff8f98',.62),((.196,-.232,-.099),.060,'#ff8f98',.62)],uniq='snowhead')
        s.bot=ico(b,.36,s.snow,5,(0,0,.31),amp=.016,freq=3.2,seed=1,fn=lambda c:V((c.x,c.y*.97,max(-.305,c.z*.95))))
        s.md=empty(b,(0,0,.56)); s.mid=ico(s.md,.265,s.snow,5,(0,0,.17),amp=.012,freq=4.2,seed=2)
        s.hd=empty(s.md,(0,0,.38)); s.H=empty(s.hd,(0,0,.19)); s.head=ico(s.H,.272,s.hsnow,5,(0,0,0),amp=.008,freq=4.5,seed=5,fn=lambda c:V((c.x*1.05,c.y*.985,c.z*.96)))
        s._keys(); s.surf=surf_of(s.head)
        coal=mat('#0b0a0d',.09,coat=1,cr=.03,spec=.8); s.eye=[];s.arc=[];s.brow=[]
        for x in(-1,1):
            e=empty(s.H,s.surf(x*.093,.048,-.006)); e.rotation_euler=(rad(-8),0,rad(20*x)); q=empty(e); ico(q,.047,coal,4,scl=(.80,.42,1.12)); 
            hl=empty(e); ico(hl,.0125,glow('#ffffff',3.0),2,(-.013,-.0165,.022),(1,.5,1.1)); ico(hl,.0058,glow('#ffffff',1.6),2,(.016,-.0165,-.02),(1,.5,1)); s.eye.append((e,q,hl))
            a=tube(e,[(-.042,-.004,-.012),(-.022,-.012,.014),(0,-.015,.022),(.022,-.012,.014),(.042,-.004,-.012)],.0075,mat('#141015',.4),res=6); s.arc.append(a)
            bw=empty(s.H,s.surf(x*.098,.135,.010)); tube(bw,[(-.042,.004,-.004),(0,-.004,.006),(.042,.004,-.002)],.0085,mat('#3b2417',.8,bump=('n_mid.png',6,'box',.6,.01)),[.75,1.05,.6],res=5); s.brow.append(bw)
        s.mouth=Mouth(s.H,s.surf,0,-.085,mat('#24101a',.5),mat('#d8576c',.35,coat=.3),mat('#c9d8ea',.6),.004); s.mouth.tk=.0046
        car=mat('#f07a1e',.5,sss=.15,ssc=.02,noise=(9,'#d9590f',.7)); s.nose=empty(s.H,(0,-.262,-.012))
        lathe(s.nose,[(.001,-.04),(.030,-.03),(.0365,.0),(.034,.045),(.0275,.10),(.018,.16),(.009,.205),(.001,.222)],car,24,34,rot=(pi/2,0,0),fn=lambda c,a,k:[c[0]*(1+.045*sin(c[2]*170+a))+.012*k*k,c[1]*(1+.045*sin(c[2]*170+a))-.010*k*k,c[2]])
        s.coal=[]; s.cook=[]
        for i,(z,r) in enumerate(((.10,.03),(-.03,.03))): 
            s.coal.append(ico(s.md,r,coal,2,(0.004*(-1)**i,-sqrt(.265**2-(z)**2)-.004,.17+z),(1,.6,1),amp=.004,freq=30,seed=i)); from props_cookie import cookie; s.cook.append(cookie(s.md,.052,(0.004*(-1)**i,-sqrt(.265**2-(z)**2)-.010,.17+z),(pi/2-z*2.5,.4*i,0),i,8))
        s.coal.append(ico(b,.032,coal,2,(0,-.345,.40),(1,.6,1),amp=.004,freq=30,seed=8)); s.cook.append(cookie(b,.056,(0,-.352,.40),(pi/2,.8,0),5,8))
        # scarf
        s.kn=mat('#c8252f',.95,tex=('knit.png',(1,1,1),'uv'),tint='#d42a33',bump=('knit_b.png',(1,1,1),'uv',.9,.02),sheen=.4); s.kw=mat('#f3ead8',.95,tex=('knit.png',(1,1,1),'uv'),tint='#f6eddb',bump=('knit_b.png',(1,1,1),'uv',.9,.02),sheen=.4)
        torusuv(s.md,.185,.062,s.kn,(0,-.004,.385),(rad(4),0,0),(1,1,.92),us=2.6,vs_=.8,fn=lambda a,b:.10*sin(3*a+b)+.05*sin(7*a)); torusuv(s.md,.205,.050,s.kn,(.004,-.012,.335),(rad(-5),rad(5),0),(1,1,.9),us=2.6,vs_=.7,fn=lambda a,b:.10*sin(2*a+1+b))
        ico(s.md,.058,mat('#c8252f',.95,tex=('knit.png',3.2,'box'),tint='#d42a33',bump=('knit_b.png',3.2,'box',.9,.02),sheen=.4),4,(.095,-.225,.345),(1.1,.8,1.05)); s.tail=[]
        for i in(0,1): s.tail.append([Ribbon(s.md,s.kn,.098,.026,0,1,us=.42,vs=1.7)]+[Ribbon(s.md,s.kw,.1005,.0285,a,a+.055,4,us=.42,vs=1.7) for a in(.74,.86)]+[Ribbon(s.md,s.kw,.011,.011,1.0,1.0,4) for _ in range(6)])
        # twig arms
        tw=mat('#80563a',.85,noise=(14,'#553621',.9),bump=('n_mid.png',(4,1,1),'uv',.7,.01)); s.tw=tw
        s.arm=[tube(b,[(0,0,0)]*4,.0185,tw,[1.15,.95,.85,.7],res=7) for _ in(0,1)]; s.sprig=[tube(b,[(0,0,0)]*3,.009,tw,[1,.8,.4],res=4) for _ in(0,1)]; s.hand=[]
        for i in(0,1):
            h=empty(b); g=[]
            for (yaw,L) in((-.42,.075),(0,.092),(.42,.075)): 
                f=empty(h,(0,0,-.01)); tube(f,[(0,0,.01),(.003,0,-L*.5),(0,0,-L)],.0105,tw,[1.05,.9,.85],res=4); e=empty(f,(0,0,-L)); tube(e,[(0,0,0),(-.003,0,-L*.4),(.002,0,-L*.72)],.0092,tw,[1,.85,.45],res=4); g.append((f,e,yaw))
            t=empty(h,(0,0,.012)); tube(t,[(0,0,0),(0,0,-.035),(.0,-.004,-.068)],.0098,tw,[1,.9,.5],res=4); s.hand.append(dict(o=h,g=g,t=t,m=1 if i else -1))
        # bucket
        s.bk=empty(s.H,(0,.02,.205)); zn=mat('#aeb8c2',.33,metal=.92,noise=(7,'#7f8b98',.75),bump=('n_big.png',1.6,'box',.25,.02)); s.bucket=empty(s.bk)
        lathe(s.bucket,[(.168,.012),(.176,-.012),(.190,-.012),(.193,.002),(.186,.013),(.183,.02),(.178,.055),(.181,.060),(.176,.066),(.166,.135),(.169,.140),(.163,.146),(.156,.196),(.157,.206),(.149,.212),(.135,.206),(.10,.205),(.0,.205)],zn,56,0)
        for x in(-1,1): cyl(s.bucket,.016,.016,.012,zn,(x*.184,0,.034),(0,pi/2,0),16,.003)
        s.hnd=empty(s.bucket,(0,0,.034)); tube(s.hnd,[(.194*cos(a),0,.215*sin(a)) for a in np.linspace(0,pi,9)],.0055,mat('#8a949e',.3,metal=1),res=6); s.hnd.rotation_euler=(rad(-104),0,0)
        gr=mat('#1f7a3a',.5,coat=.3)
        for a,rz in((-.5,.5),(.5,-.4),(.05,2.0)):
            l=empty(s.bucket,(.10,-.158,.075),(rad(82),rad(a*50),rad(28))); vs=[];fs=[];n=9
            for i in range(n+1):
                u=i/n; w=.026*sin(pi*u**.85)*(1+.32*abs(sin(u*pi*3.5))); vs+=[(-w,u*.085,.006*sin(pi*u)),(0,u*.085,-.004),(w,u*.085,.006*sin(pi*u))]
            for i in range(n): fs+=[(i*3,i*3+1,i*3+4,i*3+3),(i*3+1,i*3+2,i*3+5,i*3+4)]
            obj(pymesh(vs,fs,gr),empty(l,rot=(0,0,rz+a)))
        for q in((.098,-.176,.078),(.118,-.168,.066),(.108,-.176,.094)): ico(s.bucket,.0135,mat('#d3202a',.18,coat=.8),2,q)
        s.pose()
    def hsnow2(s): return mat('#f7cfd4',.62,sss=.3,ssc=.05,ssr=(.8,.8,.95),bump=('n_fine.png',2.8,'box',.3,.010),uniq='puff')
    def _keys(s):
        s.K={}
        def add(o,nm,f):
            if not o.data.shape_keys: o.shape_key_add(name='Basis')
            k=o.shape_key_add(name=nm)
            for i,v in enumerate(o.data.vertices): k.data[i].co=f(v.co.copy())
            s.K[(o.name,nm)]=k; return k
        def mb(c):
            zz=max(0.,c.z+.305); a=atan2(c.y,c.x); rr=max(1e-5,hypot(c.x,c.y)); h=.95*.36; ro=.36*sqrt(max(.02,1-((zz-.305)/h)**2)); lo=cl(1-zz/.305); fl=.36*1.06+.15*exp(-(zz/.075)**1.25); R=fl*(1+(.035*sin(3*a+1.1)+.030*sin(5*a+.3))*exp(-(zz/.16)**2)) if zz<.305 else ro*1.06
            q=R/ro; return V((c.x*q,c.y*q,-.305+zz*(.60+.05*sin(2*a+.4)*cl(zz/.3))))
        def mm(c):
            a=atan2(c.y,c.x); k=cl((.12-c.z)/.35); q=1+.10*k+.045*sin(6*a+1)*k; return V((c.x*q,c.y*q,c.z*.86-.055*k*(.6+.6*max(0,sin(5*a+.6)))))
        def mh(c):
            a=atan2(c.y,c.x); k=cl((.05-c.z)/.28); q=1+.085*k; return V((c.x*q,c.y*(1+.05*k),c.z*.95-.05*k*(.5+.6*max(0,sin(4*a+.4)))*(1 if abs(c.x)>.09 or c.y>-.1 else .15)))
        add(s.bot,'melt',mb); add(s.mid,'melt',mm); add(s.head,'melt',mh); s.mh=mh; s.surf0=None
        for sg in(-1,1):
            q0=V((sg*.150,-.185,-.082)); add(s.head,'puff%d'%sg,lambda c,q0=q0: c+(c.normalized()*.9+V((sg*.35,-.25,-.05)))*.050*exp(-((c-q0).length/.080)**2))
    def pose(s,x=0,y=0,z=0,yaw=0,lean=0,tilt=0,sq=1.,bob=0,mx=0,my=0,mr=0,hy=0,hp=0,hr=0,hx=0,hz=0,L=None,R=None,Lf=(.15,.0,0),Rf=(.15,.0,0),Lp=(.5,.4,-.6),Rp=(-.5,.4,-.6),Lx=None,Rx=None,eye=(1,1),eyes=None,look=(0,0),shut=None,brow=(0,0),brows=None,m=(.05,0,.7),mk={},melt=0,nose=(0,0),nosehide=False,bk=(0,0,0,0),tail=(0,0),blow=0,wet=0,squash_head=1.,k=1.,puff=(0,0),btn=0):
        s.root.location=(x,y,z); s.root.rotation_euler=(0,0,yaw); s.root.scale=(k,k,k); b=s.b; b.location=(0,0,bob)
        for c in s.coal: hide(c,btn>0)
        for c in s.cook: hide(c,btn<=0); b.rotation_euler=(lean*.35,tilt*.35,0); w=1/sqrt(sq); b.scale=(w,w,sq)
        for (o_,nm),kk in s.K.items(): kk.value=melt if nm=='melt' else puff[0 if nm=='puff-1' else 1]; kk.slider_max=2
        s.md.location=(mx,my-lean*.06,.56-.155*melt); s.md.rotation_euler=(lean*.4,tilt*.4+mr,0); s.hd.location=(hx,-lean*.03,.38-.045*melt+hz); s.hd.rotation_euler=(lean*.25+hp*.35,tilt*.25+hr*.4,hy*.3); s.H.rotation_euler=(hp*.65,hr*.6,hy*.7); s.H.scale=(1/sqrt(squash_head),1/sqrt(squash_head),squash_head)
        Mm=Matrix.Translation(s.md.location)@s.md.rotation_euler.to_matrix().to_4x4()
        for i,(t,f,pl,ex) in enumerate(((L,Lf,Lp,Lx),(R,Rf,Rp,Rx))):
            sg=1 if i==0 else -1; a=Mm@V((sg*.235,-.01,.20)); t=V(t) if t else V((sg*.50,-.06,.50-.1*melt)); e=ik(a,t,.24,.25,pl); e1=a.lerp(e,.55)+V((0,0,.012)); setpts(s.arm[i],[a-V((sg*.05,0,0)),e1.lerp(e,.65),e.lerp(t,.35),t]); d=(t-e); d=d.normalized()
            u=e.lerp(t,.25); n=d.cross(V((0,1,0))); n=n.normalized() if n.length>.01 else V((1,0,0)); setpts(s.sprig[i],[u,u+d*.03+n*.035*sg,u+d*.075+n*.065*sg]); H=s.hand[i]; aim(H,t,d,f[2],ex=ex); mm=H['m']
            for (fo,fe,yw) in H['g']: fo.rotation_euler=(-f[0]*1.5,-yw*(1+f[1])*1.0,0); fe.rotation_euler=(-f[0]*1.6-.1,0,0)
            H['t'].rotation_euler=(-f[0]*.6-.2,mm*(.95-.4*f[0]),0)
        for i in(0,1):
            sg=-1 if i==0 else 1; e,q,hl=s.eye[i]; ew,eh=(eyes[i] if eyes else eye); p=s.surf(sg*.093+look[0]*.030,.048+look[1]*.030,-.006); e.location=p; q.scale=(ew,1,max(.06,eh)); hl.scale=(min(1,ew),1,min(1,eh)); hl.location=(0,-.004*(ew-1),0)
            hap=shut in('happy',) ; clo=shut in('closed','blink','squeeze'); hide(q,hap or clo); hide(hl,hap or clo or eh<.35); s.arc[i].hide_render=not(hap or clo)
            s.arc[i].scale=(1.05,1,1.05) if hap else (1.05,1,-.55); s.arc[i].rotation_euler=(0,(-sg*.35 if shut=='squeeze' else 0),0)
            bz,ba=(brows[i] if brows else brow); bp=s.surf(sg*.098+look[0]*.018,.132+bz*.05,.010); s.brow[i].location=bp; s.brow[i].rotation_euler=(0,sg*ba,rad(18*sg))
        kw=dict(w=m[0],o=m[1],k=m[2]); kw.update(mk)
        if melt>.001: s.mouth.surf=lambda a,b_,o=0.: (lambda p: p.lerp(s.mh(p),melt))(V(s.surf(a,b_,o+.0022*melt)))
        else: s.mouth.surf=s.surf
        s.mouth.set(**kw)
        s.nose.location=(0,-.262+.01*nose[1],-.012-.10*nose[1]); s.nose.rotation_euler=(rad(-6)+nose[0],0,0); hide(s.nose,nosehide)
        s.bk.location=(bk[1],.02,.205+bk[2]-.0*melt); s.bk.rotation_euler=(rad(-5)+bk[3],rad(7)+bk[0],0)
        for i,T in enumerate(s.tail):
            x0=(.085,.125)[i]; sw=tail[0]+(.0,.012)[i]; fw=tail[1]; ln=(.27,.21)[i]; P=[(x0,-.232,.335),(x0+.02+sw*.25,-.292-fw*.2,.335-ln*.33),(x0+.03+sw*.65,-.300-fw*.55,.335-ln*.68),(x0+.035+sw,-.292-fw+blow*.03,.335-ln)]
            for j,rb in enumerate(T):
                if j<3: rb.set(P,(1,.10+.1*i,.12*sw))
                else:
                    q=V(P[-1])+V((-.041+.0165*(j-3),0,.004)); d=(V(P[-1])-V(P[-2])).normalized(); rb.v0,rb.v1=0,1; rb.set([q,q+d*.014,q+d*.028+V((sw*.05,0,0)),q+d*.042+V((sw*.1,0,0))])
        bsdf(s.snow)['Roughness'].default_value=.62-.47*wet; bsdf(s.hsnow)['Roughness'].default_value=.6-.45*wet
# ---------------------------------------------------------------- LILY
LR=.215
def lpt(d,off=0.):
    d=V(d).normalized(); w=1.0+.07*exp(-((d.z+.28)/.38)**2); px=d.x*LR*w; py=d.y*LR*.955; pz=d.z*LR*(1.0 if d.z>0 else .925)
    for sx in(-1,1):
        c=V((sx*.60,-.66,-.40)).normalized(); k=exp(-((d-c).length/.40)**2); px+=sx*.011*k; py-=.012*k
        c=V((sx*.38,-.92,.06)).normalized(); k=exp(-((d-c).length/.24)**2); py+=.012*k
    k=exp(-((d-V((0,-.62,-.78)))/.33).length**2); py-=.010*k; pz-=.004*k
    return V((px,py,pz))+d*off
def slerp(a,b,t):
    a,b=V(a).normalized(),V(b).normalized(); w=math.acos(cl(a.dot(b),-1,1)); return (a*sin((1-t)*w)+b*sin(t*w))/max(1e-6,sin(w))
class Lily:
    def __init__(s):
        use('lily'); s.root=empty(); s.b=empty(s.root,(0,0,.34)); b=s.b
        blush=[((-.128,-.150,-.075),.068,'#ff6b62',.55),((.128,-.150,-.075),.068,'#ff6b62',.55),((0,-.225,-.045),.034,'#ff7a66',.40)]
        s.skin=mat('#f6b893',.48,sss=.30,ssc=.028,spots=blush,coat=.08,cr=.4,uniq='lilyhead'); s.sk2=mat('#f6b893',.5,sss=.30,ssc=.02,uniq='lilyskin')
        pj=mat('#17908c',.85,tex=('pj.png',(3.6,3.6,1),'uv'),bump=('n_fine.png',(9,9,1),'uv',.25,.01),sheen=.35); cream=mat('#fbf3e2',.85,bump=('n_fine.png',9,'box',.3,.01),sheen=.4); s.cream=cream
        s.torso=lathe(b,[(.001,-.03),(.150,-.036),(.176,-.028),(.180,-.006),(.170,.045),(.153,.12),(.141,.195),(.121,.262),(.080,.312),(.046,.335),(.044,.35)],pj,48,44,sy=.86)
        torusuv(b,.1725,.0125,cream,(0,0,-.018),scl=(1.0,.87,1)); 
        for x in(-1,1): rbox(b,(.105,.026,.062),.013,cream,(x*.052,-.0935,.292),(rad(32),rad(-x*17),rad(x*22)),seg=4)
        torus(b,.060,.020,cream,(0,-.004,.318),(rad(8),0,0),(1,.95,.8))
        for z in(.215,.135,.055): ico(b,.0125,cream,2,(0,-.86*np.interp(z,[.045,.12,.195,.262],[.170,.153,.141,.121])-.004,z),(1,.55,1))
        cyl(b,.044,.046,.07,s.sk2,(0,0,.335))
        s.arm=[tube(b,[(0,0,0)]*3,.050,pj,[1.12,1.0,.94],res=9,bev=6) for _ in(0,1)]; s.sho=[ico(b,.0555,mat('#17908c',.85,bump=('n_fine.png',9,'box',.25,.01),sheen=.35),3) for _ in(0,1)]; s.cuf=[torus(b,.040,.0175,cream,scl=(1,1,1.05)) for _ in(0,1)]; s.hand=[mkhand(b,.36,s.sk2,1),mkhand(b,.36,s.sk2,-1)]
        s.leg=[tube(s.root,[(0,0,0)]*3,.068,pj,[1.12,1.02,.98],res=9,bev=6) for _ in(0,1)]; s.lcu=[torus(s.root,.057,.019,cream) for _ in(0,1)]
        fur=mat('#fdf6f1',.95,bump=('n_fine.png',7,'box',.9,.02),sheen=.6); pk=mat('#f6a5ae',.8,sheen=.4); dk=mat('#17131a',.15,coat=1); s.foot=[]; s.ears=[]
        for i in(0,1):
            f=empty(s.root); g=empty(f,(0,-.03,.052)); ico(g,.075,fur,4,scl=(.92,1.42,.74),amp=.004,freq=22,seed=i,fn=lambda c:V((c.x,c.y,max(c.z,-.062)))); ico(g,.017,fur,3,(0,.105,.012),scl=1.7,amp=.003,freq=40); ico(g,.0095,pk,2,(0,-.108,.012),(1.2,.8,.9))
            for x in(-1,1): ico(g,.0085,dk,2,(x*.027,-.094,.030)); e=empty(g,(x*.024,-.045,.045),(rad(-25),rad(x*14),0)); ico(e,.022,fur,3,(0,0,.045),(1,.55,2.5)); ico(e,.014,pk,3,(0,-.0075,.045),(.9,.45,2.6)); s.ears.append(e)
            s.foot.append(f)
        # head
        s.N=empty(b,(0,0,.350)); H=s.H=empty(s.N,(0,-.006,.180)); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1); me=mesh_from(bm,s.skin)
        for v in me.vertices: v.co=lpt(v.co)
        me.update(); s.head=obj(me,H); s.surf=surf_of(s.head)
        for x in(-1,1): ico(H,.047,s.sk2,3,(x*.222,.012,-.022),(.45,.72,1.0)); ico(H,.028,mat('#ee8f72',.5,sss=.3,ssc=.02),3,(x*.236,-.004,-.022),(.35,.6,.95))
        ico(H,.0235,s.sk2 if 0 else mat('#f5a07f',.42,sss=.3,ssc=.02,coat=.15),3,s.surf(0,-.047,.004),(1.08,.9,.88))
        iris=mat('#5a3216',.15,coat=1,cr=.02,gradz=None); s.eye=[]; R=.0535; ER=s.ER=R
        for x in(-1,1):
            c=s.surf(x*.083,.012,0); e=empty(H,(c.x,c.y+.030,c.z),(rad(-2),0,rad(9*x)),(1.0,1.0,1.16)); ico(e,R,mat('#fffdf8',.12,coat=1,cr=.02),4); g=empty(e); cap(g,R*1.004,rad(33),mat('#3b1e0e',.2,coat=1,cr=.02)); cap(g,R*1.010,rad(30),mat('#8a4b1f',.15,coat=1,cr=.02,em=.10)); pu=empty(g); cap(pu,R*1.018,rad(17.5),mat('#070506',.08,coat=1,cr=.02))
            cap(g,R*1.0135,rad(29),mat('#c98242',.2,em=.18),a0=rad(23.5)) if 0 else None
            hl=empty(e); ico(hl,.0098,glow('#ffffff',3.4),2,(-.0165,-R*.985,.0205),(1,.35,1)); ico(hl,.0050,glow('#ffffff',1.8),2,(.0165,-R*1.0,-.0155),(1,.35,1))
            def dome(up,col,RR):
                n=30;k=9; vs=[(RR*sin(pi/2*i/k)*cos(j/n*2*pi),RR*sin(pi/2*i/k)*sin(j/n*2*pi),(1 if up else -1)*RR*cos(pi/2*i/k)) for i in range(k+1) for j in range(n)]; fs=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k) for j in range(n)]; return obj(pymesh(vs,fs,col),e)
            lu=dome(True,s.sk2,R*1.075); lo=dome(False,s.sk2,R*1.030); a=[rad(q) for q in np.linspace(-82,82,11)]
            tube(lu,[(R*1.075*sin(q),-R*1.075*cos(q),.0) for q in a],.0042,s.sk2,res=4); tube(lu,[(R*1.10*sin(q),-R*1.10*cos(q),-.0022) for q in a],.0036,mat('#2a130c',.5),[.35+.75*(i/10 if x>0 else 1-i/10) for i in range(11)],res=4); tube(lo,[(R*1.032*sin(q),-R*1.032*cos(q),0) for q in a],.0022,mat('#d98a68',.6),res=4)
            for q,l in((44,.019),(60,.023),(76,.021)):
                q=rad(q*x); p0=V((R*1.10*sin(q),-R*1.10*cos(q),0)); d=V((sin(q)*.9,-cos(q)*.55,.72)).normalized(); tube(lu,[p0,p0+d*l*.5+V((0,0,-.001)),p0+d*l+V((0,0,.004))],.0026,mat('#2a130c',.5),[1.2,.9,.15],res=4)
            s.eye.append((e,g,pu,hl,lu,lo))
        hc='#c4561c'; hb=('hair_b.png',(1,1,1),'uv',.55,.012); s.hair=mat(hc,.42,coat=.25,cr=.3,noise=(7,'#e07f33',.8),bump=hb,sheen=.2); hdark=mat('#8f3a12',.6)
        s.brow=[]
        for x in(-1,1): e=empty(H); tube(e,[(-.036*x,.006,-.004),(-.012*x,-.003,.006),(.014*x,-.002,.007),(.038*x,.008,-.003)],.0088,mat('#8a3a14',.7),[.75,1.1,1.0,.45],res=5); s.brow.append(e)
        s.mouth=Mouth(H,s.surf,0,-.108,mat('#4a0d14',.5),mat('#ef6d78',.35,coat=.4),mat('#d9775f',.45,sss=.2,ssc=.01),.0030)
        rnd=random.Random(4); 
        for i in range(12): 
            x=rnd.uniform(-1,1); x=(.045+abs(x)*.075)*(1 if i%2 else -1); q=s.surf(x,-.048+rnd.uniform(-.020,.018),.0004); ico(H,.0036,mat('#d98a5f',.6),1,q,(1,.3,1))
        # hair: skull cap + combed clumps to two pigtails
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1); me=mesh_from(bm,hdark); bm=bmesh.new(); bm.from_mesh(me)
        def inhair(d): return d.y>.10 or d.z>.60+.18*max(0,-d.y) or (d.y>-.42 and d.z>.12+(-.10-d.y)*1.3 and abs(d.x)>.6)
        bmesh.ops.delete(bm,geom=[v for v in bm.verts if not inhair(v.co) or v.co.z<-.62],context='VERTS')
        for v in bm.verts: v.co=lpt(v.co,.010)
        obj(mesh_from(bm,hdark),H); s.pig=[]
        for sg in(-1,1):
            T=V((sg*.93,.30,-.22)).normalized()
            for i in range(17):
                ph=rad(50+i*9.4); d0=V((sg*.045,-cos(ph),sin(ph))); mid=slerp(d0,T,.5)+V((sg*.10,-.02 if i<6 else .03,.09)); pts=[]
                for k in range(7):
                    u=k/6; d=slerp(slerp(d0,mid,u),slerp(mid,T,u),u); pts.append(lpt(d,.012+.017*sin(pi*min(1,u*1.05))**.8+.004*sin(i*2.4)))
                tube(H,pts,.0245,s.hair,[.55,1.0,1.15,1.15,1.0,.8,.55],res=5,bev=4)
            tie=lpt(T,.022); pg=empty(H,tie); s.pig.append(pg); torus(pg,.026,.0125,mat('#d22c36',.7,sheen=.4),rot=(0,rad(62*sg),rad(10*sg)))
            for x2 in(-1,1): ico(pg,.024,mat('#d22c36',.6,sheen=.4),3,(sg*.014+.0*x2,-.036,.020*x2),(.55,.9,1.0),)
            ico(pg,.0125,mat('#b41f29',.6),2,(sg*.016,-.038,0))
            for j in range(7):
                a=j/7*2*pi; r=.014 if j<6 else 0; tw=lambda u,rr:(sg*(.022+.115*u-.055*u*u)+rr*cos(a+u*3.3),rr*sin(a+u*3.3)+.012*u,-.03*u-.165*u*u); tube(pg,[tw(u,r*(1+1.6*sin(pi*min(1,u*1.15)))) for u in np.linspace(0,1,6)],.0205,s.hair,[.8,1.25,1.35,1.1,.75,.12],res=5,bev=4)
        for j,(e0,ph,w) in enumerate(((V((-.66,-.60,.46)),66,1.0),(V((-.42,-.74,.55)),60,1.05),(V((-.15,-.78,.60)),57,1.0),(V((.17,-.78,.61)),57,.95),(V((.44,-.73,.56)),60,1.0),(V((.68,-.59,.45)),66,.95))):
            d0=V((.02*(j-2.5),-cos(rad(ph)),sin(rad(ph)))); m_=slerp(d0,e0,.55)+V((0,-.03,.05)); tube(H,[lpt(slerp(slerp(d0,m_,u),slerp(m_,e0,u),u),.020+.012*sin(pi*u)) for u in(0,.25,.5,.75,1)],.0235,s.hair,[.7,1.15*w,1.1*w,.75*w,.10],res=5,bev=4)
        for a,l in((.3,.05),(-.5,.04)): p0=lpt((.03*a,-.05,1),.022); tube(H,[p0,p0+V((a*.02,-.01,l*.6)),p0+V((a*.07,-.02,l))],.006,s.hair,[1,.7,.1],res=5)
        s.pose()
    def pose(s,x=0,y=0,z=0,yaw=0,bob=0,lean=0,side=0,twist=0,sq=1.,bx=0,by=0,hy=0,hp=0,hr=0,L=None,R=None,Lf=(.18,.3,.5),Rf=(.18,.3,.5),Lr=0,Rr=0,Lx=None,Rx=None,Lp=(.5,.5,-.7),Rp=(-.5,.5,-.7),fL=(.075,0,0,0),fR=(-.075,0,0,0),fy=(0,0),up=.72,lo=.35,lids=None,look=(0,0),pu=1.,brow=(0,0),brows=None,m=(.040,0,.8),mk={},pig=(0,0),pigs=None,ears=0.,kn=.03):
        """up: upper lid openness 0..1.2 ; lo: lower lid openness 0..1"""
        s.root.location=(x,y,z); s.root.rotation_euler=(0,0,yaw); b=s.b; b.location=(bx,by,.34+bob); b.rotation_euler=(lean,side,twist); w=1/sqrt(sq); b.scale=(w,w,sq)
        s.N.rotation_euler=(hp*.4-lean*.35,hr*.4,hy*.35); s.H.rotation_euler=(hp*.6-lean*.25,hr*.6,hy*.65)
        for i,(t,f,ro,ex,pl) in enumerate(((L,Lf,Lr,Lx,Lp),(R,Rf,Rr,Rx,Rp))):
            sg=1 if i==0 else -1; a=V((sg*.112,0,.250)); t=V(t) if t else V((sg*.205,-.02,.02)); e=ik(a,t,.145,.145,pl); setpts(s.arm[i],[a,e,t]); s.sho[i].location=a; d=(t-e).normalized(); q=(-d).to_track_quat('Z','Y'); s.cuf[i].location=t-d*.004; s.cuf[i].rotation_mode='QUATERNION'; s.cuf[i].rotation_quaternion=q; aim(s.hand[i],t+d*.010,d,ro,ex=ex); grip(s.hand[i],*f)
        Mb=Matrix.Translation(b.location)@b.rotation_euler.to_matrix().to_4x4()
        for i,f in enumerate((fL,fR)):
            sg=1 if i==0 else -1; a=Mb@V((sg*.078,0,-.01)); f=tuple(f)+(0,)*(4-len(f)); r=Euler((f[3],0,fy[i])); an=V(f[:3])+r.to_matrix()@V((0,.012,.115)); k=ik(a,an,.125,.125,(0,-1,.12)) if (an-a).length<.249 else (a+an)/2+V((0,-kn,0)); setpts(s.leg[i],[a,k,an]); s.lcu[i].location=an+V((0,0,-.006)); d=(k-an).normalized(); s.lcu[i].rotation_mode='QUATERNION'; s.lcu[i].rotation_quaternion=d.to_track_quat('Z','Y'); s.foot[i].location=f[:3]; s.foot[i].rotation_euler=r
        for i,e in enumerate(s.ears): e.rotation_euler=(rad(-25)-ears+(.0 if i%2 else .06),rad((-14 if i%2==0 else 14)),0)
        for i,(e,g,p,hl,lu,lo_) in enumerate(s.eye):
            sg=-1 if i==0 else 1; g.rotation_euler=(-look[1]*.42*-1 if 0 else look[1]*-.42,0,look[0]*.55); p.scale=(pu,1,pu); uu,ll=(lids[i] if lids else (up,lo)); eu=-30+100*uu; el=-14-62*ll; el=min(el,eu-2) if uu>.02 else -30
            lu.rotation_euler=(-rad(eu),0,0); lo_.rotation_euler=(-rad(el),0,0); hide(hl,uu<.28)
            bz,ba=(brows[i] if brows else brow); q=s.surf(sg*.087,.088+bz*.034,.013); s.brow[i].location=q; s.brow[i].rotation_euler=(rad(-14),sg*ba,rad(20*sg))
        kw=dict(w=m[0],o=m[1],k=m[2]); kw.update(mk); s.mouth.set(**kw)
        for i,g in enumerate(s.pig): a=pigs[i] if pigs else pig; g.rotation_euler=(a[1],a[0],0)
