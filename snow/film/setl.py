from props import *
def flamemat(seed,em=4.6):
    m=bpy.data.materials.new('fl'); m.use_nodes=True; T=m.node_tree; N=T.nodes; L=T.links.new; N.clear(); o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); uv=N.new('ShaderNodeTexCoord'); sx=N.new('ShaderNodeSeparateXYZ'); L(uv.outputs['UV'],sx.inputs[0]); lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35
    r=N.new('ShaderNodeValToRGB'); c=r.color_ramp; c.elements[0].position=0; c.elements[0].color=lin('#fff2b0'); c.elements[1].position=1; c.elements[1].color=lin('#ff2f05'); q=c.elements.new(.35); q.color=lin('#ffc23c'); q=c.elements.new(.68); q.color=lin('#ff7a12'); ad=N.new('ShaderNodeMath'); ad.operation='ADD'; mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=.55; L(lw.outputs['Facing'],mu.inputs[0]); L(sx.outputs[1],ad.inputs[0]); L(mu.outputs[0],ad.inputs[1]); L(ad.outputs[0],r.inputs[0]); L(r.outputs[0],e.inputs[0]); e.inputs[1].default_value=em
    a=N.new('ShaderNodeMapRange'); a.inputs[1].default_value=.25; a.inputs[2].default_value=.95; a.inputs[3].default_value=.92; a.inputs[4].default_value=0; a.interpolation_type='SMOOTHSTEP'; L(lw.outputs['Facing'],a.inputs[0]); f=N.new('ShaderNodeMapRange'); f.inputs[1].default_value=.55; f.inputs[2].default_value=1.0; f.inputs[3].default_value=1; f.inputs[4].default_value=.15; L(sx.outputs[1],f.inputs[0]); m2=N.new('ShaderNodeMath'); m2.operation='MULTIPLY'; L(a.outputs[0],m2.inputs[0]); L(f.outputs[0],m2.inputs[1]); L(m2.outputs[0],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0]); m.cycles.emission_sampling='NONE'; return m
class Flames:
    def __init__(s,p,spots,seed=0,em=4.6):
        s.m=flamemat(0,em); s.o=[]; s.sp=spots; n=16;k=22; s.n=n; s.k=k; a=np.arange(n+1)/n*2*pi; v=np.arange(k+1)/k; s.v=v; prof=np.sin(pi*np.clip(v,0,1)**.62)**.9*(1-v**2.2*.35); s.base=np.stack([np.outer(prof,np.cos(a)),np.outer(prof,np.sin(a)),np.repeat(v[:,None],n+1,1)],-1); uv=[(j/n,v[i]) for i in range(k+1) for j in range(n+1)]; fs=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(k) for j in range(n)]
        for (x,y,z,w,h) in spots: s.o.append(obj(pymesh(s.base.reshape(-1,3),fs,s.m,True,uv),p,(x,y,z)))
    def set(s,t,amp=1.):
        for i,(o,(x,y,z,w,h)) in enumerate(zip(s.o,s.sp)):
            v=s.v[:,None]; hh=h*(1+.20*wob(t,1.9,i*2.1)+.10*wob(t,4.1,i*5.))*amp; dx=.42*w*v**1.35*(np.sin(v*5.2-t*8.5+i*1.9)+.55*np.sin(v*9-t*13+i)); dy=.32*w*v**1.35*np.sin(v*4.6-t*7.4+i*2.7+1); q=s.base.copy(); f=1+.16*np.sin(v*11-t*15+i); q[...,0]=q[...,0]*w*f+dx; q[...,1]=q[...,1]*w*.8*f+dy; q[...,2]*=hh; o.data.vertices.foreach_set('co',q.astype('f4').ravel()); o.data.update()
