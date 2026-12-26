# Block people (R15 proportions, unit = 1 stud, scaled by ST), hair locks with ink outline, hammer and other weapons
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','..','snow','film'))
from lib import *
import lib
ST=.3; TX=os.path.join(HERE,'..','tex','')
def nodes(m): return m.node_tree.nodes,m.node_tree.links.new
def fmat(name):
    """face decal with alpha"""
    k=('face',name)
    if k in MC: return MC[k]
    m=bpy.data.materials.new('f_'+name); m.use_nodes=True; N,L=nodes(m); b=N['Principled BSDF']; t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(TX+'f_'+name+'.png'); t.extension='CLIP'
    L(t.outputs['Color'],b.inputs['Base Color']); L(t.outputs['Alpha'],b.inputs['Alpha']); b.inputs['Roughness'].default_value=.45; L(t.outputs['Color'],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.10; m.cycles.emission_sampling='NONE'; MC[k]=m; return m
def ink():
    """inverted hull: seen only from inside, camera rays only"""
    if 'ink' in MC: return MC['ink']
    m=bpy.data.materials.new('ink'); m.use_nodes=True; N,L=nodes(m); N.clear(); g=N.new('ShaderNodeNewGeometry'); lp_=N.new('ShaderNodeLightPath'); s=N.new('ShaderNodeMath'); s.operation='SUBTRACT'; s.inputs[0].default_value=1; L(lp_.outputs['Is Camera Ray'],s.inputs[1])
    x=N.new('ShaderNodeMath'); x.operation='MAXIMUM'; L(g.outputs['Backfacing'],x.inputs[0]); L(s.outputs[0],x.inputs[1]); t=N.new('ShaderNodeBsdfTransparent'); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=lin('#0d0a12'); e.inputs[1].default_value=1; mx=N.new('ShaderNodeMixShader'); L(x.outputs[0],mx.inputs[0]); L(e.outputs[0],mx.inputs[1]); L(t.outputs[0],mx.inputs[2]); o=N.new('ShaderNodeOutputMaterial'); L(mx.outputs[0],o.inputs[0]); m.cycles.emission_sampling='NONE'; MC['ink']=m; return m
def outline(o,w=.018,vg=None):
    o.data.materials.append(ink()); s=o.modifiers.new('ink','SOLIDIFY'); s.thickness=w; s.offset=1; s.use_flip_normals=True; s.use_rim=False
    if vg: g=o.vertex_groups.new(name='w'); [g.add([i],k,'REPLACE') for i,k in enumerate(vg)]; s.vertex_group='w'; s.thickness_vertex_group=.06
    s.material_offset=len(o.data.materials)-1; return o
def rough(col,c2,sc_=3.,r=.7,metal=0,bump=.25,c3=None,em=None,ems=0):
    """painted / worn surface: two noise colours and bump.  em: colour glowing through thin cracks"""
    k=('rough',col,c2,sc_,r,metal,bump,c3,em,ems)
    if k in MC: return MC[k]
    m=bpy.data.materials.new('r'); m.use_nodes=True; N,L=nodes(m); b=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc_; n.inputs['Detail'].default_value=6; n.inputs['Roughness'].default_value=.62; L(tc.outputs['Object'],n.inputs['Vector'])
    r_=N.new('ShaderNodeValToRGB'); e=r_.color_ramp.elements; e[0].position=.38; e[0].color=lin(col); e[1].position=.62; e[1].color=lin(c2)
    if c3: q=e.new(.70); q.color=lin(c3)
    L(n.outputs['Fac'],r_.inputs[0]); L(r_.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=metal
    if bump: bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.02; L(n.outputs['Fac'],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    if em:
        v=N.new('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=1.15; ad=N.new('ShaderNodeMixRGB'); ad.inputs[0].default_value=.16; L(tc.outputs['Object'],ad.inputs[1]); L(n.outputs['Color'],ad.inputs[2]); L(ad.outputs[0],v.inputs['Vector']); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.0; mr.inputs[2].default_value=.035; mr.inputs[3].default_value=ems; mr.inputs[4].default_value=0; L(v.outputs['Distance'],mr.inputs[0]); L(mr.outputs[0],b.inputs['Emission Strength']); b.inputs['Emission Color'].default_value=lin(em); m.cycles.emission_sampling='NONE'
    MC[k]=m; return m
def hairmat(c,hi,dk):
    """uv.x runs root to tip, uv.y across: zigzag shine band, darker root"""
    k=('hair',c,hi,dk)
    if k in MC: return MC[k]
    m=bpy.data.materials.new('h'); m.use_nodes=True; N,L=nodes(m); b=N['Principled BSDF']; tc=N.new('ShaderNodeUVMap'); s=N.new('ShaderNodeSeparateXYZ'); L(tc.outputs[0],s.inputs[0])
    def M(op,a,c_=None):
        x=N.new('ShaderNodeMath'); x.operation=op
        for i,v in enumerate((a,c_)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: L(v,x.inputs[i])
        return x.outputs[0]
    tri=M('PINGPONG',M('MULTIPLY',s.outputs[1],5.),.5); u=M('ADD',s.outputs[0],M('MULTIPLY',tri,.16)); d=M('ABSOLUTE',M('SUBTRACT',u,.40)); band=M('LESS_THAN',d,M('MULTIPLY',tri,.13))
    r_=N.new('ShaderNodeValToRGB'); e=r_.color_ramp.elements; e[0].color=lin(dk); e[0].position=.0; e[1].color=lin(c); e[1].position=.42; q=e.new(.95); q.color=lin(c); L(s.outputs[0],r_.inputs[0])
    mx=N.new('ShaderNodeMixRGB'); L(M('MULTIPLY',band,.75),mx.inputs[0]); L(r_.outputs[0],mx.inputs[1]); mx.inputs[2].default_value=lin(hi); L(mx.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.42; MC[k]=m; return m
HD=V((.80,.74,.76))   # half size of the head block
def sph(az,el,r=1.):
    """point on a rounded block round the head; az 0 = face side (-y), + = the character's left (+x)"""
    a,e=rad(az),rad(el); d=V((sin(a)*cos(e),-cos(a)*cos(e),sin(e))); q=(abs(d.x/HD.x)**7+abs(d.y/HD.y)**7+abs(d.z/HD.z)**7)**(1/7); return d/q*r
def lockmesh(pts,w,th,m,c=V((0,0,0)),n=16,k=8,tip=2.4,root=.75):
    q=[V(x) for x in cat(pts,n)]; vs=[];uv=[];fs=[]
    for i,p in enumerate(q):
        u=i/n; T=(q[min(n,i+1)]-q[max(0,i-1)]).normalized(); O=p-c; O=(O-T*O.dot(T)); O=O.normalized() if O.length>1e-4 else V((0,-1,0)); s=T.cross(O); f=(root+(1-root)*min(1,u/.3))*max(0.,1-u**tip)
        for j in range(k): a=j/k*2*pi; ca,sa=cos(a),sin(a); vs.append(p+s*(ca*w*f)+O*(sa*th*f*(1 if sa>0 else .5)*(1-.0*abs(ca)))); uv.append((u,j/k*2 if j<=k/2 else 2-j/k*2))
    for i in range(n):
        for j in range(k): fs.append((i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k))
    fs.append(tuple(range(k))); return vs,fs,uv
class Locks:
    """collects locks into one mesh"""
    def __init__(s,m,c=V((0,0,0))): s.v=[];s.f=[];s.u=[];s.m=m;s.c=c
    def add(s,pts,w,th,**k):
        v,f,u=lockmesh(pts,w,th,s.m,s.c,**k); b=len(s.v); s.v+=v; s.u+=u; s.f+=[tuple(i+b for i in q) for q in f]
    def fan(s,azs,els,rs,w,th,daz=0,jit=0,rng=None,**k):
        n=len(els)-1
        for az in azs:
            j=(rng.uniform(-jit,jit),rng.uniform(-jit,jit),rng.uniform(.88,1.14)) if rng else (0,0,1); dz=daz(az) if callable(daz) else daz
            s.add([sph(az+j[0]+dz*(i/n)**1.4,els[i]+j[1]*(i/n),rs[i]) for i in range(n+1)],w*j[2],th,**k)
    def make(s,p,ol=.028): o=obj(pymesh(s.v,s.f,s.m,True,s.u),p); return outline(o,ol,[max(0,1-u[0]**5) for u in s.u]) if ol else o
def scalp(p,m,r=1.03,z=-.1,front=.34):
    """hair cap: block a little larger than the head, open at the face"""
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=40,v_segments=24,radius=1)
    for v in bm.verts: d=v.co.normalized(); q=(abs(d.x/HD.x)**7+abs(d.y/HD.y)**7+abs(d.z/HD.z)**7)**(1/7); v.co=d/q*r
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<z-.05 or (v.co.y<-.30 and v.co.z<front)],context='VERTS'); return obj(mesh_from(bm,m),p)
class Blok:
    """skin, top, sleeve, trousers, boot colours are materials.  P: joint empties"""
    def __init__(s,face,skin,top,slv,trs,boot,glove=None,scale=1.,wide=1.,sole=None,faces=()):
        s.root=empty(None,scl=ST*scale); s.hip=empty(s.root,(0,0,2.)); s.tor=empty(s.hip); s.w=wide
        s.body=rbox(s.tor,(2*wide,1.04,1.98),.10,top,(0,0,1.0),taper=1.0); s.neck=empty(s.tor,(0,0,2.0)); s.head=empty(s.neck,(0,0,.86)); rbox(s.neck,(.62,.6,.4),.1,skin,(0,0,.05))
        s.hd=rbox(s.head,(1.6,1.48,1.52),.34,skin,seg=7); s.mface={}; s.dec=s.decal(face,s.hd,faces); s.A={};s.L={}; glove=glove or skin
        for n,m in(('R',-1),('L',1)):
            a=empty(s.tor,(m*(1.0*wide+.46),0,1.72)); up=rbox(a,(.90,.94,1.10),.11,slv,(0,0,-.42)); e=empty(a,(0,0,-.94)); fo=rbox(e,(.84,.88,.80),.11,slv,(0,0,-.32)); h=empty(e,(0,0,-.74))
            rbox(h,(.66,.70,.36),.09,glove,(0,0,-.12))
            for i in range(4): rbox(h,(.30,.155,.34),.06,glove,(-m*.0+m*.14,-.255+i*.17,-.40),(0,m*.12,0))
            rbox(h,(.2,.22,.36),.07,glove,(-m*.12,-.40,-.22),(-.45,0,0)); s.A[n]=(a,e,h,up,fo)
            l=empty(s.hip,(m*.5*wide,0,0)); rbox(l,(.96*wide,1.0,1.04),.09,trs,(0,0,-.46)); k=empty(l,(0,0,-.95)); rbox(k,(.94*wide,.98,.75),.09,boot,(0,0,-.36)); f=empty(k,(0,0,-.80)); rbox(f,(1.0*wide,1.28,.40),.10,boot,(0,-.13,-.02)); rbox(f,(1.04*wide,1.34,.12),.04,sole or mat('#1a1518',r=.8),(0,-.13,-.19)); s.L[n]=(l,k,f)
    def decal(s,face,hd,faces):
        bpy.context.view_layer.update(); bv=BVHTree.FromPolygons([v.co for v in hd.data.vertices],[p.vertices for p in hd.data.polygons]); n=48; vs=[];uv=[];ok=[]
        for j in range(n+1):
            for i in range(n+1):
                x,z=(i/n-.5)*1.56,(j/n-.5)*1.48; h=bv.ray_cast(V((x,-3,z)),V((0,1,0))); y=h[0].y-.006 if h[0] else 0; ok.append(h[0] is not None); vs.append((x,y,z)); uv.append(((x/1.62)+.5,z/1.62+.5))
        fs=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n) if all(ok[q] for q in(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i))]
        return obj(pymesh(vs,fs,fmat(face),True,uv),s.head)
    def face(s,n): s.dec.data.materials[0]=fmat(n)
    def pose(s,loc=(0,0,0),rz=0,lean=0,twist=0,side=0,head=(0,0,0),R=(0,0,0,0),L=(0,0,0,0),RL=(0,0,0),LL=(0,0,0),hipz=0,hand=None):
        """arm: swing forward, out, twist, elbow (degrees)   leg: forward, out, knee"""
        s.root.location=loc; s.root.rotation_euler=(0,0,rad(rz)); s.hip.location.z=2.+hipz; s.tor.rotation_euler=(rad(lean),rad(side),rad(twist)); s.neck.rotation_euler=(rad(-head[0]),rad(head[2]),rad(head[1]))
        for n,m,q in(('R',-1,R),('L',1,L)): a,e,h=s.A[n][:3]; a.rotation_mode='ZYX'; a.rotation_euler=(rad(-q[0]),rad(-m*q[1]),rad(m*q[2])); e.rotation_mode='XYZ'; e.rotation_euler=(rad(-q[3]),0,0)
        for n,m,q in(('R',-1,RL),('L',1,LL)): l,k,f=s.L[n]; l.rotation_euler=(rad(-q[0]),rad(-m*q[1]),0); k.rotation_euler=(rad(q[2]),0,0); f.rotation_euler=(rad(q[0]-q[2]),0,0)
CLOTH={}
def cape(p,w0,w1,L,m,wind=(0,0),z=0,y=.6,seed=0,n=22,k=16,rag=0,amp=.12,gap=.0):
    """hanging cloth from the shoulders, folds + wind (x,y at the hem)"""
    vs=[];uv=[];fs=[]; R=random.Random(seed)
    cut=[R.uniform(0,rag) for _ in range(k+1)]
    for i in range(n+1):
        u=i/n
        for j in range(k+1): v=j/k*2-1; w=w0+(w1-w0)*u**.8; LL_=L*(1-cut[j]*(j%2)); fo=amp*u**.7*sin(v*7.5+u*2+seed); vs.append((v*w+wind[0]*u**1.6,y+gap*u+fo+wind[1]*u**1.5+.10*(1-v*v)*0-.18*abs(v)**3*(1-u),z-LL_*u+abs(wind[1])*.25*u**2)); uv.append((j/k,u))
    for i in range(n):
        for j in range(k): a=i*(k+1)+j; fs.append((a,a+1,a+k+2,a+k+1))
    o=obj(pymesh(vs,fs,m,True,uv),p); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.05; CLOTH[o.name]=(np.array(vs,'f4'),np.array(uv,'f4')); return o
# ---------------------------------------------------------------- people
GOLD=lambda:mat('#c98a2e',r=.28,metal=1); GOLDL=lambda:mat('#f0c05a',r=.22,metal=1); STEEL=lambda:mat('#9fb0c4',r=.26,metal=1)
def pl(p,s,m,loc,rot=(0,0,0),r=.05,**k): return rbox(p,s,r,m,loc,rot,**k)
def arms(P,f):
    for n,m in(('R',-1),('L',1)): f(P.A[n],m)
def damir(face='dam',exile=False):
    sk=mat('#f0b48c',r=.5); teal=rough('#12585c','#1c7274',5,.75,bump=.35); cream=rough('#e6d5b4','#f3e8cf',6,.85,bump=.4); must=rough('#d98a14','#eda62a',7,.85,bump=.4); gr=rough('#34323c','#44414d',6,.8,bump=.3); boot=rough('#4b2c1c','#6b4226',4,.55,bump=.3); dk=mat('#201a20',r=.5)
    P=Blok(face,sk,teal,teal,gr,boot,sole=dk); T=P.tor
    # open jacket: cream shirt panel, hem, zip lips, pockets, hood
    pl(T,(.74,.06,1.86),cream,(0,-.53,1.03)); 
    for m in(-1,1): pl(T,(.10,.10,1.90),GOLD(),(m*.40,-.54,1.02),r=.03); pl(T,(.46,.10,.44),rough('#0d4448','#155c60',5,.75),(m*.70,-.55,.52)); pl(T,(.50,.12,.12),teal,(m*.70,-.565,.73)); cyl(T,.05,.05,.05,GOLD(),(m*.70,-.63,.72),(pi/2,0,0),14)
    pl(T,(2.10,1.12,.20),dk,(0,0,.10)); pl(T,(.36,.12,.28),GOLD(),(0,-.58,.10)); pl(T,(.20,.14,.14),dk,(0,-.60,.10),r=.02)
    # goggles on strap / scarf
    for i,(z,r,h) in enumerate(((1.94,.76,.16),(2.06,.84,.17),(2.18,.78,.15))): torus(T,r,h,must,(0,-.02,z),(rad(5-6*i),rad((-1)**i*5),i),(1.12,1.0,.80),n=48)
    P.tail=[cape(T,.26,.34,2.3,must,(.55,.95),2.1,.62,seed=3,k=6,amp=.10),cape(T,.24,.30,1.7,must,(1.0,.75),2.15,.60,seed=5,k=6,amp=.10)]; P.tail[0].location.x=.25; P.tail[1].location.x=-.05
    def ar(A,m):
        a,e,h,up,fo=A; pl(a,(1.04,1.08,.42),rough('#0d4448','#155c60',5,.75),(0,0,.08)); pl(a,(.94,.98,.12),GOLD(),(0,0,-.16),r=.03); pl(e,(.96,1.0,.26),cream,(0,0,-.56)); pl(a,(.06,.40,.40),must,(m*.47,0,-.45),(rad(45),0,0),r=.02)
    arms(P,ar)
    for n in 'RL': l,k,f=P.L[n]; pl(k,(1.04,1.08,.20),rough('#6b4226','#8a5a34',4,.6),(0,0,-.10)); pl(k,(1.0,.10,.12),GOLD(),(0,-.52,-.42),r=.03); pl(f,(.98,.40,.14),STEEL(),(0,-.62,.02))
    kn=P.L['L'][0]; pl(kn,(.5,.06,.42),rough('#7a6a52','#8f7d62',5,.9),(.05,-.52,-.55),(0,rad(8),0),r=.03)
    H=P.head; hm=hairmat('#d4531a','#ffb45e','#7a2408'); R=random.Random(4); scalp(H,hm,1.05,-.25,.40); K=Locks(hm)
    K.fan(range(70,300,17),[70,40,8,-18],[1.08,1.18,1.20,1.36],.24,.13,daz=6,jit=8,rng=R)              # back and sides, low
    K.fan(range(60,310,20),[84,60,34,12],[1.10,1.22,1.36,1.58],.26,.15,daz=-10,jit=9,rng=R)            # back, spiky mid
    K.fan(range(10,370,30),[96,86,70,52],[1.06,1.22,1.42,1.66],.25,.16,daz=24,jit=12,rng=R)            # crown spikes
    for az,e1,w,d in((-52,-2,.20,-10),(-36,12,.21,-12),(-20,17,.21,6),(-5,9,.20,-10),(10,18,.21,12),(26,13,.21,-4),(42,6,.21,12),(56,-8,.19,8)): K.add([sph(az*.5,80,1.08),sph(az*.8,58,1.20),sph(az,38,1.24),sph(az+d,e1,1.10)],w,.13)
    for m in(-1,1): K.add([sph(m*70,50,1.12),sph(m*68,20,1.16),sph(m*66,-4,1.14),sph(m*62,-22,1.12)],.15,.10)
    K.make(H)
    # goggles pushed up on the forehead
    lens=mat('#7fe8ff',r=.05,coat=1,em=.5)
    for m in(-1,1): cyl(H,.27,.25,.22,GOLD(),(m*.33,-.92,.94),(pi/2-.75,0,0),24,.03); cyl(H,.20,.20,.24,lens,(m*.33,-.935,.955),(pi/2-.75,0,0),24,.02)
    pl(H,(.14,.14,.10),GOLD(),(0,-.96,.94))
    if exile: P.cape=cape(T,.98,1.35,3.0,rough('#5a1f3a','#742c4c',4,.9,bump=.4),(.35,.7),1.95,.62,seed=9,rag=.28)
    return P
def ake(face='ake_yell'):
    sk=mat('#c98a66',r=.5); ob=rough('#1b1c2b','#2c2e44',4,.34,.55,.2); pur=rough('#3a2360','#4c3080',5,.6,bump=.3); dk=mat('#14131c',r=.45); gl=glow('#58e6ff',5); si=mat('#c9d4e6',r=.25,metal=1); fur=rough('#d8d4cf','#f4f1ec',9,.95,bump=.8)
    P=Blok(face,sk,ob,pur,ob,ob,glove=dk,scale=1.30,wide=1.16,sole=dk); T=P.tor; w=1.16
    # breastplate: stacked chevrons with the glowing spear crest
    pl(T,(2.36,.26,1.10),ob,(0,-.52,1.42),r=.12); pl(T,(2.42,1.2,.16),si,(0,0,1.98),r=.05)
    for m in(-1,1): pl(T,(1.12,.14,.16),si,(m*.52,-.66,1.06),(0,m*rad(24),0),r=.04); pl(T,(.95,.16,.5),ob,(m*.52,-.56,.62),(0,m*rad(10),0),r=.08); pl(T,(.90,.06,.06),gl,(m*.50,-.70,.40),(0,m*rad(10),0),r=.02)
    d=pymesh([(0,0,.62),(.17,0,.18),(.05,0,.10),(.05,0,-.55),(-.05,0,-.55),(-.05,0,.10),(-.17,0,.18)],[(0,1,2,3,4,5,6)],gl,False); obj(d,T,(0,-.67,1.42)); torus(T,.52,.045,si,(0,-.66,1.42),(pi/2,0,0)); 
    for m in(-1,1):
        for i in range(3): pl(T,(.34-.06*i,.05,.06),gl,(m*(.30-.0*i),-.67,1.52-.16*i),(0,-m*rad(28),0),r=.02)
    pl(T,(2.46,1.24,.30),mat('#3d1f16',r=.5),(0,0,.12)); pl(T,(.56,.2,.46),si,(0,-.62,.12),r=.08); pl(T,(.26,.1,.26),gl,(0,-.71,.12),(0,rad(45),0),r=.03)
    for x in(-.72,0,.72): pl(T,(.60,.16,.86),pur if x else ob,(x,-.56,-.42),r=.06); pl(T,(.60,.18,.10),si,(x,-.56,-.84),r=.03)
    # fur collar
    F=Locks(fur,V((0,0,1.4))); R=random.Random(2)
    for i in range(46):
        a=i/46*2*pi
        if sin(a)<-.45: continue
        r=1.02; p=V((cos(a)*r*1.25,sin(a)*.72,2.10+R.uniform(-.06,.10))); F.add([p*.86+V((0,0,.35)),p+V((0,0,.18)),p*1.12+V((0,0,-.10)),p*1.16+V((0,0,-.42+R.uniform(-.1,.1)))],.17,.14,n=8,k=6)
    F.make(T,0)
    def ar(A,m):
        a,e,h,up,fo=A
        for i in range(3): pl(a,(1.30-.10*i,1.24-.06*i,.36),ob,(m*(.06+.05*i),0,.26-.30*i),(0,m*rad(14),0),r=.10); pl(a,(1.33-.10*i,1.27-.06*i,.07),si,(m*(.06+.05*i),0,.10-.30*i),(0,m*rad(14),0),r=.03)
        c=Locks(si); 
        for i in(-1,0,1): c.add([V((m*.30,i*.36,.34)),V((m*.55,i*.40,.62)),V((m*.62,i*.42,1.0+.1*(i==0)))],.13,.13,n=8,k=6,root=1)
        c.make(a,0); pl(e,(1.0,1.02,.62),ob,(0,0,-.34),r=.1); pl(e,(1.04,1.06,.08),gl,(0,0,-.34),r=.02); pl(e,(1.06,1.08,.12),si,(0,0,-.62),r=.03)
    arms(P,ar)
    for n in 'RL': l,k,f=P.L[n]; pl(k,(1.2,.24,.62),ob,(0,-.48,-.20),r=.08); pl(k,(.10,.08,.5),gl,(0,-.62,-.20),r=.02)
    H=P.head; ear=[rbox(H,(.18,.34,.42),.08,sk,(m*.84,.05,-.05)) for m in(-1,1)]
    for m in(-1,1): torus(H,.10,.03,GOLDL(),(m*.90,.02,-.32),(0,pi/2,0))
    # bald with a topknot, thick silver beard in braids with rings
    hm=hairmat('#a9b1c2','#f4f7ff','#5a6074'); K=Locks(hm)
    for az in range(110,260,18): K.add([sph(az,30,1.04),sph(az,0,1.12),sph(az,-34,1.12),sph(az,-52,1.22)],.24,.12)
    for m in(-1,1):
        K.add([sph(m*74,14,1.03),sph(m*62,-14,1.12),sph(m*44,-38,1.16),sph(m*30,-56,1.30)],.22,.14); K.add([sph(m*84,6,1.03),sph(m*76,-22,1.12),sph(m*60,-46,1.22),sph(m*46,-62,1.42)],.24,.14)
        K.add([V((m*.03,-.80,-.13)),V((m*.24,-.86,-.13)),V((m*.50,-.86,-.24)),V((m*.70,-.84,-.62))],.105,.10,root=.9)
        for x,l,w,y in((.10,1.95,.17,-.90),(.27,1.75,.17,-.88),(.44,1.48,.16,-.84),(.60,1.16,.15,-.76),(.72,.92,.14,-.62)): K.add([V((m*x,-.66,-.66)),V((m*x*1.06,y-.03,-.86)),V((m*x*.92,y-.07,-.66-(l-.66)*.55)),V((m*x*.45,y+.02,-l))],w,.12,tip=1.5)
        for x,l,w in((.19,1.62,.12),(.38,1.36,.12),(.55,1.08,.11)): K.add([V((m*x,-.76,-.70)),V((m*x*1.05,-1.02,-.92)),V((m*x*.9,-1.04,-.70-(l-.70)*.6)),V((m*x*.6,-.95,-l))],w,.10,tip=1.5)
    K.add([V((0,-.72,-.68)),V((0,-1.02,-.90)),V((0,-1.06,-1.4)),V((0,-.96,-2.15))],.17,.13,tip=2)
    K.make(H)
    torus(H,.14,.05,GOLDL(),(0,-1.03,-1.62),(rad(8),0,0),(1.0,1,1.4))
    k2=Locks(hm); [k2.add([V((0,.25,.70)),V((sin(a)*.2,.35,.98)),V((sin(a)*.42,.62+cos(a)*.1,1.02)),V((sin(a)*.38,1.0,.62-.1*cos(a)))],.17,.13) for a in(0,1.2,2.4,3.6,4.8)]; k2.make(H); torus(H,.17,.06,GOLDL(),(0,.27,.80),(.2,0,0))
    P.cape=cape(T,1.35,1.9,3.9,rough('#2a1650','#3c2070',4,.85,bump=.4),(.3,.8),2.0,.68,seed=1,amp=.18); return P
def apke(face='apk',wind=(.8,1.2)):
    sk=mat('#f6c6a4',r=.5); wh=rough('#e9e6f4','#ffffff',6,.55,bump=.25); vi=rough('#4b2f9a','#6242c0',5,.6,bump=.3); dk=rough('#211a3c','#2d2552',5,.6); gl=glow('#ffe45a',5); g=GOLDL()
    P=Blok(face,sk,wh,vi,dk,wh,glove=dk,sole=g); T=P.tor
    pl(T,(.60,.08,1.9),vi,(0,-.52,1.02)); 
    for m in(-1,1): pl(T,(.07,.10,1.92),g,(m*.32,-.54,1.02),r=.02); pl(T,(.62,.10,.10),g,(m*.66,-.54,1.48),(0,-m*rad(22),0),r=.03); pl(T,(.58,.10,.10),g,(m*.66,-.54,1.18),(0,-m*rad(22),0),r=.03)
    bz=pymesh([(.10,0,.42),(-.20,0,-.04),(-.02,0,-.02),(-.12,0,-.42),(.20,0,.08),(.02,0,.06)],[(0,1,2,3,4,5)],gl,False); obj(bz,T,(0,-.58,1.30)); pl(T,(2.1,1.14,.22),vi,(0,0,.12)); pl(T,(.40,.14,.32),g,(0,-.57,.12))
    for a in range(-3,4): pl(T,(.62,.12,.95),wh if a%2 else vi,(a*.33,-.56+abs(a)*.05,-.40),(rad(-7),0,-a*.02),r=.05); pl(T,(.62,.14,.08),g,(a*.33,-.61+abs(a)*.05,-.84),(rad(-7),0,0),r=.03)
    torus(T,.52,.12,vi,(0,0,2.05),scl=(1.1,1,.9)); ball(T,.12,mat('#8f5bff',r=.1,coat=1,em=.6),(0,-.60,2.0))
    def ar(A,m):
        a,e,h,up,fo=A; pl(a,(1.14,1.12,.40),wh,(m*.05,0,.16),(0,m*rad(12),0),r=.1); pl(a,(1.18,1.16,.09),g,(m*.05,0,-.04),(0,m*rad(12),0),r=.03); w=Locks(g); [w.add([V((m*.45,y,.20)),V((m*.80,y+.10,.42)),V((m*1.05,y+.30,.80))],.12,.05,n=8,k=6) for y in(-.25,.05,.35)]; w.make(a,0); pl(e,(.96,1.0,.50),wh,(0,0,-.36),r=.08); pl(e,(1.0,1.04,.08),g,(0,0,-.12),r=.03)
    arms(P,ar)
    for n in 'RL': l,k,f=P.L[n]; pl(k,(1.02,1.06,.10),g,(0,0,-.02),r=.03); pl(k,(.44,.10,.5),vi,(0,-.50,-.34),r=.05)
    H=P.head; hm=hairmat('#3a2f8c','#a99cff','#1b1450'); R=random.Random(8); scalp(H,hm,1.05,-.45,.44); K=Locks(hm)
    K.fan(range(66,300,16),[78,48,14,-24],[1.08,1.13,1.14,1.12],.25,.10,jit=4,rng=R)
    for az,e1,w,d in((-60,-10,.20,-8),(-42,8,.22,-14),(-22,14,.22,-12),(-4,18,.18,-8),(14,14,.20,12),(34,10,.22,14),(56,-8,.21,8)): K.add([sph(az*.4,86,1.07),sph(az*.75,64,1.14),sph(az,42,1.17),sph(az+d,e1,1.12)],w,.11)
    for m in(-1,1): K.add([sph(m*72,46,1.12),sph(m*68,8,1.16),sph(m*62,-30,1.15),V((m*.80,-.62,-1.45))],.17,.10)
    K.make(H)
    # high ponytail blown by the wind
    K2=Locks(hm,V((0,1.0,1.0))); wx,wy=wind
    for i in range(12): a=i/12*2*pi; o=V((cos(a),0,sin(a)))*.24; K2.add([V((0,.62,.78))+o*.5,V((wx*.25,1.15,1.12))+o,V((wx*.9,1.35+wy*.5,.60))+o*1.7,V((wx*1.7,1.4+wy*1.1,-.35))+o*2.0,V((wx*2.5+R.uniform(-.2,.2),1.4+wy*1.6,-1.0+R.uniform(-.5,.3)))+o*1.6],.25,.15,n=20)
    K2.make(H); torus(H,.27,.10,g,(0,.72,.82),(rad(70),0,0))
    P.cape=cape(T,.95,1.5,2.7,vi,(wx*1.6,wy*1.3),1.95,.60,seed=2,amp=.16); return P
def kol(face='kol'):
    sk=mat('#e8bda0',r=.5); bl=rough('#15131d','#23202f',6,.6,bump=.35); dk=mat('#0c0b12',r=.35); mg=glow('#ff2fb0',6); cy=glow('#2ff0ff',6)
    P=Blok(face,sk,bl,bl,bl,dk,glove=dk,sole=mg); T=P.tor
    for m in(-1,1): pl(T,(1.5,.10,.12),rough('#2f2b40','#3b3650',5,.6),(m*.10,-.54,1.1),(0,m*rad(38),0),r=.03); pl(T,(.05,.08,1.0),mg,(m*.82,-.53,1.2),r=.02)
    pl(T,(2.08,1.12,.18),dk,(0,0,.12)); pl(T,(.3,.12,.22),cy,(0,-.57,.12))
    def ar(A,m):
        a,e,h,up,fo=A; pl(a,(1.02,1.06,.36),rough('#2f2b40','#3b3650',5,.6),(0,0,.12),r=.08); pl(a,(1.05,1.09,.05),mg,(0,0,-.05),r=.02); pl(e,(.94,.98,.4),dk,(0,0,-.36)); pl(e,(.97,1.01,.05),cy,(0,0,-.30),r=.02)
    arms(P,ar); H=P.head
    # face mask with a neon smile, hood with ears
    M=rbox(H,(1.66,1.54,.70),.30,dk,(0,0,-.42),seg=6); tube(H,[(-.42,-.80,-.34),(-.2,-.80,-.48),(.2,-.80,-.48),(.42,-.80,-.34)],.03,mg)
    hm=hairmat('#c7f6ff','#ffffff','#3a8fb0'); K=Locks(hm)
    for az,e1,d in((-44,4,-6),(-26,-2,8),(-8,8,6),(12,-4,-8),(28,8,6),(44,0,2)): K.add([sph(az*.6,66,1.05),sph(az*.85,48,1.13),sph(az+d,e1,1.07)],.19,.09)
    K.make(H); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=48,v_segments=30,radius=1)
    for v in bm.verts: d=v.co.normalized(); q=(abs(d.x/HD.x)**7+abs(d.y/HD.y)**7+abs(d.z/HD.z)**7)**(1/7); v.co=d/q*1.24
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if (v.co.y<-.52 and v.co.z<.66 and abs(v.co.x)<.92) or v.co.z<-.80],context='VERTS'); o=obj(mesh_from(bm,bl),H); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.09; outline(o,.02)
    for m in(-1,1): e=cyl(H,.36,.02,.72,bl,(m*.55,0,1.12),(0,m*rad(16),0),4,.0); e.scale=(1,.45,1); e2=cyl(H,.20,.01,.44,mg,(m*.55,-.12,1.06),(0,m*rad(16),0),4,0); e2.scale=(1,.35,1)
    P.sc=[cape(T,.30,.42,3.4,mg if 0 else rough('#c01880','#e0309a',6,.8),(2.2,2.0),2.0,.6,seed=4+i,k=6,amp=.16) for i in range(2)]; P.sc[1].rotation_euler=(0,0,.3); torus(T,.72,.17,rough('#c01880','#e0309a',6,.8),(0,0,2.06),scl=(1.12,1,.8)); return P
