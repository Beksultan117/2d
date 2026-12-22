import bpy,bmesh,math,random,sys,os,time
import numpy as np
from math import sin,cos,pi,exp,sqrt,atan2,radians as rad
from mathutils import Vector as V,Matrix,Euler,Quaternion,noise as mnoise
from mathutils.bvhtree import BVHTree
import warnings; warnings.filterwarnings('ignore')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; ROOT=sc.collection; TEX=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'tex',''); FPS=24
CUR=[ROOT]; COLS={}
def use(name):
    if name not in COLS: c=bpy.data.collections.new(name); ROOT.children.link(c); COLS[name]=c
    CUR[0]=COLS[name]; return COLS[name]
def show(*names):
    for n,c in COLS.items():
        h=n not in names
        if c.hide_render!=h: c.hide_render=h
# ------------------------------------------------ colour / materials
def lin(h,a=1):
    if not isinstance(h,str): return tuple(h)+((a,) if len(h)==3 else ())
    h=h.lstrip('#'); return tuple((lambda c: c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))+(a,)
IM={}
def img(n,data=False):
    k=(n,data)
    if k not in IM:
        i=bpy.data.images.load(TEX+n,check_existing=False); i.colorspace_settings.name='Non-Color' if data else 'sRGB'; IM[k]=i
    return IM[k]
MC={}
def mat(col='#cccccc',r=.6,metal=0,sss=0,ssc=.03,ssr=(1,.45,.25),em=0,emc=None,alpha=1,coat=0,cr=.15,sheen=0,tex=None,tint=None,bump=None,noise=None,rand=None,gradz=None,spots=None,spec=.5,uniq=None,vis=True):
    """tex=(img,scale,'box'|'uv')  bump=(img,scale,map,strength,dist)  noise=(scale,color2,amount)  rand=(color2) per-object random mix
       gradz=(z0,z1,color2) object z blend  spots=[((x,y,z),radius,color,amt)]"""
    k=repr((col,r,metal,sss,ssc,ssr,em,emc,alpha,coat,cr,sheen,tex,tint,bump,noise,rand,gradz,spots,spec,uniq))
    if k in MC: return MC[k]
    m=bpy.data.materials.new('m'); m.use_nodes=True; T=m.node_tree; N=T.nodes; L=T.links.new; b=N['Principled BSDF']; I=b.inputs
    I['Base Color'].default_value=lin(col); I['Roughness'].default_value=r; I['Metallic'].default_value=metal; I['Alpha'].default_value=alpha; I['Specular IOR Level'].default_value=spec
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=ssr; I['Subsurface Scale'].default_value=ssc; b.subsurface_method='RANDOM_WALK'
    if coat: I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=cr
    if sheen: I['Sheen Weight'].default_value=sheen; I['Sheen Roughness'].default_value=.4
    if em: I['Emission Color'].default_value=lin(emc or col); I['Emission Strength'].default_value=em
    m.cycles.emission_sampling='NONE'
    def coord(mode,s):
        tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); s=s if isinstance(s,(tuple,list)) else (s,s,s); mp.inputs['Scale'].default_value=s; L(tc.outputs['UV' if mode=='uv' else 'Object'],mp.inputs['Vector']); return mp.outputs['Vector']
    def itex(im,s,mode,data):
        t=N.new('ShaderNodeTexImage'); t.image=img(im,data)
        if mode=='box': t.projection='BOX'; t.projection_blend=.15
        L(coord(mode,s),t.inputs['Vector']); return t
    out=None
    def mix(a,bc,fac,blend='MIX'):
        x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type=blend; x.clamp_factor=True
        x.inputs[6].default_value=lin(col)
        if a is not None: L(a,x.inputs[6])
        if isinstance(bc,(str,tuple)): x.inputs[7].default_value=lin(bc)
        else: L(bc,x.inputs[7])
        if isinstance(fac,(int,float)): x.inputs[0].default_value=fac
        else: L(fac,x.inputs[0])
        return x.outputs[2]
    if tex:
        t=itex(tex[0],tex[1],tex[2],False); out=t.outputs['Color']
        if tint: out=mix(out,tint,1.0,'MULTIPLY')
    if noise:
        t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=noise[0]; t.inputs['Detail'].default_value=2; tc=N.new('ShaderNodeTexCoord'); L(tc.outputs['Object'],t.inputs['Vector']); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.35; mr.inputs[2].default_value=.65; mr.inputs[4].default_value=noise[2]; L(t.outputs['Fac'],mr.inputs[0]); out=mix(out,noise[1],mr.outputs[0])
    if rand:
        oi=N.new('ShaderNodeObjectInfo'); out=mix(out,rand,oi.outputs['Random'])
    if gradz:
        tc=N.new('ShaderNodeTexCoord'); sx=N.new('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sx.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=gradz[0]; mr.inputs[2].default_value=gradz[1]; mr.interpolation_type='SMOOTHSTEP'; L(sx.outputs[2],mr.inputs[0]); out=mix(out,gradz[2],mr.outputs[0])
    for s in(spots or []):
        tc=N.new('ShaderNodeTexCoord'); vm=N.new('ShaderNodeVectorMath'); vm.operation='DISTANCE'; vm.inputs[1].default_value=s[0]; L(tc.outputs['Object'],vm.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs[1].default_value=0; mr.inputs[2].default_value=s[1]; mr.inputs[3].default_value=s[3]; mr.inputs[4].default_value=0; L(vm.outputs['Value'],mr.inputs[0]); out=mix(out,s[2],mr.outputs[0])
    if out is not None:
        L(out,I['Base Color'])
        if em and emc is None: L(out,I['Emission Color'])
    if bump:
        t=itex(bump[0],bump[1],bump[2],True); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump[3]; bp.inputs['Distance'].default_value=bump[4]; L(t.outputs['Color'],bp.inputs['Height']); L(bp.outputs['Normal'],I['Normal'])
    MC[k]=m; m['k']=1; return m
def bsdf(m): return m.node_tree.nodes['Principled BSDF'].inputs
def glow(c,s=5,sample=False,cam=None):
    k=('g',c,s,sample)
    if k in MC: return MC[k]
    m=bpy.data.materials.new('g'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); e=n.nodes.new('ShaderNodeEmission'); e.name='E'; e.inputs[0].default_value=lin(c); e.inputs[1].default_value=s; o=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0],o.inputs[0])
    m.cycles.emission_sampling='AUTO' if sample else 'NONE'; MC[k]=m; return m
