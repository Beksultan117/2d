from props import *
class SetX:
    def __init__(s):
        use('X'); W=mat('#c8d3dc',.75,tex=('siding.png',(.5,.5,.85),'box'),bump=('siding_b.png',(.5,.5,.85),'box',.8,.03),tint='#b9cbe0'); wh=WHITE(); s.p=empty(); p=s.p
        # wall pieces around window (x -.5..5, z .72..2.0) and door (x 1.72..2.72, z .16..2.2)
        def wall(x0,x1,z0,z1): rbox(p,(x1-x0,.16,z1-z0),0,W,((x0+x1)/2,.08,(z0+z1)/2))
        wall(-3.4,-.5,0,2.75); wall(-.5,.5,0,.72); wall(-.5,.5,2.0,2.75); wall(.5,1.72,0,2.75); wall(1.72,2.72,2.2,2.75); wall(2.72,4.6,0,2.75)
        for x in(-3.4,4.6): rbox(p,(.16,.22,2.75),.01,wh,(x,.07,1.37))
        # window frame both sides
        for y,d in((-.012,.06),(.165,.05)):
            for x in(-1,1): rbox(p,(.10,d,1.48),.012,wh,(x*.54,y,1.36))
            rbox(p,(1.26,d,.11),.012,wh,(0,y,2.05)); 
        for x in(-1,1): rbox(p,(.045,.07,1.28),.008,wh,(x*.478,.075,1.36))
        rbox(p,(.028,.035,1.28),.006,wh,(0,.075,1.36)) if 0 else None
        rbox(p,(1.0,.035,.030),.006,wh,(0,.075,1.70)); rbox(p,(1.0,.07,.05),.008,wh,(0,.075,1.975)); rbox(p,(.030,.035,.30),.006,wh,(0,.075,1.85))
        rbox(p,(1.30,.20,.055),.014,wh,(0,-.09,.70)); snowcap(p,1.24,.16,.075,(0,-.10,.727),3); rbox(p,(1.30,.26,.05),.014,mat('#8a5a36',.4,tex=('darkwood.png',(1.2,1.2,1.2),'box'),bump=('darkwood_b.png',(1.2,1.2,1.2),'box',.4,.01),coat=.35),(0,.27,.70))
        # frost on the glass
        m=bpy.data.materials.new('fr'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links.new; b=N['Principled BSDF']; tx=N.new('ShaderNodeTexImage'); tx.image=img('frost.png',True); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=.66; L(tx.outputs[0],mu.inputs[0]); L(mu.outputs[0],b.inputs['Alpha']); b.inputs['Base Color'].default_value=lin('#dfeeff'); b.inputs['Roughness'].default_value=.6; s.frost=obj(pymesh([(-.46,0,.735),(.46,0,.735),(.46,0,1.69),(-.46,0,1.69)],[(0,1,2,3)],m,False,[(0,0),(1,0),(1,1),(0,1)]),p,(0,.07,0))
        # breath fog patch
        m=bpy.data.materials.new('fog'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links.new; b=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); g=N.new('ShaderNodeTexGradient'); g.gradient_type='SPHERICAL'; L(tc.outputs['Object'],g.inputs[0]); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; s.fog=mu.inputs[1]; L(g.outputs[0],mu.inputs[0]); L(mu.outputs[0],b.inputs['Alpha']); b.inputs['Base Color'].default_value=lin('#e6f0ff'); s.fogo=obj(pymesh([(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)],[(0,1,2,3)],m,False),p,(0,.066,1.03),scl=(.17,.17,.13))
        # shutters
        for x in(-1,1):
            sh=empty(p,(x*.80,-.03,1.36)); g=mat('#2b5a4a',.5,coat=.2); rbox(sh,(.36,.045,1.42),.01,g)
            for i in range(11): rbox(sh,(.27,.03,.075),.01,g,(0,-.022,-.58+i*.116),(rad(24),0,0))
        # window box garland + lights
        use('Xout'); q=empty(); s.out=q
        garland(q,[(-.62,-.20,.70),(-.2,-.24,.62),(.2,-.24,.62),(.62,-.20,.70)],14,k=.19); string(q,[(-.62,-.27,.72),(-.3,-.31,.60),(0,-.28,.66),(.3,-.31,.60),(.62,-.27,.72)],11,r=.017,on=8); bow(q,.13,mat('#c21f2c',.5,sheen=.5),(0,-.33,.62))
        # roof, snow, icicles, eave lights
        rbox(q,(8.6,.10,.22),.012,WHITE(),(.6,-.42,2.80)); rbox(q,(8.6,2.6,.12),.0,mat('#4a4f5a',.8),(.6,.75,3.38),(rad(27),0,0)); sc_=snowcap(q,8.8,2.7,.26,(.6,.70,3.45),5,(rad(27),0,0),nx=90,ny=30); rbox(q,(8.6,.42,.05),0,WHITE(),(.6,-.20,2.72)); snowcap(q,8.7,.34,.17,(.6,-.42,2.90),8,nx=110,ny=8)
        r=random.Random(3); ic=mat('#cfe6ff',.08,coat=1,alpha=.62,spec=.8)
        for i in range(70): x=-3.6+i*.122+r.uniform(-.03,.03); h=r.uniform(.05,.24); cyl(q,.001,.014+.02*h,h,ic,(x,-.47+r.uniform(-.01,.01),2.70-h/2),seg=7,bev=0)
        pts=[]
        for i in range(25): pts.append((-3.6+i*.35,-.50,2.74-(.10 if i%2 else 0)))
        s.eave=string(q,pts,44,r=.030,on=10)
        # door + surround
        d=empty(q,(1.72,.03,.16)); s.door=d; red=mat('#b3202a',.35,coat=.4); rbox(d,(.98,.07,2.02),.012,red,(.50,0,1.01))
        for z,h in((1.52,.78),(.52,.74)):
            for x in(.28,.72): rbox(d,(.33,.02,h),.012,mat('#9a1922',.35,coat=.4),(x,-.036,z)); rbox(d,(.26,.02,h-.08),.02,red,(x,-.044,z)); rbox(d,(.33,.02,h),.012,mat('#9a1922',.35,coat=.4),(x,.036,z))
        ico(d,.033,mat('#e0b04a',.2,metal=1),3,(.90,-.075,.96)); ico(d,.033,mat('#e0b04a',.2,metal=1),3,(.90,.075,.96)); wreath(d,.20,(.5,-.055,1.42))
        for x in(-1,1): rbox(q,(.14,.09,2.36),.015,WHITE(),(2.22+x*.57,-.02,1.18+.05))
        rbox(q,(1.42,.12,.20),.015,WHITE(),(2.22,-.03,2.34)); snowcap(q,1.4,.16,.07,(2.22,-.05,2.44),4); garland(q,[(1.62,-.10,2.30),(1.95,-.13,2.18),(2.22,-.13,2.30),(2.5,-.13,2.18),(2.82,-.10,2.30)],16,k=.18); string(q,[(1.62,-.17,2.30),(1.95,-.20,2.17),(2.22,-.19,2.30),(2.5,-.20,2.17),(2.82,-.17,2.30)],12,r=.017,on=9)
        st=mat('#8d8a88',.8,bump=('n_mid.png',2,'box',.5,.02)); rbox(q,(1.5,.75,.16),.02,st,(2.22,-.34,.08)); rbox(q,(1.7,.45,.08),.02,st,(2.22,-.85,.04)); snowcap(q,.36,.66,.09,(1.66,-.36,.155),6); snowcap(q,.36,.66,.08,(2.80,-.36,.155),7); rbox(q,(.8,.42,.018),.006,mat('#6a4a2c',.95,bump=('n_fine.png',9,'box',.9,.02)),(2.22,-.42,.17)); 
        s.lan=lantern(q,(1.42,-.14,1.78),16)
        # potted small firs by the door
        for x in(1.12,3.10): cyl(q,.12,.15,.24,mat('#a8502f',.7),(x,-.30,.13)); Fir(q,.85,.27,(x,-.30,.20),9,lights=22,on=9,seed=int(x*3),per=10)
        # ground
        n=90; m_=130; vs=[];fs=[]
        for j in range(m_+1):
            for i in range(n+1):
                x=-9+18*i/n; y=-15+15.0*j/m_; h=.16*mnoise.fractal(V((x*.33,y*.33,2)),1,2,3)+.03*mnoise.fractal(V((x*1.3,y*1.3,5)),1,2,2); fl=sm(-y,.3,3.2); pa=exp(-((x-2.22+.25*sin(y*1.3))/.55)**2)*sm(-y,.5,1.2); near=exp(-(y/.35)**2)*.10*(0 if 1.3<x<3.1 else 1); vs.append((x,y+.0,h*fl*(1-pa*.7)-.06*pa+near+.012*mnoise.noise(V((x*4,y*4,9)))*pa*3))
        for j in range(m_):
            for i in range(n): a=j*(n+1)+i; fs.append((a,a+1,a+n+2,a+n+1))
        s.ground=obj(pymesh(vs,fs,SNOWG()),q)
        # yard: pines, fence, mailbox
        for i,(x,y,h) in enumerate(((-3.1,-2.4,2.9),(-4.6,-4.4,3.9),(4.9,-2.6,3.0),(5.6,-5.2,3.8),(-2.7,-6.6,3.3),(3.6,-7.4,3.6),(-5.4,-8.2,4.4),(.6,-9.6,3.9),(6.4,-9.2,4.6),(-1.6,-11.6,4.6),(2.6,-12.0,4.8),(-7.6,-11.5,5.0),(-3.9,-13.0,4.2),(5.0,-13.2,4.6),(7.7,-12.8,5.0))): pine(q,h,h*.30,(x,y,-.05),i)
        fe=mat('#f2efe8',.6)
        for i in range(34):
            x=-6.6+i*.40
            if 1.7<x<2.8: continue
            rbox(q,(.085,.025,.62),.006,fe,(x,-4.9,.33)); cyl(q,.05,.001,.07,fe,(x,-4.9,.67),seg=4,bev=0,rot=(0,0,pi/4)); snowcap(q,.10,.05,.05,(x,-4.9,.665),i,nx=5,ny=4)
        for (a,b) in((-6.7,1.7),(2.8,7)):
            for z in(.22,.48): rbox(q,(b-a,.03,.06),.005,fe,((a+b)/2,-4.87,z)); snowcap(q,b-a,.05,.035,((a+b)/2,-4.88,z+.03),3,nx=60,ny=4)
        # warm room behind the window / door as seen from outside
        use('Xroom'); w=empty(); s.room=w; warm=mat('#d9a866',.9,em=.50,emc='#ff9a3c'); rbox(w,(9,.05,3),0,warm,(1,2.3,1.4)); rbox(w,(9,2.4,.05),0,mat('#8a5530',.6),(1,1.3,.13)); Fir(w,1.6,.56,(.10,1.25,.15),13,lights=46,balls=16,star=True,on=10)
        rbox(w,(.7,.04,.9),.02,mat('#6e3a1e',.5),(2.55,2.24,1.6)); rbox(w,(.6,.05,.8),.02,mat('#e9d6a8',.8,em=.3),(2.55,2.22,1.6)); s.hall(w)
        # curtains (inside, seen from both sides)
        use('Xcur'); c=empty(); s.cur=c; cu=mat('#b5303a',.85,sheen=.6,bump=('n_fine.png',5,'box',.3,.01),noise=(2.5,'#8f1f2a',.5))
        for x in(-1,1):
            nn=40; vs=[];fs=[]; 
            for j in range(26):
                v=j/25; z=2.16-1.62*v; pin=.55+.45*abs(1-2*min(1,v*.78+.0))**1.4 if 1 else 1
                for i in range(nn+1): u=i/nn; vs.append((x*(.80-(.52*pin)*u*1.0),.30+.030*sin(u*30+1.2*sin(v*2))*(1+.4*v),z))
            for j in range(25):
                for i in range(nn): a=j*(nn+1)+i; fs.append((a,a+1,a+nn+2,a+nn+1))
            obj(pymesh(vs,fs,cu),c); 
        cyl(c,.017,.017,2.0,mat('#caa04a',.25,metal=1),(0,.30,2.19),(0,pi/2,0)); 
        for x in(-1,1): ico(c,.036,mat('#caa04a',.25,metal=1),3,(x*1.0,.30,2.19))
        # interior dressing for shot 1
        use('Xin'); k=empty(); s.inn=k; wp=mat('#2f5d50',.85,tex=('wall.png',1.6,'box'))
        rbox(k,(1.6,.03,2.75),0,wp,(-1.38,.18,1.375)); rbox(k,(1.6,.03,2.75),0,wp,(1.38,.18,1.375)); rbox(k,(1.3,.03,.66),0,wp,(0,.18,.33)); rbox(k,(1.3,.03,.7),0,wp,(0,.18,2.42)); rbox(k,(3.4,.06,.10),.01,WHITE(),(0,.21,.50))
        garland(k,[(-.62,.36,.735),(-.3,.40,.745),(0,.38,.740),(.3,.40,.745),(.62,.36,.735)],15,k=.15,seed=4); string(k,[(-.62,.42,.75),(-.35,.45,.765),(0,.44,.755),(.35,.45,.765),(.62,.42,.75)],13,r=.0135,on=9)
        s.cand=[candle(k,(-.40,.33,.735),.15,.026),candle(k,(-.31,.36,.735),.10,.024),candle(k,(.42,.33,.735),.12,.026)]
        # sky
        use('sky'); sk=empty(); r=random.Random(9)
        st=Bits(420,glow('#cfe0ff',2.2),0,sk); P=[]
        for i in range(420): a=r.uniform(-pi*1.0,0); e=r.uniform(.05,1.3); P.append((60*cos(a)*cos(e),60*sin(a)*cos(e),60*sin(e)))
        st.set(P,np.array([r.uniform(.02,.075) for _ in P])); ball(sk,3.0,glow('#fff3d8',2.6),(-15,-46,24)); 
        use('flakes'); s.fl=Bits(520,mat('#ffffff',.8,em=.35,emc='#cfe0ff'),1); r=random.Random(5); s.fp=np.array([[r.uniform(-4.5,5.5),r.uniform(-9,-.35),r.uniform(0,5)] for _ in range(520)]); s.fr=np.array([r.uniform(.006,.016) for _ in range(520)]); s.fw=np.array([[r.uniform(0,6),r.uniform(.6,1.4),r.uniform(.45,.85)] for _ in range(520)])
    def hall(s,w):
        wp=mat('#c98d4e',.85,tex=('wall.png',1.3,'box'),tint='#f0c890',em=.10); wh=WHITE(); rbox(w,(.05,3.2,3),0,mat('#d79a58',.9,em=.22,emc='#ff9a45'),(4.35,1.5,1.4)); rbox(w,(.06,3.2,.95),.01,wh,(4.31,1.5,.60)); rbox(w,(.09,3.2,.05),.01,wh,(4.29,1.5,1.09))
        for y,z,a,b,c in((.75,1.72,.42,.52,'#7fb6c9'),(1.45,1.80,.50,.40,'#e0b27a'),(1.38,1.36,.30,.30,'#b9d08a')): rbox(w,(.035,a,b),.01,mat('#6e3a1e',.45,coat=.3),(4.30,y,z)); rbox(w,(.03,a-.09,b-.09),.004,mat(c,.7,noise=(6,'#f3e6c8',.8)),(4.285,y,z))
        for i,c in enumerate(('#c0392b','#2d6a8a','#d9a441')):
            y=.35-.0*i+ .0; 
        rbox(w,(.36,.95,.05),.012,mat('#7a4a28',.45,tex=('darkwood.png',1,'box')),(4.08,1.05,.92)); 
        for y in(.65,1.45): rbox(w,(.30,.05,.78),.01,mat('#7a4a28',.45,tex=('darkwood.png',1,'box')),(4.08,y,.52))
        cyl(w,.05,.075,.20,mat('#2f6d78',.25,coat=.6),(4.08,.82,1.05)); cyl(w,.14,.09,.17,mat('#ffe2ae',.8,em=5.5,emc='#ffb65e'),(4.08,.82,1.26),bev=.004)
        rbox(w,(.16,.3,.12),.02,mat('#c0392b',.5),(4.08,1.25,1.0)); rbox(w,(2.2,1.0,.02),.008,mat('#8c2a2a',.95,bump=('n_fine.png',6,'box',.6,.01)),(2.6,.9,.165))
    def flakes(s,t):
        z=(s.fp[:,2]-t*s.fw[:,2])%5.0; x=s.fp[:,0]+.16*np.sin(t*1.1*s.fw[:,1]+s.fw[:,0])+.05*t; y=s.fp[:,1]+.10*np.cos(t*.9*s.fw[:,1]+s.fw[:,0]*2); s.fl.set(np.stack([x,y,z],1),s.fr)