# ---------------------------------------------------------------- weapons
def hammer(p=None,crack=3.,s=1.):
    """origin at the end of the grip, shaft along +z, head at z~5"""
    e=empty(p,scl=s); ir=rough('#4a4038','#6e5a48',1.6,.78,.35,.7,'#8e4a22',em='#ff7a1e',ems=crack); rs=rough('#7a3b1a','#a8602c',3,.8,.4,.6); wd=rough('#3c2618','#5a3a24',5,.8,0,.5); lt=rough('#6a4a30','#8a6644',7,.9,0,.5); R=random.Random(1)
    cyl(e,.17,.17,5.2,wd,(0,0,2.6),(0,0,0),10,.02)
    for i in range(17): torus(e,.185,.05,lt,(0,0,.45+i*.105),(rad(9),0,i),n=20,k=8)
    for z in(.18,2.45,4.0): cyl(e,.27,.27,.22,rs,(0,0,z),(0,0,0),8,.03)
    ico(e,.30,rs,1,(0,0,-.08))
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=5,use_grid_fill=True)
    for v in bm.verts: v.co=V((v.co.x*3.5,v.co.y*1.9,v.co.z*2.0)); k=abs(v.co.x)/1.75; v.co.y*=1-.12*(1-k); v.co.z*=1-.12*(1-k)
    bmesh.ops.bevel(bm,geom=[q for q in bm.edges if len(q.link_faces)==2 and q.calc_face_angle()>.8],offset=.14,segments=2,affect='EDGES')
    me=mesh_from(bm,ir)
    for v in me.vertices: v.co+=V((mnoise.noise(v.co*1.3),mnoise.noise(v.co*1.3+V((9,0,0))),mnoise.noise(v.co*1.3+V((0,9,0)))))*.10
    h=obj(me,e,(0,0,5.35))
    for q in me.polygons: q.use_smooth=False
    for x in(-1.25,1.25):
        rbox(e,(.36,2.06,2.16),.06,rs,(x,0,5.35))
        for a in(-.7,.7):
            for y in(-1.05,1.05): ico(e,.11,rs,1,(x,y,5.35+a))
    rbox(e,(.8,2.02,.5),.08,rs,(0,0,4.25)); pr=glow('#ff9a3c',3+crack); 
    d=pymesh([(0,0,.5),(.34,0,0),(0,0,-.5),(-.34,0,0)],[(0,1,2,3)],pr,False)
    for y in(-1.0,1.0): obj(d,e,(0,y*.93,5.35)); torus(e,.56,.07,rs,(0,y*.90,5.35),(pi/2,0,0),n=8,k=6)
    return e