# ------------------------------------------------ objects
def link(o,p=None,loc=(0,0,0),rot=(0,0,0),scl=None):
    CUR[0].objects.link(o); o.parent=p; o.location=loc; o.rotation_euler=rot
    if scl is not None: o.scale=scl if isinstance(scl,(tuple,list)) else (scl,)*3
    return o
def empty(p=None,loc=(0,0,0),rot=(0,0,0),scl=None): return link(bpy.data.objects.new('e',None),p,loc,rot,scl)
def mesh_from(bm,m,smooth=True):
    me=bpy.data.meshes.new('x'); bm.to_mesh(me); bm.free(); me.materials.append(m)
    if smooth and len(me.polygons): me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return me
def obj(me,p=None,loc=(0,0,0),rot=(0,0,0),scl=None): return link(bpy.data.objects.new('x',me),p,loc,rot,scl)
def pymesh(vs,fs,m,smooth=True,uvs=None):
    me=bpy.data.meshes.new('x'); me.from_pydata([tuple(v) for v in vs],[],fs); me.materials.append(m)
    if smooth and fs: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if uvs is not None:
        l=me.uv_layers.new(name='UVMap'); idx=np.zeros(len(me.loops),int); me.loops.foreach_get('vertex_index',idx); l.data.foreach_set('uv',np.asarray(uvs,'f4')[idx].ravel())
    return me
def rbox(p,s,r,m,loc=(0,0,0),rot=(0,0,0),taper=1,seg=3,scl=None):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=V((v.co.x*s[0],v.co.y*s[1],v.co.z*s[2]))
    r=min(r,min(s)*.495)
    if r>0: bmesh.ops.bevel(bm,geom=bm.edges[:]+bm.verts[:],offset=r,segments=seg,profile=.5,affect='EDGES')
    if taper!=1:
        for v in bm.verts: k=v.co.z/s[2]+.5; f=1+(taper-1)*k; v.co.x*=f; v.co.y*=f
    return obj(mesh_from(bm,m),p,loc,rot,scl)
