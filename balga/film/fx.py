# Moving effects: flying stone, dust that grows and thins, shock ring, sparks, light trail of the hammer, cloth, poses with two hands on the shaft
from sets import *
from bclock import *
from mathutils import Matrix
def dirp(az,el): a,e=rad(az),rad(el); return V((sin(a)*cos(e),-cos(a)*cos(e),sin(e)))   # az 0 = in front of the figure, + = its left
def rotm(ax,an):
    x,y,z=ax.T; c,s=np.cos(an),np.sin(an); C=1-c; return np.stack([np.stack([c+x*x*C,x*y*C-z*s,x*z*C+y*s],-1),np.stack([y*x*C+z*s,c+y*y*C,y*z*C-x*s],-1),np.stack([z*x*C-y*s,z*y*C+x*s,c+z*z*C],-1)],-2)
class Shards:
    """blocks of stone thrown from p, falling and coming to rest on the floor (one mesh)"""
    def __init__(s,p,n,m,seed=0,v=(2,5),up=(1.5,5),size=(.04,.16),dirn=None,spread=.35,g=9.,floor=0.,r0=.2,sq=(1.6,1.2,.8)):
        R=np.random.default_rng(seed); c=np.array([(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)],'f4')*.5; F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
        k=R.uniform(*size,n)[:,None]*R.uniform(.6,1,(n,3))*np.array(sq); s.c=c[None]*k[:,None]; s.c+=R.normal(0,.07,s.c.shape)*k[:,None]; a=R.uniform(0,6.283,n) if dirn is None else np.arctan2(dirn[1],dirn[0])+R.normal(0,spread,n); d=np.stack([np.cos(a),np.sin(a)],-1); s.p=np.concatenate([np.array(p)[:2]+d*R.uniform(0,r0,n)[:,None],np.full((n,1),p[2])],1); s.v=np.concatenate([d*R.uniform(*v,n)[:,None],R.uniform(*up,n)[:,None]],1); s.ax=R.normal(size=(n,3)); s.ax/=np.linalg.norm(s.ax,axis=1)[:,None]; s.w=R.uniform(4,14,n); s.a0=R.uniform(0,6,n); s.g=g; s.h=k.min(1)*.45+floor; s.n=n
        s.o=obj(pymesh(np.zeros((n*8,3)),[tuple(i*8+q for q in f) for i in range(n) for f in F],m,False)); s(-1)
    def __call__(s,t):
        if t<0: s.o.hide_render=True; return
        s.o.hide_render=False; T=np.maximum((s.v[:,2]+np.sqrt(np.maximum(s.v[:,2]**2+2*s.g*(s.p[:,2]-s.h),0)))/s.g,0); u=np.minimum(t,T); sl=np.where(t>T,(1-np.exp(-3.5*np.maximum(t-T,0)))/3.5*.45,0); q=s.p+s.v*u[:,None]; q[:,2]-=.5*s.g*u*u; q[:,:2]+=s.v[:,:2]*sl[:,None]; q[:,2]=np.maximum(q[:,2],s.h); M=rotm(s.ax,s.a0+s.w*(u+sl*.5)); s.o.data.vertices.foreach_set('co',(q[:,None]+np.einsum('nij,nkj->nki',M,s.c)).astype('f4').ravel()); s.o.data.update()
class Dust:
    """smoke cards: burst outwards, grow and thin out"""
    N=0
    def __init__(s,p,n=14,c='#b9a4e0',a=.4,em=.55,seed=0,r=(.4,1.0),v=(1.5,3.2),up=(.1,.9),dirn=None,spread=.5,life=1.6,z=.1):
        R=R_(seed+77); Dust.N+=1; s.life=life; s.a=a; s.L=[]; em+=Dust.N*1e-5
        for i in range(n):
            q=R.uniform(0,6.283) if dirn is None else atan2(dirn[1],dirn[0])+R.gauss(0,spread); o=puff(p,.1,c,a,em,R.uniform(0,6)); s.L.append((o,V(p)+V((0,0,z)),V((cos(q),sin(q),0))*R.uniform(*v)+V((0,0,R.uniform(*up))),R.uniform(*r),R.uniform(-.6,.6)))
        s.k=[x for x in MC[('puff',c,a,em)].node_tree.nodes if x.type=='MATH' and x.operation=='MULTIPLY' and not x.inputs[1].is_linked][0].inputs[1]; s(-1)
    def __call__(s,t):
        on=0<=t<s.life
        for o,p,v,r,w in s.L:
            o.hide_render=not on
            if on: k=(1-exp(-3*t))/3; q=p+v*k; o.location=q; o.scale=(r*(.35+1.35*(1-exp(-3.2*t))),)*3; o.rotation_quaternion=(cam.location-q).to_track_quat('Z','Y')@Quaternion((0,0,1),w*t*2+r*9)
        s.k.default_value=s.a*cl(t/.04)*(1-sm(t,s.life*.25,s.life))