def blade(p,L=3.4,w=.30,m=None,g=None,kind='sword'):
    m=m or STEEL(); g=g or GOLD(); e=empty(p); wd=mat('#3a2230',r=.6)
    def flat(P,t=.10,mm=m,z=0): # double-edged flat shape: outline points with a ridge
        n=len(P); c=[(x*.30,z_) for x,z_ in P]; vs=[(x,0,z_) for x,z_ in P]+[(x,-t,z_) for x,z_ in c]+[(x,t,z_) for x,z_ in c]; fs=[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[((i+1)%n,i,i+2*n,(i+1)%n+2*n) for i in range(n)]+[tuple(range(n,2*n)),tuple(range(3*n-1,2*n-1,-1))]; return obj(pymesh(vs,fs,mm,False),e,(0,0,z))
    if kind=='sword': flat([(-w,0),(-w*.9,L*.82),(0,L),(w*.9,L*.82),(w,0)]); rbox(e,(1.2,.22,.18),.05,g); cyl(e,.09,.09,.9,wd,(0,0,-.5),seg=10); ball(e,.15,g,(0,0,-1.0),seg=12)
    if kind=='saber': flat([(-w*.6,0),(-w*.9,L*.4),(-w*.4,L*.75),(w*1.2,L),(w*.7,L*.7),(w*.4,L*.35),(w*.6,0)]); torus(e,.26,.05,g,(0,0,-.25),(pi/2,0,0)); cyl(e,.09,.09,.8,wd,(0,0,-.42),seg=10)
    if kind=='spear': cyl(e,.085,.085,L*1.35,wd,(0,0,-L*.1),seg=10); flat([(-.02,-.1),(-.34,.30),(-.16,.55),(0,1.5),(.16,.55),(.34,.30),(.02,-.1)],.09,m,L*.55); cyl(e,.15,.15,.25,g,(0,0,L*.53),seg=10); cyl(e,.13,.04,.3,g,(0,0,-L*.79),(pi,0,0),seg=8)
    if kind=='axe': cyl(e,.10,.10,L,wd,(0,0,0),seg=10); [flat([(0,.35),(s*.55,.75),(s*1.05,.95),(s*1.2,0),(s*1.05,-.75),(s*.5,-.35),(0,-.2)],.10,m,L*.34) for s in(-1,1)]; cyl(e,.17,.17,.8,g,(0,0,L*.38),seg=8)
    if kind=='dagger': flat([(-w*.8,0),(-w*.7,L*.3),(0,L*.5),(w*.7,L*.3),(w*.8,0)]); rbox(e,(.75,.2,.14),.04,g); cyl(e,.08,.08,.55,wd,(0,0,-.32),seg=10)
    if kind=='bow': tube(e,[(.2,0,-1.7),(-.35,0,-1.1),(-.5,0,0),(-.35,0,1.1),(.2,0,1.7)],.09,g,[.5,1,1.3,1,.5]); tube(e,[(.2,0,-1.7),(.2,0,1.7)],.015,glow('#bff4ff',3))
    if kind=='shield': o=cyl(e,1.1,1.1,.16,m,(0,0,0),(pi/2,0,0),6,.05); torus(e,1.02,.09,g,(0,-.02,0),(pi/2,pi/6,0),n=6,k=8); ball(e,.32,g,(0,-.08,0),(1,.5,1),14)
    if kind=='scythe': cyl(e,.09,.09,L*1.3,wd,seg=10); flat([(0,.12),(.9,.35),(1.9,-.10),(2.3,-.75),(1.6,-.35),(.8,-.10),(0,-.15)],.07,m,L*.62)
    if kind=='staff': cyl(e,.08,.10,L*1.2,wd,seg=10); torus(e,.42,.07,g,(0,0,L*.72),(pi/2,0,0)); ico(e,.24,mat('#8f7bff',r=.1,em=2.2,emc='#8f7bff'),1,(0,0,L*.72))
    return e

def reach(P,n,tg,pole=(0,.6,-1),roll=0):
    """two-bone IK in the torso frame: put the palm of arm n on the world point tg"""
    bpy.context.view_layer.update(); a,e,h=P.A[n][:3]; M=P.tor.matrix_world.inverted(); t=M@V(tg); o=a.location; l1,l2=.94,1.02; el=ik(o,t,l1,l2,pole); d1=(el-o).normalized(); d2=(t-el).normalized(); q1=(-d1).to_track_quat('Z','Y'); a.rotation_mode='QUATERNION'; a.rotation_quaternion=q1; e.rotation_mode='QUATERNION'; q2=(-d2).to_track_quat('Z','Y'); e.rotation_quaternion=q1.inverted()@q2@Quaternion((0,0,1),roll)
def put(o,p,d,roll=0,s=None):
    """object whose +z axis runs along d, origin at p"""
    o.rotation_mode='QUATERNION'; o.location=p; o.rotation_quaternion=V(d).normalized().to_track_quat('Z','Y')@Quaternion((0,0,1),roll)
    if s: o.scale=(s,)*3
def bake(e,name='b'):
    """merge an empty and its children into one mesh (used for instancing)"""
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); I=e.matrix_world.inverted(); vs=[];fs=[];mi=[];ms=[];uv=[];sm_=[]
    for c in [e]+list(e.children_recursive):
        if c.type not in('MESH','CURVE'): continue
        ev=c.evaluated_get(dg); me=ev.to_mesh(); b=len(vs); T=I@c.matrix_world; vs+=[tuple(T@v.co) for v in me.vertices]; mm=list(me.materials) or [c.data.materials[0]]
        for m in mm:
            if m.name not in [x.name for x in ms]: ms.append(bpy.data.materials[m.name])
        nm=[x.name for x in ms]; ul=me.uv_layers.active.data if me.uv_layers.active else None
        for p in me.polygons:
            fs.append([b+i for i in p.vertices]); mi.append(nm.index(mm[min(p.material_index,len(mm)-1)].name)); sm_.append(p.use_smooth); uv+=[tuple(ul[i].uv) if ul else (0,0) for i in p.loop_indices]
        ev.to_mesh_clear()
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); [me.materials.append(m) for m in ms]; me.polygons.foreach_set('material_index',mi); me.polygons.foreach_set('use_smooth',sm_); l=me.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',[x for q in uv for x in q]); me.update()
    for c in list(e.children_recursive)+[e]: bpy.data.objects.remove(c)
    return me