def cookie(p,r,loc,rot=(0,0,0),seed=0,chips=9):
    e=empty(p,loc,rot); ico(e,r,mat('#d79a50',.85,noise=(12,'#a9682c',.8),bump=('n_mid.png',7,'box',.7,.01)),4,scl=(1,1,.22),amp=.05*r*4,freq=10/r*.05,seed=seed); g=random.Random(seed)
    for i in range(chips): a=i*2.4; q=r*.80*sqrt((i+.4)/chips); ico(e,r*.115*g.uniform(.8,1.2),mat('#3a1a0e',.35,coat=.4),2,(q*cos(a),q*sin(a),r*.19),(1,1,.75))
    return e
def ginger(p,s,loc,rot=(0,0,0)):
    e=empty(p,loc,rot,s); g=mat('#b5672c',.8,noise=(9,'#8f4a1c',.6),bump=('n_mid.png',5,'box',.5,.01)); w=mat('#fff8ec',.45,coat=.3); ico(e,.30,g,3,(0,0,.62),(1,.34,.95))
    for a,b,r in(((0,0,.30),(0,0,-.05),.22),((-.05,0,.24),(-.46,0,.34),.13),((.05,0,.24),(.46,0,.34),.13),((-.10,0,-.05),(-.24,0,-.52),.145),((.10,0,-.05),(.24,0,-.52),.145)): tube(e,[a,((a[0]+b[0])/2,0,(a[2]+b[2])/2),b],r,g,res=4,bev=5).scale=(1,.5,1); ico(e,r,g,3,b,(1,.5,1)); ico(e,r,g,3,a,(1,.5,1))
    for x in(-.10,.10): ico(e,.035,mat('#2a1208',.3,coat=1),2,(x,-.10,.68))
    tube(e,[(-.12,-.105,.55),(0,-.11,.49),(.12,-.105,.55)],.016,w); 
    for z in(.24,.06): ico(e,.045,mat('#d3202a',.2,coat=1),2,(0,-.115,z))
    for (x,z,a) in((-.42,.33,1.4),(.42,.33,-1.4),(-.225,-.46,.35),(.225,-.46,-.35)): tube(e,[(x-.10*cos(a),-.085,z-.10*sin(a)),(x-.03*cos(a),-.09,z-.03*sin(a)+.03),(x+.03*cos(a),-.09,z+.03*sin(a)-.03),(x+.10*cos(a),-.085,z+.10*sin(a))],.014,w)
    return e
def stocking(p,loc,c,rz=0):
    e=empty(p,loc,(0,0,rz)); m=mat(c,.9,tex=('knit.png',7,'box'),tint=c,bump=('knit_b.png',7,'box',.8,.01),sheen=.5); tube(e,[(0,0,0),(0,0,-.17),(.0,0,-.27),(.045,0,-.325),(.125,0,-.335)],.058,m,[1.0,.95,.95,1.05,.85],res=8,bev=6).scale=(1,.6,1); ico(e,.049,m,3,(.125,0,-.335),(1.0,.6,1)); f=mat('#fbf6ee',.95,sheen=.7,bump=('n_fine.png',8,'box',.8,.02)); tube(e,[(0,0,.028),(0,0,-.045)],.073,f,res=3,bev=6).scale=(1,.68,1); torus(e,.018,.004,mat('#caa04a',.3,metal=1),(0,0,.05),(pi/2,0,0)); return e
def frame(p,w,h,loc,rot,c='#8a5a30',art=None):
    e=empty(p,loc,rot); f=mat(c,.4,coat=.4,bump=('n_mid.png',3,'box',.2,.01)); rbox(e,(w,.035,h),.012,f); rbox(e,(w-.07,.04,h-.07),.003,mat('#f4efe2',.8),(0,-.002,0)); 
    if art: art(e,w-.14,h-.14)
    return e
def art_snow(e,w,h):
    rbox(e,(w,.043,h),.002,mat('#9cc9de',.8),(0,-.003,0)); ico(e,.10*h*1.6,mat('#ffffff',.8),2,(0,-.02,-.22*h),(1,.12,1)); ico(e,.10*h,mat('#ffffff',.8),2,(0,-.022,.05*h),(1,.12,1)); rbox(e,(w,.045,.22*h),.002,mat('#eef4fa',.8),(0,-.004,-.40*h))
