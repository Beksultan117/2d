# python scene.py OUT FRAMES WIDTH SAMPLES THREADS     film: python scene.py fr "range(0,326)" 720 8 4     (frames that already exist are skipped)
import bpy,bmesh,math,random,sys,os,time,json
import numpy as np
from mathutils import Vector as V,Matrix,Euler,Quaternion
A=sys.argv[1:]; OUT=A[0]; FR=eval(A[1]); W=int(A[2]); SPP=int(A[3]); TH=int(A[4])
FPS=24; HERE=os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; COL=sc.collection
# ---------- materials
def srgb(h): h=h.lstrip('#'); h=h if len(h)==6 else ''.join(c*2 for c in h); return tuple(((int(h[i:i+2],16)/255)**2.2) for i in(0,2,4))+(1,)
MC={}
def mat(c,r=.6,sss=0,em=0,met=0,alpha=1,bump=0,bs=30,sheen=0):
    k=(c,r,sss,em,met,alpha,bump,bs,sheen)
    if k in MC: return MC[k]
    m=bpy.data.materials.new('m'); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; I=b.inputs
    I['Base Color'].default_value=srgb(c); I['Roughness'].default_value=r; I['Metallic'].default_value=met; I['Alpha'].default_value=alpha
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(.12,.05,.03); I['Subsurface Scale'].default_value=.6
    if em: I['Emission Color'].default_value=srgb(c); I['Emission Strength'].default_value=em
    if sheen: I['Sheen Weight'].default_value=sheen
    if bump:
        t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=bs; t.inputs['Detail'].default_value=3; tc=n.nodes.new('ShaderNodeTexCoord'); n.links.new(tc.outputs['Object'],t.inputs['Vector']); bp=n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.03; n.links.new(t.outputs['Fac'],bp.inputs['Height']); n.links.new(bp.outputs['Normal'],I['Normal'])
    MC[k]=m; return m
def glow(c,s=6,nee=False):
    k=('g',c,s)
    if k in MC: return MC[k]
    m=bpy.data.materials.new('g'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); e=n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=srgb(c); e.inputs[1].default_value=s; o=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0],o.inputs[0])
    if not nee: m.cycles.emission_sampling='NONE'
    MC[k]=m; return m
# ---------- mesh helpers
def link(o,p=None,loc=(0,0,0),rot=(0,0,0)):
    COL.objects.link(o); o.parent=p; o.location=loc; o.rotation_euler=rot; return o
def empty(p=None,loc=(0,0,0),rot=(0,0,0)): return link(bpy.data.objects.new('e',None),p,loc,rot)
def frombm(bm,m,p,loc,rot,sm=True):
    me=bpy.data.meshes.new('x'); bm.to_mesh(me); bm.free(); me.materials.append(m)
    if sm: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return link(bpy.data.objects.new('x',me),p,loc,rot)
def rbox(p,s,r,m,loc=(0,0,0),rot=(0,0,0),taper=1,seg=5,sub=0):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=V((v.co.x*s[0],v.co.y*s[1],v.co.z*s[2]))
    bmesh.ops.bevel(bm,geom=bm.edges[:]+bm.verts[:],offset=min(r,min(s)*.495),segments=seg,profile=.5,affect='EDGES')
    if taper!=1:
        for v in bm.verts: k=(v.co.z/s[2]+.5); f=1+(taper-1)*k; v.co.x*=f; v.co.y*=f
    o=frombm(bm,m,p,loc,rot)
    if sub: md=o.modifiers.new('s','SUBSURF'); md.levels=md.render_levels=sub
    return o
def ball(p,r,m,loc=(0,0,0),sc=(1,1,1),seg=24):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2+2,radius=r); o=frombm(bm,m,p,loc,(0,0,0)); o.scale=sc; return o
def cyl(p,r1,r2,h,m,loc=(0,0,0),rot=(0,0,0),seg=28,bev=.02):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r1,radius2=r2,depth=h)
    if bev: bmesh.ops.bevel(bm,geom=[e for e in bm.edges if abs(e.verts[0].co.z-e.verts[1].co.z)<1e-5],offset=bev,segments=3,affect='EDGES')
    return frombm(bm,m,p,loc,rot)
def tube(p,pts,r,m,radii=None,cyclic=False,extr=0,loc=(0,0,0),rot=(0,0,0),res=10):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=5; c.resolution_u=res; c.use_fill_caps=True; c.extrude=extr
    s=c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1); s.use_cyclic_u=cyclic
    for i,q in enumerate(pts): b=s.bezier_points[i]; b.co=q; b.handle_left_type=b.handle_right_type='AUTO'; b.radius=radii[i] if radii else 1
    c.materials.append(m); return link(bpy.data.objects.new('c',c),p,loc,rot)