PUFFS=[]
def puff(p,s,c='#ffffff',a=.5,em=.6,rot=0,cam_=None):
    """soft smoke card turned to the camera"""
    k=('puff',c,a,em)
    if k not in MC:
        m=bpy.data.materials.new('p'); m.use_nodes=True; N,L=nodes(m); N.clear(); t=N.new('ShaderNodeTexImage'); t.image=img('smoke.png',True); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=lin(c); e.inputs[1].default_value=em; tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=a; uv_=N.new('ShaderNodeUVMap'); vd=N.new('ShaderNodeVectorMath'); vd.operation='DISTANCE'; vd.inputs[1].default_value=(.5,.5,0); L(uv_.outputs[0],vd.inputs[0]); fr=N.new('ShaderNodeMapRange'); fr.interpolation_type='SMOOTHSTEP'; fr.inputs[1].default_value=.08; fr.inputs[2].default_value=.49; fr.inputs[3].default_value=1; fr.inputs[4].default_value=0; L(vd.outputs['Value'],fr.inputs[0]); fm=N.new('ShaderNodeMath'); fm.operation='MULTIPLY'; L(fr.outputs[0],fm.inputs[0]); fa=N.new('ShaderNodeMath'); fa.operation='ADD'; fa.inputs[1].default_value=.15; L(t.outputs['Color'],fa.inputs[0]); L(fa.outputs[0],fm.inputs[1]); L(fm.outputs[0],mu.inputs[0]); L(mu.outputs[0],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); o=N.new('ShaderNodeOutputMaterial'); L(mx.outputs[0],o.inputs[0]); m.cycles.emission_sampling='NONE'; MC[k]=m
    o=obj(pymesh([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[(0,1,2,3)],MC[k],False,[(0,0),(1,0),(1,1),(0,1)]),None,p,scl=s); o.rotation_mode='QUATERNION'; o.rotation_quaternion=(cam.location-V(p)).to_track_quat('Z','Y')@Quaternion((0,0,1),rot); o.visible_shadow=False; PUFFS.append((o,rot)); return o
def beam(a,b,r0,r1,c,k=.25):
    """light shaft: soft-edged cone, additive"""
    key=('beam',c,k)
    if key not in MC:
        m=bpy.data.materials.new('bm'); m.use_nodes=True; N,L=nodes(m); N.clear(); lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; iv=N.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; L(lw.outputs['Facing'],iv.inputs[1]); pw=N.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2.2; L(iv.outputs[0],pw.inputs[0]); u=N.new('ShaderNodeUVMap'); s=N.new('ShaderNodeSeparateXYZ'); L(u.outputs[0],s.inputs[0]); f=N.new('ShaderNodeMath'); f.operation='SUBTRACT'; f.inputs[0].default_value=1; L(s.outputs[1],f.inputs[1]); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L(pw.outputs[0],mu.inputs[0]); L(f.outputs[0],mu.inputs[1]); m2=N.new('ShaderNodeMath'); m2.operation='MULTIPLY'; m2.inputs[1].default_value=k; L(mu.outputs[0],m2.inputs[0]); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=lin(c); L(m2.outputs[0],e.inputs[1]); t=N.new('ShaderNodeBsdfTransparent'); ad=N.new('ShaderNodeAddShader'); L(e.outputs[0],ad.inputs[0]); L(t.outputs[0],ad.inputs[1]); o=N.new('ShaderNodeOutputMaterial'); L(ad.outputs[0],o.inputs[0]); m.cycles.emission_sampling='NONE'; MC[key]=m
    a,b=V(a),V(b); d=b-a; n=32; q=d.to_track_quat('Z','Y'); vs=[];uv=[]
    for i in(0,1):
        for j in range(n+1): t=j/n*2*pi; r=(r0,r1)[i]; vs.append(a+d*i+q@V((cos(t)*r,sin(t)*r,0))); uv.append((j/n,i))
    o=obj(pymesh(vs,[(j,j+1,n+2+j,n+1+j) for j in range(n)],MC[key],True,uv)); o.visible_shadow=False; o.visible_glossy=False; return o
def sky(cols,stars=0,neb=None,st=1.,z0=-.1,z1=.7):
    """background: vertical ramp (cols bottom to top) + nebula colours + stars"""
    w=bpy.data.worlds.new('w'); sc.world=w; w.light_settings.distance=2.0; w.light_settings.ao_factor=.75; w.use_nodes=True; N=w.node_tree.nodes; L=w.node_tree.links.new; b=N['Background']; tc=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'],s.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=z0; mr.inputs[2].default_value=z1; L(s.outputs[2],mr.inputs[0]); r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].color=lin(cols[0]); e[1].color=lin(cols[-1])
    for i,c in enumerate(cols[1:-1]): q=e.new((i+1)/(len(cols)-1)); q.color=lin(c)
    L(mr.outputs[0],r.inputs[0]); out=r.outputs[0]
    def add(o,fac,c,mode='ADD'): x=N.new('ShaderNodeMixRGB'); x.blend_type=mode; L(fac,x.inputs[0]); L(o,x.inputs[1]); x.inputs[2].default_value=c; return x.outputs[0]
    for i,(c,sc_,lo,hi) in enumerate(neb or []):
        n=N.new('ShaderNodeTexNoise'); n.noise_dimensions='4D'; n.inputs['W'].default_value=i*3.7; n.inputs['Scale'].default_value=sc_; n.inputs['Detail'].default_value=7; n.inputs['Roughness'].default_value=.6; n.inputs['Distortion'].default_value=.7; L(tc.outputs['Generated'],n.inputs['Vector']); m=N.new('ShaderNodeMapRange'); m.interpolation_type='SMOOTHSTEP'; m.inputs[1].default_value=lo; m.inputs[2].default_value=hi; L(n.outputs['Fac'],m.inputs[0]); out=add(out,m.outputs[0],lin(c))
    if stars:
        for sc_,rad_,k in((90,.10,2.),(38,.075,6.)):
            v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=sc_; L(tc.outputs['Generated'],v.inputs['Vector']); m=N.new('ShaderNodeMapRange'); m.inputs[1].default_value=0; m.inputs[2].default_value=rad_; m.inputs[3].default_value=1; m.inputs[4].default_value=0; L(v.outputs['Distance'],m.inputs[0]); out=add(out,m.outputs[0],(k*stars,k*stars,k*1.15*stars,1))
    L(out,b.inputs[0]); b.inputs[1].default_value=st; return w