def art_tree(e,w,h):
    rbox(e,(w,.043,h),.002,mat('#efd9a6',.8),(0,-.003,0)); 
    for k in range(3): cyl(e,.30*w-.06*w*k,.001,.30*h,mat('#2f7a4a',.8),(0,-.02,-.18*h+.2*h*k),seg=24,bev=0).scale=(1,.08,1)
def armchair(p,loc,rz,c='#2f6f73'):
    e=empty(p,loc,(0,0,rz)); m=mat(c,.9,bump=('n_fine.png',4,'box',.4,.01),sheen=.6); rbox(e,(.86,.80,.30),.09,m,(0,0,.27),seg=5); rbox(e,(.66,.66,.20),.085,m,(0,-.05,.47),seg=5); rbox(e,(.86,.26,.86),.12,m,(0,.34,.62),(rad(-9),0,0),seg=5)
    for x in(-1,1): rbox(e,(.20,.80,.34),.095,m,(x*.40,-.02,.52),seg=5); cyl(e,.03,.02,.12,mat('#4a2a16',.5),(x*.34,-.30,.06)); cyl(e,.03,.02,.12,mat('#4a2a16',.5),(x*.34,.30,.06))
    rbox(e,(.40,.13,.38),.06,mat('#d9a441',.95,tex=('knit.png',3,'box'),tint='#e8b956',bump=('knit_b.png',3,'box',.8,.01)),(.04,.13,.72),(rad(-16),rad(14),.1),seg=5); return e
def lamp(p,loc,h=1.45,on=6.):
    e=empty(p,loc); b=mat('#b8893c',.3,metal=1); cyl(e,.15,.15,.03,b,(0,0,.015)); cyl(e,.013,.013,h,b,(0,0,h/2),bev=0); cyl(e,.20,.125,.25,mat('#ffe2b0',.85,em=on,emc='#ffb765'),(0,0,h+.02),bev=.004,cap=True); return e