def setpts(o,pts,radii=None):
    for i,q in enumerate(pts): b=o.data.splines[0].bezier_points[i]; b.co=q; b.handle_left_type=b.handle_right_type='AUTO'
def text(p,s,size,m,loc,rot=(math.pi/2,0,0),ext=.02,bev=.02,outline=False):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.font=bpy.data.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',check_existing=True)
    if outline: c.fill_mode='NONE'; c.bevel_depth=bev
    else: c.extrude=ext; c.bevel_depth=bev*.4
    c.materials.append(m); return link(bpy.data.objects.new('t',c),p,loc,rot)
def light(kind,loc,e,c,size=.3,p=None,target=None):
    l=bpy.data.lights.new('l',kind); l.energy=e; l.color=srgb(c)[:3]
    if kind=='AREA': l.size=size
    else: l.shadow_soft_size=size
    o=link(bpy.data.objects.new('l',l),p,loc)
    if target: o.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler()
    return o
R=random.Random(7)
# ---------- people
def hand(p,skin,mir=1):
    h=empty(p); g=[]
    ball(h,.115,skin,(0,0,-.07),(1,.72,1.05)); 
    for i in range(4):
        f=empty(h,((-.075+.05*i)*mir,0,-.15)); ln=[.075,.095,.09,.07][i]; tube(f,[(0,0,0),(0,0,-ln)],.034,skin); g.append(f); e=empty(f,(0,0,-ln)); ball(f,.034,skin,(0,0,-ln)); tube(e,[(0,0,0),(0,0,-ln*.7)],.032,skin); ball(e,.032,skin,(0,0,-ln*.7)); g.append(e)
    t=empty(h,(-.1*mir,-.02,-.05)); tube(t,[(0,0,.02),(0,0,-.1)],.038,skin); ball(t,.038,skin,(0,0,-.1)); h['m']=mir; return h,g,t
def grip(H,c,sp=0):
    h,g,t=H; m=h['m']
    for i in range(4): g[i*2].rotation_euler=(-c*1.5,(i-1.5)*sp*.3*m*-1,0); g[i*2+1].rotation_euler=(-c*1.6,0,0)
    t.rotation_euler=(-c*.9,.75*m*(1-.5*c),0)