def ball(p,r,m,loc=(0,0,0),scl=None,seg=24,rot=(0,0,0)):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=max(6,seg//2+2),radius=r); return obj(mesh_from(bm,m),p,loc,rot,scl)
def cyl(p,r1,r2,h,m,loc=(0,0,0),rot=(0,0,0),seg=28,bev=.01,cap=True):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=cap,segments=seg,radius1=r1,radius2=r2,depth=h)
    if bev and cap: bmesh.ops.bevel(bm,geom=[e for e in bm.edges if abs(e.verts[0].co.z-e.verts[1].co.z)<1e-6],offset=bev,segments=3,affect='EDGES')
    return obj(mesh_from(bm,m),p,loc,rot)
def torus(p,R,r,m,loc=(0,0,0),rot=(0,0,0),scl=None,n=40,k=12):
    vs=[];fs=[];uv=[]
    for i in range(n):
        a=i/n*2*pi
        for j in range(k): b=j/k*2*pi; vs.append(((R+r*cos(b))*cos(a),(R+r*cos(b))*sin(a),r*sin(b)))
    for i in range(n):
        for j in range(k): fs.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k))
    return obj(pymesh(vs,fs,m),p,loc,rot,scl)
def cat(pts,n):
    """catmull-rom resample"""
    P=[np.array(p,float) for p in pts]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    S=len(P)-3
    for i in range(n+1):
        t=i/n*S; k=min(int(t),S-1); u=t-k; a,b,c,d=P[k:k+4]; o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return o
def lathe(p,prof,m,seg=48,n=40,loc=(0,0,0),rot=(0,0,0),sy=1,uvs=1.0,fn=None,smooth=True):
    q=cat(prof,n) if n else [np.array(x,float) for x in prof]; vs=[];uv=[];fs=[]
    rm=max(x[0] for x in q)
    for i,(r,z) in enumerate(q):
        for j in range(seg+1):
            a=j/seg*2*pi; co=[r*cos(a),r*sin(a)*sy,z]
            if fn: co=fn(co,a,i/len(q))
            vs.append(co); uv.append((a*rm*uvs,z*uvs))
    w=seg+1
    for i in range(len(q)-1):
        for j in range(seg): fs.append((i*w+j,i*w+j+1,(i+1)*w+j+1,(i+1)*w+j))
    return obj(pymesh(vs,fs,m,smooth,uv),p,loc,rot)
def tube(p,pts,r,m,radii=None,cyc=False,loc=(0,0,0),rot=(0,0,0),res=8,bev=4,tilt=None,flat=None,caps=True):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.resolution_u=res; c.use_fill_caps=caps
    if flat: c.extrude=flat[0]; c.bevel_depth=flat[1]; c.bevel_resolution=2
    else: c.bevel_depth=r; c.bevel_resolution=bev
    s=c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1); s.use_cyclic_u=cyc
    for i,q in enumerate(pts):
        b=s.bezier_points[i]; b.co=q; b.handle_left_type=b.handle_right_type='AUTO'; b.radius=radii[i] if radii else 1
        if tilt is not None: b.tilt=tilt if isinstance(tilt,(int,float)) else tilt[i]
    c.materials.append(m); return link(bpy.data.objects.new('c',c),p,loc,rot)
def setpts(o,pts,radii=None):
    s=o.data.splines[0]
    for i,q in enumerate(pts):
        b=s.bezier_points[i]; b.co=q; b.handle_left_type=b.handle_right_type='AUTO'
        if radii: b.radius=radii[i]
def noisy(me,amp,freq,seed=0,oct=3):
    for v in me.vertices:
        n=v.normal if hasattr(v,'normal') else v.co.normalized(); v.co=v.co+n*amp*(mnoise.fractal(v.co*freq+V((seed*7.1,seed*3.3,seed)),1.0,2.0,oct))
    me.update()
def ico(p,r,m,sub=4,loc=(0,0,0),scl=None,amp=0,freq=4,seed=0,fn=None):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=r); me=mesh_from(bm,m)
    if fn:
        for v in me.vertices: v.co=fn(v.co.copy())
        me.update()
    if amp: noisy(me,amp,freq,seed)
    return obj(me,p,loc,(0,0,0),scl)