class SetL:
    """living room: x -2.4..2.4, y -2.7..2.3; fireplace in back wall at x=-.95"""
    def __init__(s):
        use('L'); p=s.p=empty(); wp=mat('#2f5d50',.88,tex=('wall.png',.85,'box'),bump=('n_fine.png',3,'box',.15,.01)); wh=WHITE(); fx=s.fx=-.95; Y=2.3
        rbox(p,(5.2,5.4,.08),0,mat('#b87440',.36,tex=('floor.png',(.55,.55,.55),'box'),bump=('floor_b.png',(.55,.55,.55),'box',.35,.01),coat=.45,cr=.25),(0,-.2,-.04)); rbox(p,(5.2,5.4,.08),0,mat('#e9dcc6',.9),(0,-.2,2.75))
        def wall(ax,x0,x1,at,sg):
            L_=x1-x0; c=(x0+x1)/2
            def P(o,z,off): return (c+o,at-sg*off,z) if ax=='x' else (at-sg*off,c+o,z)
            def Z(l,d,h): return (l,d,h) if ax=='x' else (d,l,h)
            rbox(p,Z(L_,.05,2.8),0,wp,P(0,1.4,-.025)); rbox(p,Z(L_,.03,.86),0,wh,P(0,.43,.0)); rbox(p,Z(L_,.07,.055),.014,wh,P(0,.88,.02)); rbox(p,Z(L_,.05,.14),.014,wh,P(0,.07,.018)); rbox(p,Z(L_,.12,.10),.02,wh,P(0,2.64,.03)); n=max(1,int(round(L_/.62)))
            for i in range(n): w=L_/n; o=-L_/2+(i+.5)*w; rbox(p,Z(w-.14,.02,.52),.008,wh,P(o,.48,.018)); rbox(p,Z(w-.22,.02,.44),.02,mat('#e6e0d2',.5,coat=.2),P(o,.48,.022))
        wall('x',-2.6,fx-.62,Y,1); wall('x',fx+.62,2.6,Y,1); rbox(p,(1.3,.05,1.5),0,wp,(fx,Y+.025,2.05)); wall('y',-2.9,2.5,-2.45,-1); wall('y',-2.9,2.5,2.45,1); wall('x',-2.6,2.6,-2.8,-1)
        # fireplace: bricks, firebox, hearth, mantel
        r=random.Random(2); bk=[mat(c,.88,bump=('n_mid.png',3.5,'box',.7,.015),noise=(9,d,.6)) for c,d in(('#a5492f','#7d3322'),('#b85a3a','#8d3f28'),('#94402b','#6e2c1c'),('#c06a48','#96492f'))]; mort=mat('#b8ab98',.95)
        rbox(p,(1.36,.30,1.24),0,mort,(fx,Y-.10,.62)).hide_render=True
        for (x0,x1,z0,z1) in((-.68,-.40,0,1.24),(.40,.68,0,1.24),(-.40,.40,.86,1.24)): rbox(p,(x1-x0,.30,z1-z0),0,mort,(fx+(x0+x1)/2,Y-.115,(z0+z1)/2))
        for j in range(15):
            z=.045+j*.083; o=.10*(j%2)
            for i in range(9):
                x=-.68+o+(i+.0)*.2-.0; a=max(-.68,x); b=min(.68,x+.19)
                if b-a<.04: continue
                if z<.84:
                    if b>-.40 and a<.40:
                        if a<-.44: b=-.405
                        elif b>.44: a=.405
                        else: continue
                rbox(p,(b-a,.05,.072),.010,bk[r.randrange(4)],(fx+(a+b)/2,Y-.268+r.uniform(-.006,.006),z),seg=2)
        for i in range(9): a=-.38+.76*i/8; rbox(p,(.078,.06,.15),.010,bk[r.randrange(4)],(fx+a,Y-.285,.905),(0,a*.35,0),seg=2)
        soot=mat('#2a1b16',.95,noise=(5,'#120b09',.8)); rbox(p,(.84,.05,.9),0,soot,(fx,Y+.42,.44)); s.back=p.children[-1]; rbox(p,(.05,.62,.9),0,soot,(fx-.42,Y+.12,.44)); rbox(p,(.05,.62,.9),0,soot,(fx+.42,Y+.12,.44)); rbox(p,(.84,.62,.05),0,soot,(fx,Y+.12,.90)); rbox(p,(.84,.72,.04),0,mat('#6b5a50',.9),(fx,Y+.10,.02))
        rbox(p,(1.62,.62,.07),.02,mat('#7d736b',.7,bump=('n_mid.png',2,'box',.5,.02),noise=(4,'#5f5650',.7)),(fx,Y-.52,.035)); dw=mat('#7a4a28',.42,tex=('darkwood.png',(.9,.9,.9),'box'),bump=('darkwood_b.png',(.9,.9,.9),'box',.5,.01),coat=.35); rbox(p,(1.66,.42,.10),.018,dw,(fx,Y-.20,1.30)); rbox(p,(1.52,.36,.06),.014,dw,(fx,Y-.18,1.225))
        lg=mat('#5a3a24',.95,noise=(8,'#2a1710',.9),bump=('n_mid.png',4,'box',.9,.02)); em=mat('#ff5a14',.9,em=3.2,noise=(16,'#3a1208',1.0))
        for (y,z,a,c) in((.02,.10,.06,lg),(.17,.10,-.05,lg),(.10,.21,.22,lg)): cyl(p,.058,.055,.62,c,(fx,Y+y,z),(0,pi/2,a),bev=.008)
        for i in range(16): ico(p,.030,em if i%3 else soot,2,(fx+r.uniform(-.3,.3),Y+r.uniform(-.10,.26),.05),amp=.01,freq=20,seed=i)
        s.fl=Flames(p,[(fx-.20,Y+.06,.12,.085,.40),(fx-.08,Y+.12,.13,.10,.56),(fx+.06,Y+.05,.14,.105,.50),(fx+.18,Y+.11,.12,.09,.42),(fx+.0,Y+.0,.10,.07,.30),(fx-.27,Y+.12,.10,.06,.26),(fx+.27,Y+.04,.10,.06,.28)])
        for x,c in((-.60,'#c8252f'),(-.42,'#f0e6d2'),(.50,'#2d7a5a')): stocking(p,(fx+x,Y-.43,1.20),c)
        garland(p,[(fx-.80,Y-.36,1.36),(fx-.4,Y-.40,1.345),(fx,Y-.38,1.36),(fx+.4,Y-.40,1.345),(fx+.80,Y-.36,1.36)],20,k=.19,seed=8); s.ml=string(p,[(fx-.80,Y-.42,1.375),(fx-.4,Y-.46,1.36),(fx,Y-.44,1.385),(fx+.4,Y-.46,1.36),(fx+.80,Y-.42,1.375)],18,r=.0145,on=9)
        s.can=[candle(p,(fx+x,Y-.16,1.35),h,.026) for x,h in((-.66,.20),(-.56,.13),(.62,.17))]; frame(p,.62,.52,(fx,Y-.02,1.88),(0,0,0),'#caa04a',art_tree); wreath(p,.0001,(fx,Y+1,0)) if 0 else None
        e=empty(p,(fx+.36,Y-.18,1.35)); cyl(e,.07,.07,.05,dw,(0,0,.025)); ico(e,.085,mat('#dff0ff',.03,alpha=.25,coat=1),3,(0,0,.12)); cyl(e,.04,.002,.08,mat('#2f7a4a',.8),(0,0,.10),seg=12,bev=0)
        # tree + gifts
        s.tree=Fir(p,2.15,.82,(1.45,1.42,0),17,lights=90,balls=46,star=True,on=9,per=17); cyl(p,.36,.42,.05,mat('#b3202a',.9,sheen=.5),(1.45,1.42,.03),bev=.015)
        for a in((.30,.24,.20,'#c8252f','#f3e6c4',.95,.88,.3),(.24,.24,.26,'#2d7a6a','#e8c05a',1.45,.62,-.2),(.34,.22,.14,'#e8dcc4','#c8252f',1.92,.86,.4),(.20,.20,.16,'#e0a93a','#2d7a6a',1.18,.62,.7),(.22,.18,.30,'#3a5fa0','#f3e6c4',2.15,1.15,-.5)): gift(p,a[:3],a[3],a[4],(a[5],a[6],0),a[7])
        # rug, chair, lamp, side table
        obj(pymesh([(0,0,0)]+[(1.15*cos(i/64*2*pi),1.15*sin(i/64*2*pi),0) for i in range(64)],[(0,1+i,1+(i+1)%64) for i in range(64)],mat('#8c2a2a',.95,tex=('rug.png',(1,1,1),'uv'),tint='#c9b4ac',bump=('rug_b.png',(1,1,1),'uv',.9,.02),sheen=.2),False,[(.5,.5)]+[(.5+.5*cos(i/64*2*pi),.5+.5*sin(i/64*2*pi)) for i in range(64)]),p,(-.35,.35,.012)); torus(p,1.15,.014,mat('#8c2a2a',.95),(-.35,.35,.008),n=80)
        armchair(p,(-1.75,-1.35,0),2.35); lamp(p,(-2.12,-2.15,0),1.5); rbox(p,(.46,.46,.04),.015,dw,(1.55,-2.15,.56)); [cyl(p,.02,.015,.54,dw,(1.55+a*.18,-2.15+b*.18,.27)) for a in(-1,1) for b in(-1,1)]; ico(p,.10,mat('#3b7d8c',.25,coat=.6),3,(1.55,-2.15,.68),(1,1,1.1)); cyl(p,.17,.10,.2,mat('#ffe2b0',.85,em=6,emc='#ffb765'),(1.55,-2.15,.92))
        # window in the front wall (seen from the fireplace)
        rbox(p,(1.0,.03,1.2),0,mat('#10204a',.5,em=.55,emc='#22408c'),(-.1,-2.79,1.55)); 
        for i in range(26): ico(p,r.uniform(.006,.014),glow('#dfeaff',1.6),1,(-.1+r.uniform(-.45,.45),-2.765,1.55+r.uniform(-.55,.55)))
        for x in(-.52,-.1,.32): rbox(p,(.05 if x==-.1 else .09,.05,1.3),.01,wh,(x-.0+(0 if x==-.1 else (-.03 if x<0 else .03)),-2.76,1.55))
        for z in(.93,1.55,2.17): rbox(p,(1.12,.05,.05 if z==1.55 else .09),.01,wh,(-.1,-2.76,z))
        cu=mat('#b5303a',.85,sheen=.6,noise=(2.5,'#8f1f2a',.5))
        for x in(-1,1): tube(p,[(-.1+x*.72,-2.70,2.3),(-.1+x*.72,-2.70,1.6),(-.1+x*.74,-2.70,.75)],.0,cu,flat=(.16,.03),res=6,tilt=0)
        cyl(p,.016,.016,1.9,mat('#caa04a',.25,metal=1),(-.1,-2.70,2.32),(0,pi/2,0)); string(p,[(-.75,-2.68,2.25),(-.4,-2.66,2.12),(-.1,-2.66,2.2),(.2,-2.66,2.12),(.55,-2.68,2.25)],12,r=.018,on=9)
        frame(p,.44,.54,(-1.35,-2.76,1.55),(0,0,pi),'#6e3a1e',art_snow); frame(p,.40,.34,(1.10,-2.76,1.75),(0,0,pi),'#caa04a',art_tree); frame(p,.5,.4,(-2.43,.6,1.6),(0,0,-pi/2),'#6e3a1e',art_snow); frame(p,.42,.52,(2.43,-.4,1.6),(0,0,pi/2),'#caa04a',art_tree)
        s.li=[]
        use('Lfront'); s.fl2=Flames(empty(),[(fx-.215,Y-.80,.32,.060,.36),(fx-.125,Y-.90,.34,.050,.27),(fx-.045,Y-.82,.36,.046,.23),(fx+.04,Y-.92,.36,.046,.22),(fx+.125,Y-.84,.34,.052,.27),(fx+.215,Y-.80,.32,.062,.37)],em=1.15)
        use('Lliv'); s.fire=light('AREA',(fx,Y+.0,.42),15,'#ff9a55',.62,(fx,0,.8)); s.fire2=light('POINT',(fx,Y-.55,.55),5,'#ffa869',.12); light('POINT',(1.45,.85,1.2),16,'#ffc27a',.35); light('AREA',(-.2,-1.2,2.6),62,'#ffcf9a',1.8,(0,.5,0)); light('POINT',(-2.12,-2.15,1.35),12,'#ffb765',.15); light('AREA',(-.1,-2.6,1.6),9,'#5f86ff',1.0,(-.3,0,1.0))
        use('Lfire'); s.lf=[light('AREA',(fx-.35,Y-.36,1.62),16,'#ffe6cc',.7,(fx,.45,1.0))]; light('AREA',(fx-1.35,-.75,2.0),30,'#8fb2ff',.8,(fx,.5,1.05)); light('AREA',(fx+1.25,-1.6,1.9),22,'#ffd9a8',.8,(fx+.3,-.4,.9))
    def tick(s,t,k=1.):
        s.fl.set(t); s.fl2.set(t+5); f=1+.14*wob(t,3.1)+.08*wob(t,7.3,2); s.fire.data.energy=15*f*k; s.fire2.data.energy=5*f*k