class P:
    def __init__(s,skin,coat,leg,shoe,glove,fat=1,santa=False):
        s.root=empty(); s.b=empty(s.root); s.fat=fat; s.santa=santa
        sk=mat(skin,.5,.25); s.skm=sk; ct=mat(coat,.75,0,bump=.25,bs=60,sheen=.3); lg=mat(leg,.85,bump=.2,bs=90); sh=mat(shoe,.55); gl=mat(glove,.7,.0 if santa else .25)
        bw=.98*fat; s.bw=bw
        s.torso=rbox(s.b,(bw,.72*fat**.5,1.05),.33,ct,(0,0,1.12),taper=.8,seg=8)
        s.arm=[tube(s.b,[(0,0,0),(0,0,-.3),(0,0,-.6)],.15,ct,[1.12,1.05,.86]) for _ in(0,1)]; s.shb=[ball(s.b,.168,ct) for _ in(0,1)]
        s.cuff=[cyl(s.b,.14,.14,.09,mat('#f7f2ea',.95,bump=1,bs=40) if santa else ct,seg=24,bev=.035) for _ in(0,1)]
        s.hand=[hand(s.b,gl,1),hand(s.b,gl,-1)]
        s.leg=[tube(s.root,[(0,0,.7),(0,0,.4),(0,0,.12)],.17,lg,[1.1,1,.95]) for _ in(0,1)]
        s.shoe=[]
        for i in(0,1): e=empty(s.root); rbox(e,(.31,.52,.22),.1,sh,(0,-.09,.13)); rbox(e,(.34,.56,.08),.035,mat('#efe6da',.6) if not santa else mat('#2a2024',.5),(0,-.09,.04)); s.shoe.append(e)
        H=s.h=empty(s.b,(0,0,1.62)); s.head=rbox(H,(.98,.86,1.02),.3,sk,(0,0,.5),taper=.97,seg=9)
        for x in(-1,1): ball(H,.13,sk,(x*.5,.04,.42),(.55,.8,1.1)); ball(H,.07,mat('#e8805a',.6,.2),(x*.55,-.02,.42),(.4,.8,1.1))
        s.eye=[];s.pup=[];s.brow=[];s.lid=[]
        for x in(-1,1):
            e=empty(H,(x*.215,-.425,.6)); rbox(e,(.32,.25,.25),.12,mat('#fbf6ec',.25),seg=7).scale=(1,.42,1); q=empty(e,(0,-.052,0)); ball(q,.07,mat('#0c0a0c',.15),(0,0,0),(.86,.25,1.12)); ball(q,.019,glow('#ffffff',2.2),(-.018,-.022,.03),(1,.5,1)); s.eye.append(e); s.pup.append(q)
            l=empty(H,(x*.215,-.44,.6)); tube(l,[(-.13,0,.0),(0,-.03,-.045),(.13,0,0)],.02,mat('#3a1a14',.6)); s.lid.append(l)
            b=empty(H,(x*.22,-.455,.81)); rbox(b,(.27,.07,.07),.034,mat('#f7f2ea',.9) if santa else mat('#33160e',.7)); s.brow.append(b)
        s.nose=ball(H,.095,mat('#ee6a3c' if not santa else '#e8503c',.45,.3),(0,-.48,.44),(1.05,.85,.85))
        s.my=-.43 if not santa else -.585; s.mz=.215 if not santa else .19
        M=s.m=empty(H,(0,s.my,s.mz)); s.mb=empty(M); rbox(s.mb,(.36,.3,.3),.125,mat('#6a0c0c',.6),seg=6).scale=(1,.3,1); s.teeth=rbox(M,(.24,.05,.055),.025,mat('#fff8ec',.3),(0,-.035,.1)); s.tong=ball(M,.09,mat('#e84a4a',.4,.2),(0,-.025,-.1),(1.1,.4,.5))
        s.sm=tube(H,[(-.15,s.my-.02,s.mz+.04),(0,s.my-.035,s.mz-.03),(.15,s.my-.02,s.mz+.04)],.02,mat('#4a1010',.6))
    def pose(s,x=0,y=0,z=0,yaw=0,lean=0,tilt=0,hy=0,hp=0,hr=0,L=None,R=None,Lb=(0.12,.05,0),Rb=(-.12,.05,0),Lc=.25,Rc=.25,Ls=.3,Rs=.3,Lr=0,Rr=0,fL=(.22,0,0),fR=(-.22,0,0),hip=.72,brow='up',eye=1,px=0,pz=0,mo=0,mw=1,smile=1,shut=False,sq=1,bz=0,knee=0):
        s.root.location=(x,y,z); s.root.rotation_euler=(0,0,yaw); s.b.location=(0,0,bz); s.b.rotation_euler=(lean,tilt,0); s.b.scale=(1+(1-sq)*.5,1+(1-sq)*.5,sq); s.h.rotation_euler=(hp,hr,hy)
        L=L or (.66*s.fat,-.05,.75); R=R or (-.66*s.fat,-.05,.75)
        for i,(t,bn,c,sp,ro) in enumerate(((L,Lb,Lc,Ls,Lr),(R,Rb,Rc,Rs,Rr))):
            sx=1 if i==0 else -1; a=V((sx*.37*s.fat,0,1.45)); t=V(t); m=(a+t)/2+V(bn); setpts(s.arm[i],[a,m,t]); s.shb[i].location=a; d=(t-m).normalized(); q=(-d).to_track_quat('Z','Y'); s.cuff[i].location=t; s.cuff[i].rotation_mode='QUATERNION'; s.cuff[i].rotation_quaternion=q
            H=s.hand[i]; H[0].location=t+d*.03; H[0].rotation_mode='QUATERNION'; H[0].rotation_quaternion=q@Quaternion((0,0,1),ro); grip(H,c,sp)
        for i,f in enumerate((fL,fR)):
            sx=1 if i==0 else -1; a=V((sx*.21,0,hip+bz)); f=V(f); an=f+V((0,.02,.2)); m=(a+an)/2+V((0,-knee-.02,knee*.6)); setpts(s.leg[i],[a,m,an]); s.shoe[i].location=f
        for i in(0,1):
            sx=-1 if i==0 else 1
            s.eye[i].scale=(1,1,max(.05,eye)); s.eye[i].hide_render=False
            for c in s.eye[i].children_recursive: c.hide_render=shut
            for c in s.lid[i].children: c.hide_render=not shut
            s.pup[i].location=(px*.075,-.052,pz*.05)
            dz,ro={'up':(.0,sx*.12),'sad':(.0,sx*.36),'mad':(-.03,-sx*.36),'flat':(0,0),'wow':(.03,sx*.2)}[brow]; s.brow[i].location.z=.81+dz; s.brow[i].rotation_euler=(0,ro,0)
        op=mo>.04
        for c in s.mb.children: c.hide_render=not op
        s.teeth.hide_render=not op; s.tong.hide_render=not(op and mo>.35); s.sm.hide_render=op
        k=.28+.95*mo; s.mb.scale=(mw,1,k); s.teeth.location.z=.15*k-.05; s.teeth.scale=(mw,1,min(1,k*1.3)); s.tong.location.z=-.15*k+.045
        s.sm.scale=(1,1,smile if abs(smile)>.05 else .05); s.sm.location.z=0 if smile>0 else (s.mz*2+.01)