FONT={}
def font(f):
    if f not in FONT: FONT[f]=bpy.data.fonts.load(f)
    return FONT[f]
def text(p,s,size,m,loc,rot=(pi/2,0,0),ext=.01,bev=.004,f='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',sp=1):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.font=font(f); c.extrude=ext; c.bevel_depth=bev; c.bevel_resolution=2; c.space_character=sp; c.materials.append(m); return link(bpy.data.objects.new('t',c),p,loc,rot)
def light(kind,loc,e,c='#ffffff',size=.3,target=None,p=None,spot=None,sy=None):
    l=bpy.data.lights.new('l',kind); l.energy=e; l.color=lin(c)[:3]
    if kind=='AREA':
        l.size=size
        if sy: l.shape='RECTANGLE'; l.size_y=sy
    elif kind=='SUN': l.angle=size
    else: l.shadow_soft_size=size
    if kind=='SPOT': l.spot_size=spot or 1; l.spot_blend=.6
    o=link(bpy.data.objects.new('l',l),p,loc)
    if target is not None: o.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def lcol(o,c): o.data.color=lin(c)[:3]
def hide(o,h=True):
    o.hide_render=h
    for c in o.children_recursive: c.hide_render=h
# many small moving bits in a single mesh
class Bits:
    def __init__(s,n,m,sub=1,p=None):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); bm.verts.ensure_lookup_table(); s.b=np.array([v.co[:] for v in bm.verts],'f4'); f=[[v.index for v in q.verts] for q in bm.faces]; bm.free(); k=len(s.b); s.n=n; s.k=k
        me=pymesh(np.zeros((n*k,3)),[[i*k+a for a in q] for i in range(n) for q in f],m); s.o=obj(me,p)
    def set(s,pos,r,sc=None):
        pos=np.asarray(pos,'f4'); r=np.asarray(r,'f4').reshape(-1,1,1) if np.ndim(r) else r
        q=s.b[None]*(1 if sc is None else np.asarray(sc,'f4')[None,None] if np.ndim(sc)==1 else np.asarray(sc,'f4')[:,None]); a=(pos[:,None]+q*r).astype('f4'); s.o.data.vertices.foreach_set('co',a.ravel()); s.o.data.update()
# ------------------------------------------------ animation maths
def cl(x,a=0.,b=1.): return a if x<a else b if x>b else x
def sm(t,a,b): k=cl((t-a)/(b-a)); return k*k*(3-2*k)
def smr(t,a,b): k=cl((t-a)/(b-a)); return k*k*k*(k*(k*6-15)+10)
def lp(a,b,k): return a+(b-a)*k
def E(k,e):
    k=cl(k)
    if e=='io': return k*k*(3-2*k)
    if e=='o': return 1-(1-k)**3
    if e=='i': return k**3
    if e=='lin': return k
    if e=='back': return 1+2.6*(k-1)**3+1.6*(k-1)**2
    if e=='bk': return 1+3.6*(k-1)**3+2.6*(k-1)**2
    if e=='el': return 1-exp(-6*k)*cos(k*11)*(1-k) if k<1 else 1
    if e=='bo':
        n=7.5625; d=2.75
        if k<1/d: return n*k*k
        if k<2/d: k-=1.5/d; return n*k*k+.75
        if k<2.5/d: k-=2.25/d; return n*k*k+.9375
        k-=2.625/d; return n*k*k+.984375
    if e=='hold': return 0 if k<1 else 1
def K(t,*ks):
    """keys: (time,value[,ease into this key])"""
    if t<=ks[0][0]: return ks[0][1]
    for a,b in zip(ks,ks[1:]):
        if t<=b[0]:
            k=E((t-a[0])/(b[0]-a[0]),b[2] if len(b)>2 else 'io'); A,B=a[1],b[1]
            return tuple(x+(y-x)*k for x,y in zip(A,B)) if isinstance(A,(tuple,list)) else A+(B-A)*k
    return ks[-1][1]
def lag(f,t,w=13.,z=.32,T=.9,n=40):
    """value of a damped spring chasing f"""
    dt=T/n; x=f(t-T); v=0.
    for i in range(n):
        g=f(t-T+(i+.5)*dt); a=w*w*(g-x)-2*z*w*v; v+=a*dt; x+=v*dt
    return x