class Ring:
    """flat glowing shock ring"""
    def __init__(s,p,c='#ffd08a',R=3.2,life=.45,rot=(0,0,0),e=9): Dust.N+=1; s.m=glow(c,e+Dust.N*1e-4); s.o=torus(None,1,.014,s.m,p,rot,n=72,k=6); s.o.visible_shadow=False; s.R=R; s.life=life; s.e=e; s(-1)
    def __call__(s,t):
        s.o.hide_render=not 0<=t<s.life
        if 0<=t<s.life: k=t/s.life; r=.15+s.R*(1-(1-k)**2.4); s.o.scale=(r,r,r*.6*(1-k)+.02); s.m.node_tree.nodes['E'].inputs[1].default_value=s.e*(1-k)**1.5
class Sparks:
    def __init__(s,p,n=80,c='#ffb04a',v=(1.5,6),up=(0,5),seed=0,size=(.006,.018),life=.9,g=7,dirn=None,spread=.6,e=11):
        R=np.random.default_rng(seed+5); a=R.uniform(0,6.283,n) if dirn is None else np.arctan2(dirn[1],dirn[0])+R.normal(0,spread,n); s.p=np.array(p); s.v=np.stack([np.cos(a),np.sin(a),np.zeros(n)],-1)*R.uniform(*v,n)[:,None]; s.v[:,2]=R.uniform(*up,n); s.r=R.uniform(*size,n); s.L=life*R.uniform(.4,1,n); s.g=g; s.B=Bits(n,glow(c,e),1); s.B.o.visible_shadow=False; s(-1)
    def __call__(s,t):
        on=0<=t<s.L.max(); s.B.o.hide_render=not on
        if on: k=(1-np.exp(-2.2*t))/2.2; q=s.p+s.v*k; q[:,2]-=.5*s.g*t*t*.5; q[:,2]=np.maximum(q[:,2],.01) if s.g else q[:,2]; s.B.set(q,s.r*np.clip(1-t/s.L,0,1)**.6)
class Boom:
    """hit on stone: shards + dust + ring + sparks + light, all from one moment"""
    def __init__(s,p,t0,m=None,n=90,seed=0,dust='#b9a4e0',c='#ffb04a',dirn=None,R=3.4,power=1.,floor=0.,da=.42,life=1.7,nd=16,ring=True,lit=900):
        m=m or rough('#2a2456','#4a4288',2,.55); s.t0=t0; p=tuple(p); s.P=[Shards(p,n,m,seed,(1.2*power,4.6*power),(1.5*power,5.2*power),(.05,.20),dirn,floor=floor),Shards(p,n,m,seed+1,(1.5*power,6*power),(1*power,6*power),(.02,.06),dirn,floor=floor),Dust(p,nd,dust,da,.55,seed,(.5*power,1.2*power),(1.2*power,3.6*power),dirn=dirn,life=life),Sparks(p,110,c,(1.5,7*power),(0,6*power),seed,dirn=dirn)]+([Ring((p[0],p[1],p[2]+.05),c,R)] if ring else [])
        s.l=light('POINT',(p[0],p[1]-.3,p[2]+.5),lit,c,.3); s.e=lit
    def __call__(s,u):
        t=u-s.t0; [q(t) for q in s.P]; s.l.data.energy=s.e*exp(-7*t) if t>=0 else 0
class Trail:
    """ribbon of light behind the hammer head: fn(u) gives (inner point, outer point)"""
    def __init__(s,fn,c='#ff9a3c',n=18,span=.16,e=5,a=.8):
        s.fn=fn; s.n=n; s.sp=span; m=bpy.data.materials.new('tr'); m.use_nodes=True; N,L=nodes(m); N.clear(); u=N.new('ShaderNodeUVMap'); x=N.new('ShaderNodeSeparateXYZ'); L(u.outputs[0],x.inputs[0])
        def M(op,p,q=None):
            o=N.new('ShaderNodeMath'); o.operation=op
            for i,v in enumerate((p,q)):
                if v is None: continue
                if isinstance(v,(int,float)): o.inputs[i].default_value=v
                else: L(v,o.inputs[i])
            return o.outputs[0]
        fa=M('POWER',M('SUBTRACT',1,x.outputs[0]),1.8); ed=M('POWER',x.outputs[1],1.6); k=M('MULTIPLY',M('MULTIPLY',fa,ed),e); em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=lin(c); L(k,em.inputs[1]); t=N.new('ShaderNodeBsdfTransparent'); ad=N.new('ShaderNodeAddShader'); L(em.outputs[0],ad.inputs[0]); L(t.outputs[0],ad.inputs[1]); o=N.new('ShaderNodeOutputMaterial'); L(ad.outputs[0],o.inputs[0]); m.cycles.emission_sampling='NONE'
        uv=[(i/n,j/4) for i in range(n+1) for j in range(5)]; s.o=obj(pymesh(np.zeros(((n+1)*5,3)),[(i*5+j,i*5+j+1,i*5+j+6,i*5+j+5) for i in range(n) for j in range(4)],m,True,uv)); s.o.visible_shadow=False
    def __call__(s,u):
        q=[]
        for i in range(s.n+1): a,b=s.fn(u-s.sp*i/s.n); q+=[a.lerp(b,j/4)[:] for j in range(5)]
        s.o.data.vertices.foreach_set('co',np.array(q,'f4').ravel()); s.o.data.update()