man=P('#f2a56a','#d99a1c','#2c3350','#f2ede4','#f2a56a')
# puffer rings, zip, collar, scarf, beanie
ct=mat('#d99a1c',.75,0,bump=.25,bs=60,sheen=.3)
for i,(z,w) in enumerate(((.74,1.03),(.98,1.0),(1.22,.95),(1.44,.86))): rbox(man.b,(w+.03,.8-.03*i,.255),.12,ct,(0,0,z),seg=6)
rbox(man.b,(.035,.03,.86),.012,mat('#2a2230',.4),(0,-.41,1.08)); rbox(man.b,(.06,.05,.12),.022,mat('#efe6da',.3,met=.3),(0,-.43,1.42))
sf=mat('#1f8a78',.95,bump=.8,bs=45); tube(man.b,[(.36,0,1.62),(0,-.36,1.6),(-.36,0,1.62),(0,.34,1.66)],.12,sf,cyclic=True); rbox(man.b,(.22,.1,.5),.045,sf,(.2,-.45,1.38),(0,.12,0)); [rbox(man.b,(.225,.105,.05),.02,mat('#f4e6c8',.95),(.2+.015*k,-.45,1.3-.1*k),(0,.12,0)) for k in(0,1)]
bn=mat('#c23a30',.95,bump=.9,bs=42); rbox(man.h,(1.03,.93,.62),.3,bn,(0,.01,1.08),seg=9); rbox(man.h,(1.1,1.0,.22),.1,mat('#efe2cc',.95,bump=.9,bs=42),(0,0,1.0),seg=6); ball(man.h,.2,mat('#efe2cc',1,bump=1,bs=30),(0,0,1.5))
hr=mat('#3a1a0e',.7); 
for x in(-1,1): rbox(man.h,(.12,.3,.32),.055,hr,(x*.47,-.12,.72))
phone=empty(man.hand[1][0],(0,-.215,-.2),(1.25,0,0)); rbox(phone,(.22,.035,.42),.03,mat('#17161c',.25)); rbox(phone,(.19,.01,.38),.004,glow('#8fd0ff',1.6),(0,-.018,0))
# ---- Ayaz ata
aya=P('#f0a070','#2a5cc0','#f3e6dc','#efe9e0','#c8362e',1.18,True); fur=mat('#f7f2ea',.98,.05,bump=1.0,bs=38)
rbox(aya.b,(.17,.09,1.0),.04,fur,(0,-.41,1.1)); rbox(aya.b,(1.24,.88,.2),.09,fur,(0,0,.66),seg=6); tube(aya.b,[(.4,0,1.62),(0,-.36,1.6),(-.4,0,1.62),(0,.34,1.64)],.15,fur,cyclic=True)
for z in(1.0,1.25): 
    for x in(-.33,.33):
        for a in range(3): rbox(aya.b,(.2,.02,.03),.008,mat('#ffe9a8',.4,em=.2),(x,-.44,z-.1),(0,a*math.pi/3,0))
for i in(0,1): [rbox(aya.shoe[i],(.5-.05*k,.56-.05*k,.17),.08,mat('#2348a0',.85,bump=.3,bs=60),(0,.03,.27+.13*k),(.1*(-1)**k,.12*(-1)**k,0),seg=6) for k in(0,1)]
bd=mat('#f8f4ee',.95,.08,bump=.6,bs=16); Hh=aya.h
for (x,y,z,r,sx,sz) in [(0,-.42,-.06,.3,1.05,1.0),(-.27,-.36,.05,.25,1,1.1),(.27,-.36,.05,.25,1,1.1),(-.44,-.22,.2,.17,1,1.3),(.44,-.22,.2,.17,1,1.3),(0,-.42,-.32,.25,1,1.15),(-.17,-.42,-.24,.22,1,1),(.17,-.42,-.24,.22,1,1),(0,-.4,-.55,.16,1,1.2)]: ball(Hh,r,bd,(x,y,z),(sx,.62,sz))
for x in(-1,1): 
    o=ball(Hh,.15,bd,(x*.15,-.55,.335),(1.35,.6,.62)); o.rotation_euler=(0,x*.3,0)