def wob(t,f=1.,s=0.): return (sin(t*f*2.1+s)+.6*sin(t*f*3.7+s*1.7+1)+.35*sin(t*f*6.1+s*.6+2))/1.95
def blinkf(t,times,d=.11):
    for b in times:
        if b<=t<b+d: return True
    return False
def ik(a,t,l1,l2,pole):
    a,t,pole=V(a),V(t),V(pole); d=t-a; L=max(1e-5,d.length); k=min(L,(l1+l2)*.999); c=(l1*l1-l2*l2+k*k)/(2*k); h=sqrt(max(0,l1*l1-c*c)); u=d/L; n=pole-u*pole.dot(u); n=n.normalized() if n.length>1e-6 else V((0,0,-1)); s=L/k
    return a+u*c*s+n*h
def aimq(d,up='Y'): return V(d).to_track_quat('Z',up)
# ------------------------------------------------ camera
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); ROOT.objects.link(cam); sc.camera=cam; cd.sensor_fit='VERTICAL'; cd.sensor_height=24; cd.dof.use_dof=True; cd.clip_start=.01; cd.clip_end=200; cam.rotation_mode='QUATERNION'
def camera(p,tg,lens=35,f=1.4,t=0,hand=.5,roll=0,foc=None):
    p=V(p); tg=V(tg); d0=(tg-p).length; h=hand*.006*d0
    tg=tg+V((wob(t,.55,1)*h,0,wob(t,.5,5)*h)); p=p+V((wob(t,.4,9)*h*.7,0,wob(t,.45,3)*h*.7)); d=tg-p; cam.location=p; cam.rotation_quaternion=d.to_track_quat('-Z','Y')@Quaternion((0,0,1),roll+wob(t,.35,7)*.004*hand); cd.lens=lens; cd.dof.focus_distance=(V(foc)-p).dot(d.normalized()) if foc is not None else d.length; cd.dof.aperture_fstop=f
# ------------------------------------------------ render setup
def setup(W,H,spp,th,exposure=0.,look='AgX - Medium High Contrast',bloom=.35):
    r=sc.render; r.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.05; c.adaptive_min_samples=max(4,spp//2); c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='FAST'; c.denoising_quality='BALANCED'
    c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=2; c.transmission_bounces=2; c.transparent_max_bounces=32; c.sample_clamp_indirect=2.5; c.sample_clamp_direct=10; c.caustics_reflective=c.caustics_refractive=False; c.use_light_tree=True; c.use_fast_gi=True; c.fast_gi_method='REPLACE'; c.ao_bounces_render=1
    r.use_persistent_data=True; r.threads_mode='FIXED'; r.threads=th; r.resolution_x=W; r.resolution_y=H; r.resolution_percentage=100; r.film_transparent=False
    sc.view_settings.view_transform='AgX'; sc.view_settings.look=look; sc.view_settings.exposure=exposure
    r.image_settings.file_format='PNG'; r.image_settings.color_depth='8'; r.image_settings.compression=30
    if bloom:
        g=bpy.data.node_groups.new('comp','CompositorNodeTree'); sc.compositing_node_group=g; g.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor'); a=g.nodes.new('CompositorNodeRLayers'); b=g.nodes.new('CompositorNodeGlare'); o=g.nodes.new('NodeGroupOutput'); i=b.inputs; i['Type'].default_value='Bloom'; i['Quality'].default_value='Medium'; i['Threshold'].default_value=1.1; i['Smoothness'].default_value=.4; i['Strength'].default_value=bloom; i['Size'].default_value=.62; i['Clamp'].default_value=True; i['Maximum'].default_value=12; g.links.new(a.outputs['Image'],b.inputs['Image']); g.links.new(b.outputs['Image'],o.inputs[0])
def world(c,s):
    w=sc.world or bpy.data.worlds.new('w'); sc.world=w; w.light_settings.distance=2.0; w.light_settings.ao_factor=.75; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=lin(c); b.inputs[1].default_value=s
def render(fn): sc.render.filepath=fn; bpy.ops.render.render(write_still=True)