def flutter(o,t,amp=.12,wind=(0,0,0),f=5.,k=5.,ph=0):
    """travelling wave down a cloth, plus a push that grows towards the hem"""
    v,uv=CLOTH[o.name]; q=v.copy(); h=uv[:,1]; w=np.sin(t*f-h*k+uv[:,0]*1.6+ph); q[:,1]+=amp*w*h**1.3; q[:,0]+=amp*.55*np.sin(t*f*.8-h*k*.8+ph+1)*h**1.3+wind[0]*h**1.5; q[:,1]+=wind[1]*h**1.5; q[:,2]+=wind[2]*h**1.5; o.data.vertices.foreach_set('co',q.ravel()); o.data.update()
def cloth(P,t,amp=.12,wind=(0,0,0),f=5.):
    for i,o in enumerate(getattr(P,'tail',[])+([P.cape] if hasattr(P,'cape') else [])+getattr(P,'sc',[])): flutter(o,t,amp,wind,f,5,i*1.3)
def hold(P,H,a,d,roll=0,s=ST*1.05,gr=.36,pr=(-.6,.4,-.8),pl_=(.9,.2,-.6),hands='RL'):
    """a: grip point, d: shaft direction, both in the figure's own frame (metres, facing -y)"""
    bpy.context.view_layer.update(); M=Matrix.Translation(P.root.location)@Matrix.Rotation(P.root.rotation_euler.z,4,'Z'); A=M@V(a); D=(M.to_3x3()@V(d)).normalized(); o=A-D*.42; put(H,o,D,roll,s)
    if 'R' in hands: reach(P,'R',A-D*.02,pr)
    if 'L' in hands: reach(P,'L',A+D*gr,pl_)
    return o+D*5.35*s,D
def headfn(P_loc,rz,fa,s=ST*1.05,r0=4.1,r1=6.5):
    """the same path as hold, as a function of time, for the trail"""
    M=Matrix.Translation(P_loc)@Matrix.Rotation(rad(rz),4,'Z'); R3=M.to_3x3()
    def fn(u): a,d=fa(u); A=M@V(a); D=(R3@V(d)).normalized(); o=A-D*.42; return o+D*r0*s,o+D*r1*s
    return fn
import json
MOUTH=json.load(open(os.path.join(HERE,'..','audio','mouth.json')))
def talk(P,who,T,shut,mid,wide,a=.28,b=.72):
    e=MOUTH[who][min(len(MOUTH[who])-1,max(0,int(T*FPS+.5)))]; P.face(shut if e<a else mid if e<b else wide)
def turn(O,t,w=.18):
    """slow life of the hall: weapon rings, astrolabe, the crowd"""
    for i,(r,k) in enumerate(zip(O['rings'],(1,-.7,.5))): r.rotation_euler=(0,0,t*w*k)
    for i,o in enumerate(O['orb']): o.rotation_euler.z=t*(.25,-.18,.12,-.08)[i]
def crowd(O,t,hop=.03,f=6.):
    for i,o in enumerate(O['crowd']):
        if 'z0' not in o: o['z0']=o.location.z; o['r0']=o.rotation_euler.z
        o.location.z=o['z0']+hop*abs(sin(t*f*(.8+.05*(i%7))+i*1.7)); o.rotation_euler.z=o['r0']+.10*sin(t*2.1+i)
def shake(t,t0,a=.09,k=6): return V((0,0,0)) if t<t0 else V((sin(t*71),0,cos(t*83+1)))*a*exp(-k*(t-t0))
def aim():
    for o,r in PUFFS: o.rotation_quaternion=(cam.location-o.matrix_world.translation).to_track_quat('Z','Y')@Quaternion((0,0,1),r)