hb=mat('#2a5cc0',.75,0,bump=.25,bs=60,sheen=.3); rbox(Hh,(1.0,.9,.62),.32,hb,(0,.02,1.1),taper=.82,seg=9); rbox(Hh,(1.12,1.02,.24),.115,fur,(0,0,1.0),seg=6); ball(Hh,.17,fur,(0,.02,1.5))
for a in range(3): rbox(Hh,(.24,.02,.04),.01,mat('#ffe9a8',.4,em=.3),(0,-.47,1.24),(0,a*math.pi/3,0))
swM=mat('#a8dcff',.05,alpha=.8); sweat=[ball(Hh,.04,swM,(0,0,0),(1,.7,1.4)) for _ in range(3)]
roll=empty(aya.hand[0][0],(0,-.13,-.19),(0,math.pi/2,0)); wp=mat('#fffaf0',.95,.05); cyl(roll,.135,.135,.24,wp,bev=.015); cyl(roll,.045,.045,.245,mat('#a97a4a',.9),bev=0)
strip=tube(None,[(0,0,0),(0,0,-.2),(0,0,-.4),(0,0,-.6)],.0,wp,extr=.115); strip.data.twist_mode='Z_UP'
for _b in strip.data.splines[0].bezier_points: _b.tilt=math.pi/2
 
# ---------- set
gm=mat('#dfe8ff',.8,.12,bump=.7,bs=5)
bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=110,y_segments=70,size=1)
for v in bm.verts:
    x,y=v.co.x*20,v.co.y*11+4; z=.05*math.sin(x*1.1+y*.6)+.04*math.sin(x*2.3-y*1.7)+max(0,(y-2.6))*.06; 
    if y<2.2: z*=.4
    v.co=(x,y,z-.04)
frombm(bm,gm,None,(0,0,0),(0,0,0))
for i in range(26): ball(None,.25+R.random()*.35,gm,(R.uniform(-12,9),R.choice([R.uniform(2.9,4),R.uniform(-2.2,-1.9) if False else R.uniform(3,4.2)]),0),(1.5,1,.55),20)
# cottage
HX=3.4; wl=mat('#b8452c',.85,bump=.5,bs=12); rbox(None,(8.6,3,3.3),.08,wl,(HX,6.0,1.6))
for i in range(9): rbox(None,(8.7,.06,.045),.02,mat('#8e3322',.9),(HX,4.49,.25+i*.36))
rbox(None,(9.6,4.2,.42),.2,gm,(HX,5.9,3.45)); 
for i in range(22): 
    l=.12+R.random()*.32; cyl(None,.0,.045,l,mat('#cfe6ff',.1,alpha=.75),(HX-4.5+i*.42+R.random()*.1,3.86,3.26-l/2),seg=10,bev=0)
rf=rbox(None,(9.2,2.6,.3),.12,gm,(HX,5.2,4.15),(.62,0,0)); cyl(None,.32,.32,1.2,wl,(HX+2.6,6,4.9)); cyl(None,.38,.38,.2,gm,(HX+2.6,6,5.5))
wf=mat('#f3e4c8',.6)
for x in(1.4,3.8,6.4):
    rbox(None,(1.15,.1,1.3),.03,glow('#ffb347',1.7),(x,4.47,1.75))
    for dx in(-.6,0,.6): rbox(None,(.1,.16,1.42),.03,wf,(x+dx,4.42,1.75))
    for dz in(-.68,0,.68): rbox(None,(1.3,.16,.1),.03,wf,(x,4.42,1.75+dz))
    rbox(None,(1.45,.3,.16),.07,gm,(x,4.34,1.1)); tube(None,[(x-.32,4.35,2.75),(x,4.35,2.45),(x+.32,4.35,2.75)],.05,mat('#2f7a3c',.9),cyclic=False)
# back sky + skyline
sk=bpy.data.materials.new('sky'); sk.use_nodes=True; n=sk.node_tree; n.nodes.clear(); tc=n.nodes.new('ShaderNodeTexCoord'); sp=n.nodes.new('ShaderNodeSeparateXYZ'); cr=n.nodes.new('ShaderNodeValToRGB'); e=n.nodes.new('ShaderNodeEmission'); o=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(tc.outputs['Generated'],sp.inputs[0]); n.links.new(sp.outputs['Y'],cr.inputs[0]); n.links.new(cr.outputs[0],e.inputs[0]); n.links.new(e.outputs[0],o.inputs[0]); e.inputs[1].default_value=.9
cr.color_ramp.elements[0].position=.03; cr.color_ramp.elements[0].color=srgb('#8a4a78'); cr.color_ramp.elements[1].position=.75; cr.color_ramp.elements[1].color=srgb('#0c0f38'); q=cr.color_ramp.elements.new(.3); q.color=srgb('#37306e'); sk.cycles.emission_sampling='NONE'
bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=1,y_segments=1,size=1); 
for v in bm.verts: v.co=(v.co.x*45,v.co.y*13,0)
frombm(bm,sk,None,(0,26,12),(math.pi/2,0,0))
for i in range(150): ball(None,.03+R.random()**3*.06,glow('#fff4dc',3),(R.uniform(-28,28),25.5,R.uniform(5,22)),seg=8)
bd2=mat('#1c2452',.9,em=.55)
for i in range(16):
    x=-24+i*3.2+R.random(); h=3.5+R.random()*4.5; rbox(None,(2.9,2,h),.15,bd2,(x,17+R.random()*3,h/2)); y0=17-1.05
    for a in range(3):
        for b in range(int(h/1.1)):
            if R.random()<.6: rbox(None,(.45,.06,.6),.1,glow(R.choice(['#e8a840','#e8a840','#3f5aa8']),.9),(x-.85+a*.85,15.9,.9+b*1.1),seg=3)
# christmas tree
TX,TY=-2.75,2.7; lf=mat('#1f6b3c',.85,bump=.9,bs=14); cyl(None,.2,.2,.7,mat('#5a3420',.9),(TX,TY,.3)); bulbs=[]
for i in range(6):
    r=1.45-i*.21; z=.95+i*.58; N=13-i
    cyl(None,r*.82,r*.2,.85,lf,(TX,TY,z+.1),bev=.05)
    for k in range(N):
        a=k/N*6.283+i*.4; b=ball(None,.3-i*.025,lf,(TX+math.cos(a)*r*.82,TY+math.sin(a)*r*.82,z-.24),(1,1,.72),16); 
        if k%2==0: ball(None,.2-i*.018,gm,(TX+math.cos(a)*r*.84,TY+math.sin(a)*r*.84,z-.12),(1.1,1.1,.5),14)
        elif math.sin(a)<.45: bulbs.append(ball(None,.075,glow(['#ff4a3a','#ffd23a','#4ac8ff','#ff6ad0'][(k+i)%4],3.2),(TX+math.cos(a)*r*1.0,TY+math.sin(a)*r*1.0,z-.36),seg=14))
bm=bmesh.new(); vs=[bm.verts.new((math.sin(k*math.pi/5)*(.34 if k%2==0 else .15),0,math.cos(k*math.pi/5)*(.34 if k%2==0 else .15))) for k in range(10)]; bm.faces.new(vs); g=bmesh.ops.extrude_face_region(bm,geom=bm.faces[:]); bmesh.ops.translate(bm,verts=[v for v in g['geom'] if isinstance(v,bmesh.types.BMVert)],vec=(0,.12,0)); frombm(bm,glow('#ffd23a',3),None,(TX,TY-.05,4.55),(0,0,0),False)
for x,y,s,c,r2 in((-3.7,1.45,.62,'#d8402c','#ffe08a'),(-3.0,1.15,.48,'#e8b020','#c23a30'),(-1.75,1.35,.55,'#2f8a7a','#fff0d0'),(-2.35,1.0,.36,'#7a3a9a','#ffe08a')):
    rbox(None,(s,s,s),.05,mat(c,.45),(x,y,s/2)); rbox(None,(s*.16,s*1.03,s*1.03),.02,mat(r2,.35),(x,y,s/2)); rbox(None,(s*1.03,s*1.03,s*.16),.02,mat(r2,.35),(x,y,s/2)); [ball(None,s*.17,mat(r2,.35),(x+q*s*.15,y,s*1.08),(1.2,.6,.8),16) for q in(-1,1)]
# lampposts
def lamp(x,y):
    dk=mat('#23202c',.45,met=.4); cyl(None,.07,.06,3.1,dk,(x,y,1.55)); cyl(None,.17,.12,.35,dk,(x,y,.15)); 
    for i in range(3): cyl(None,.17-.02*i,.17-.02*i,.05,dk,(x,y,3.05+.08*i))
    rbox(None,(.46,.46,.66),.13,glow('#ffdf9a',3.2),(x,y,3.6)); 
    for a in(-1,1):
        for b in(-1,1): rbox(None,(.045,.045,.7),.015,dk,(x+a*.21,y+b*.21,3.6))
    cyl(None,.36,.1,.24,dk,(x,y,4.05)); ball(None,.3,gm,(x,y,4.14),(1.1,1.1,.5)); light('POINT',(x,y-.5,3.5),210,'#ffb35c',.3)
lamp(-.55,3.5); lamp(-9.9,3.6); lamp(6.3,2.9)
# string lights
def garland(a,b,sag,n):
    a,b=V(a),V(b); pts=[a.lerp(b,t/10)+V((0,0,-4*sag*(t/10)*(1-t/10))) for t in range(11)]; tube(None,[tuple(p) for p in pts],.014,mat('#1a1620',.8))
    for i in range(n): t=(i+.5)/n; p=a.lerp(b,t)+V((0,0,-4*sag*t*(1-t)-.1)); ball(None,.075,glow('#ffd890',5),tuple(p),(.9,.9,1.15),12)
garland((-.55,3.4,4.0),(6.3,2.8,4.0),.55,13); garland((-5.6,3.2,4.0),(-.55,3.4,4.0),.6,13)
# neon sign on posts
SX=-7.4; SY=3.0
for x in(-1.75,1.75): cyl(None,.07,.07,5.5,mat('#4a2c1c',.9),(SX+x,SY+.1,2.75))
rbox(None,(4.0,.12,1.75),.06,mat('#2a1a2c',.8),(SX,SY+.14,4.9)); text(None,'ЖАҢА',.82,glow('#ff5a7a',4.5),(SX-.35,SY,5.3),outline=True,bev=.03); text(None,'ЖЫЛ',.82,glow('#ffcf5a',4),(SX+.45,SY,4.45),outline=True,bev=.03)
hp=[]; 
for i in range(18): a=i/18*6.283; hp.append((.022*16*math.sin(a)**3,0,.022*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))))
tube(None,hp,.032,glow('#ff3050',5),cyclic=True,loc=(SX-1.3,SY,4.5)); tube(None,hp,.032,glow('#ff3050',5),cyclic=True,loc=(SX+1.5,SY,5.35)).scale=(.7,.7,.7); light('AREA',(SX,SY-.5,4.6),70,'#ff5a80',2.4,target=(SX,-3,0)); rbox(None,(4.2,.35,.2),.09,gm,(SX,SY+.12,5.83))
# snowman near sign
for r3,z in((.5,.42),(.36,1.12),(.27,1.62)): ball(None,r3,gm,(-4.95,2.2,z))
cyl(None,.045,.0,.35,mat('#ee7a20',.5),(-4.92,1.8,1.62),(math.pi/2,0,0),bev=0); [ball(None,.035,mat('#111',.3),(-4.95+x,1.95,1.72)) for x in(-.1,.1)]; [ball(None,.04,mat('#111',.3),(-4.95,1.86+.02*k,1.25-.17*k)) for k in range(2)]; cyl(None,.22,.17,.3,mat('#3a5a9a',.8),(-4.95,2.2,1.95),bev=.03)
for s in(-1,1): tube(None,[(-4.95+s*.3,2.15,1.2),(-4.95+s*.65,2.1,1.45),(-4.95+s*.8,2.05,1.7)],.025,mat('#4a2c1c',.9))
# reindeer of light
def deer(X,Y):
    d=empty(None,(X,Y,0)); g=glow('#fff0d0',2.0); b=mat('#d9c9b0',.6,em=.12); 
    rbox(d,(1.35,.5,.6),.24,b,(0,0,1.15),seg=7); 
    for x in(-.5,.5):
        for y in(-.15,.15): tube(d,[(x,y,1.0),(x+.03,y,.5),(x,y,.05)],.075,b)
    tube(d,[(.5,0,1.3),(.78,0,1.7),(.85,0,1.95)],.17,b); rbox(d,(.62,.36,.36),.15,b,(1.05,0,2.1)); ball(d,.11,glow('#ff3a2a',5),(1.4,0,2.13)); [ball(d,.045,mat('#111',.2),(1.14,y,2.2)) for y in(-.18,.18)]
    for y in(-1,1): tube(d,[(.88,y*.1,2.25),(.75,y*.3,2.6),(.85,y*.5,2.95)],.04,mat('#6a3f24',.8)); tube(d,[(.77,y*.28,2.55),(.98,y*.36,2.72)],.035,mat('#6a3f24',.8))
    for i in range(4): x=-.52+i*.35; tube(d,[(x,0,1.47),(x,-.27,1.32),(x,-.27,1.0),(x,0,.84),(x,.27,1.0),(x,.27,1.32)],.022,g,cyclic=True)
    ball(d,.09,mat('#fff',.9),(-.72,0,1.3)); tube(d,[(.55,-.2,1.5),(.68,0,1.25),(.55,.2,1.5),(.42,0,1.62)],.05,mat('#c23a30',.6)); ball(d,.07,mat('#ffcf4a',.25,met=.8),(.7,0,1.18)); return d
deer(4.55,1.75)
# sleigh (faces +x)
SL=empty(None,(.55,1.35,0)); red=mat('#b3202a',.35); prof=[(-1.15,2.15),(-.98,1.55),(-.8,.98),(-.2,.86),(.45,.88),(.95,1.0),(1.25,1.38),(1.42,1.22),(1.3,.72),(.85,.46),(-.6,.44),(-1.0,.62),(-1.25,1.25),(-1.38,2.0)]
for y in(-.62,.62):
    c=bpy.data.curves.new('s','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=.045; c.bevel_depth=.025; c.bevel_resolution=3; s=c.splines.new('BEZIER'); s.bezier_points.add(len(prof)-1); s.use_cyclic_u=True
    for i,(a,b) in enumerate(prof): q=s.bezier_points[i]; q.co=(a,b,0); q.handle_left_type=q.handle_right_type='AUTO'
    c.materials.append(red); link(bpy.data.objects.new('s',c),SL,(0,y,0),(math.pi/2,0,0))
    ys=y+(-.08 if y<0 else .08); tube(SL,[(a,ys,b) for a,b in prof],.026,glow('#ff9a5a',3.2),cyclic=True); tube(SL,[(-1.3,y,.14),(-.4,y,.1),(1.0,y,.1),(1.6,y,.28),(1.85,y,.75),(1.6,y,1.0),(1.42,y,.8)],.05,mat('#e0b040',.3,met=.7)); tube(SL,[(-1.3,ys,.2),(-.4,ys,.17),(1.0,ys,.17),(1.55,ys,.33)],.018,glow('#ffd890',3))
    for x in(-.7,.1,.85): cyl(SL,.045,.045,.45,mat('#e0b040',.3,met=.7),(x,y,.32))
    for a,b in((-.55,.65),(.1,.66),(.75,.7)): 
        for k in range(3): rbox(SL,(.24,.02,.035),.01,mat('#ffe9a8',.4,em=.3),(a,ys,b),(0,k*math.pi/3,0))
rbox(SL,(2.2,1.2,.1),.04,mat('#6a2a20',.6),(0,0,.5)); TL=empty(SL,(-.5,-.1,0),(0,0,.42)); wc=mat('#f6f7fa',.12); rbox(TL,(1.75,.42,.95),.12,wc,(0,.72,1.5)); rbox(TL,(1.85,.5,.13),.055,wc,(0,.72,2.02)); cyl(TL,.1,.1,.06,mat('#e0b040',.2,met=.9),(.5,.72,2.11)); cyl(TL,.42,.62,.5,wc,(0,.1,.62),bev=.08); cyl(TL,.68,.68,.1,mat('#b9783e',.4),(0,.1,.9),bev=.045)
sack=ball(SL,.5,mat('#8a5a34',.95,bump=.6,bs=50),(-1.75,.3,.42),(1,1,.9)); 
# green clouds
gc=mat('#9ac83a',.9,.2,alpha=.62); puffs=[]
for i in range(9):
    e=empty(); [ball(e,.2,gc,(math.cos(a)*.17,math.sin(a*1.3)*.1,math.sin(a)*.13),(1,1,.9),14) for a in(0,1.3,2.5,3.8,5.1)]; puffs.append(e)
flakes=[(R.uniform(-11,7),R.uniform(-1.2,4),R.random(),R.uniform(.4,.9),R.uniform(0,6),ball(None,.013+R.random()*.014,glow('#e8f0ff',.9),seg=6)) for _ in range(230)]
# lights
light('AREA',(-6,-7,7),230,'#5a6ae0',6,target=(0,1,1)); key=light('AREA',(3.5,-4.2,4.2),250,'#ffb878',1.6,target=(1,1,1.4)); rim=light('AREA',(-2.5,4.0,3.4),260,'#ff8a4a',1.2,target=(1,.8,1.5))
light('AREA',(-5.5,-4.5,3.6),170,'#ffb070',1.6,target=(-4,1,1.2))
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=srgb('#39408a'); wd.node_tree.nodes['Background'].inputs[1].default_value=.17
cd=bpy.data.cameras.new('c'); cam=link(bpy.data.objects.new('c',cd)); sc.camera=cam; cd.sensor_fit='VERTICAL'; cd.sensor_height=24; cd.dof.use_dof=True
exec(open(HERE+'/anim.py').read())
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=SPP; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.06; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.denoising_quality='BALANCED'; cy.denoising_prefilter='FAST'; cy.max_bounces=3; cy.diffuse_bounces=2; cy.glossy_bounces=2; cy.transparent_max_bounces=6; cy.transmission_bounces=1; cy.sample_clamp_indirect=3; cy.sample_clamp_direct=12; cy.caustics_reflective=cy.caustics_refractive=False
sc.render.use_persistent_data=True; sc.render.threads_mode='FIXED'; sc.render.threads=TH; sc.render.resolution_x=W; sc.render.resolution_y=W*16//9; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.3
sc.render.image_settings.file_format='PNG'; os.makedirs(OUT,exist_ok=True)
for f in FR:
    fn=f'{OUT}/{f:04d}.png'
    if os.path.exists(fn): continue
    t0=time.time(); pose(f/FPS); sc.render.filepath=fn; bpy.ops.render.render(write_still=True); print('F',f,round(time.time()-t0,1),flush=True)
