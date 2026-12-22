from props import *
from setl import stocking,frame,art_snow,art_tree,cookie,ginger
FD=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'fonts',''); F1=FD+'LilitaOne-Regular.ttf'; F2=FD+'Chewy-Regular.ttf'
def tilemat():
    m=bpy.data.materials.new('chk'); m.use_nodes=True; T=m.node_tree; N=T.nodes; L=T.links.new; b=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); c=N.new('ShaderNodeTexChecker'); c.inputs['Scale'].default_value=2.6; c.inputs[1].default_value=lin('#f1ece0'); c.inputs[2].default_value=lin('#2f6f73'); mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,pi/4); mp.inputs['Location'].default_value=(.03,.07,.211); L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],c.inputs[0]); L(c.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.22; b.inputs['Coat Weight'].default_value=.4; return m
def subway(p,x0,x1,z0,z1,y,c='#eef3ee',c2='#cfe3dc'):
    r=random.Random(4); j=0; z=z0; ms=[mat(c,.18,coat=.6),mat(c2,.18,coat=.6),mat('#f7f4ea',.18,coat=.6)]; rbox(p,(x1-x0,.02,z1-z0),0,mat('#c9c4b8',.9),((x0+x1)/2,y+.012,(z0+z1)/2)); base=[rbox(p,(.148,.014,.072),.006,m,(0,50,0),seg=1) for m in ms]
    while z<z1-.03:
        x=x0+(.076 if j%2 else 0)
        while x<x1-.02: instance(base[r.choice([0,0,0,1,2])],p,(x+.076,y,z+.038)); x+=.153
        z+=.077; j+=1
def cabinet(p,x0,x1,z0,z1,y,d,n,c='#f0e7d6',k='#b8893c'):
    m=mat(c,.45,coat=.25); rbox(p,(x1-x0,d,z1-z0),.008,m,((x0+x1)/2,y+d/2,(z0+z1)/2)); w=(x1-x0)/n
    for i in range(n):
        cx=x0+(i+.5)*w; h=z1-z0; rbox(p,(w-.03,.025,h-.04),.008,m,(cx,y-.012,(z0+z1)/2)); rbox(p,(w-.15,.012,h-.16),.012,mat('#e4dac6',.45,coat=.25),(cx,y-.026,(z0+z1)/2)); ico(p,.016,mat(k,.25,metal=1),2,(cx+(w*.5-.07)*(1 if i%2==0 else -1),y-.045,z1-.12 if z0<.5 else z0+.12))
def mug(p,loc,c,r=.042):
    e=empty(p,loc); lathe(e,[(.001,.004),(r*.9,.004),(r,.02),(r,.09),(r*.93,.092),(r*.9,.03),(.001,.026)],mat(c,.25,coat=.6),28,0); torus(e,.026,.007,mat(c,.25,coat=.6),(r+.012,0,.05),(pi/2,0,0),n=20,k=8); return e
class SetH:
    def __init__(s):
        use('H'); p=s.p=empty(); wh=WHITE(); wp=mat('#8a2f36',.85,tex=('wall.png',1.1,'box'),tint='#ffb0a0'); wp=mat('#c9863f',.85,tex=('wall.png',1.0,'box'),tint='#ffd9a0')
        rbox(p,(1.9,16,.06),0,mat('#b87440',.33,tex=('floor.png',(.6,.6,.6),'box'),bump=('floor_b.png',(.6,.6,.6),'box',.35,.01),coat=.5,cr=.22),(0,0,-.03)); rbox(p,(1.9,16,.06),0,mat('#efe4d0',.9),(0,0,2.63)); rc=mat('#9c2430',.95,bump=('n_fine.png',4,'box',.8,.01),sheen=.4); rbox(p,(.92,14.5,.016),.006,rc,(0,0,.008))
        for x in(-1,1): rbox(p,(.035,14.5,.018),.004,mat('#e6c468',.9,sheen=.3),(x*.40,0,.010))
        for i in range(28): cyl(p,.12,.12,.004,mat('#e6c468',.9),(0,-7+i*.52,.017),seg=4,bev=0); 
        for sx in(-1,1):
            X=sx*.88; rbox(p,(.05,16,2.7),0,wp,(X+sx*.02,0,1.33)); rbox(p,(.03,16,.92),0,wh,(X-sx*.012,0,.46)); rbox(p,(.06,16,.055),.014,wh,(X-sx*.03,0,.94)); rbox(p,(.045,16,.14),.012,wh,(X-sx*.028,0,.07)); rbox(p,(.10,16,.09),.02,wh,(X-sx*.04,0,2.55))
            for i in range(20): rbox(p,(.018,.62,.56),.008,wh,(X-sx*.03,-7.4+i*.78,.52)); rbox(p,(.016,.52,.46),.02,mat('#e6e0d2',.5,coat=.2),(X-sx*.034,-7.4+i*.78,.52))
            for i in range(8):
                y=-6.6+i*1.85+(.9 if sx>0 else 0); a=[art_snow,art_tree][i%2]; frame(p,.40 if i%3 else .5,.50 if i%2 else .38,(X-sx*.04,y,1.55),(0,0,-sx*pi/2),['#6e3a1e','#caa04a','#2b5a4a'][i%3],a)
                y2=y+.92; e=empty(p,(X-sx*.05,y2,1.62)); rbox(e,(.03,.08,.16),.012,mat('#caa04a',.3,metal=1)); tube(e,[(0,0,0),(-sx*.08,0,-.02),(-sx*.10,0,.05)],.008,mat('#caa04a',.3,metal=1)); cyl(e,.055,.035,.10,mat('#ffe2b0',.8,em=7,emc='#ffb765'),(-sx*.10,0,.10),bev=.003)
            pts=[(X-sx*.07,-7.5+i*.62,2.42-(.17 if i%2 else 0)) for i in range(25)]; garland(p,pts,110,k=.17,seed=5+sx); string(p,[(q[0]-sx*.05,q[1],q[2]-.01) for q in pts],100,r=.020,on=9)
        # far end: arch to the living room
        rbox(p,(1.9,.1,.6),0,wp,(0,7.0,2.35)); rbox(p,(.35,.1,2.7),0,wp,(-.78,7,1.3)); rbox(p,(.35,.1,2.7),0,wp,(.78,7,1.3)); rbox(p,(4,.05,3),0,mat('#d79a58',.9,em=.55,emc='#ff9a45'),(0,9.2,1.4)); Fir(p,1.9,.62,(.12,8.3,0),12,lights=50,balls=16,star=True,on=10)
        use('Lhall'); 
        for y in(-5.2,-2.2,.8,3.8): light('AREA',(0,y,2.5),20,'#ffcb90',1.0,(0,y,0),sy=1.8)
        light('AREA',(0,7.6,1.4),30,'#ffa552',1.2,(0,0,1)); s.key=light('AREA',(0,-6,1.6),16,'#ffd7ae',.9,(0,0,.9))
class SetK:
    """kitchen; fridge front plane y=0, interior y 0..0.8, x +-.5, z .14..1.9"""
    def __init__(s):
        use('K'); p=s.p=empty(); wh=WHITE(); s.body=mat('#8fcabb',.28,coat=.7,cr=.06); chrome=mat('#e8ecf0',.12,metal=1); ins=mat('#eaf4fb',.30,coat=.4)
        rbox(p,(7,6.4,.06),0,tilemat(),(0,-2.2,-.03)); rbox(p,(7,6.4,.06),0,mat('#f3ecdc',.9),(0,-2.2,2.73)); wl=mat('#f2d9a6',.85,bump=('n_fine.png',2,'box',.1,.01)); rbox(p,(7,.06,2.8),0,wl,(0,.93,1.35))
        # fridge shell
        for x in(-1,1): rbox(p,(.075,.86,1.96),.03,s.body,(x*.5375,.43,1.0)); rbox(p,(.02,.78,1.76),0,ins,(x*.499,.41,1.02))
        rbox(p,(1.15,.86,.075),.03,s.body,(0,.43,1.945)); rbox(p,(1.15,.86,.13),.03,s.body,(0,.43,.075)); rbox(p,(1.0,.03,1.8),0,ins,(0,.80,1.02)); rbox(p,(1.0,.78,.02),0,ins,(0,.41,.135)); rbox(p,(1.0,.78,.02),0,ins,(0,.41,1.905)); rbox(p,(1.02,.02,.09),.006,chrome,(0,-.006,.06))
        for x in(-1,1): rbox(p,(.07,.012,1.9),.004,mat('#dfe6ea',.5),(x*.535,.0,1.0))
        for z in(.50,.95,1.40): 
            for x in(-1,1): rbox(p,(.018,.70,.02),.006,ins,(x*.484,.44,z))
        # door (hinge at left x=-.575)
        d=s.door=empty(p,(-.575,-.012,0)); D=empty(d,(.575,-.055,1.0)); rbox(D,(1.15,.11,1.94),.05,s.body,(0,0,0),seg=5); rbox(D,(1.04,.03,1.82),.02,ins,(0,.055,0)); rbox(D,(.92,.06,.012),.004,ins,(0,.09,-.62)); rbox(D,(.92,.012,.10),.004,mat('#cfe6f2',.15,alpha=.55,coat=1),(0,.122,-.57)); rbox(D,(.92,.06,.012),.004,ins,(0,.09,.15)); rbox(D,(.92,.012,.10),.004,mat('#cfe6f2',.15,alpha=.55,coat=1),(0,.122,.20))
        for i,(x,c) in enumerate(((-.34,'#c8252f'),(-.22,'#f0c040'),(-.10,'#f4f0e4'),(.05,'#4a8f3c'),(.20,'#c8252f'),(.33,'#e8893a'))): cyl(D,.038,.036,.17,mat(c,.25,coat=.6),(x,.093,-.525)); cyl(D,.02,.02,.03,mat('#f4f0e4',.4),(x,.093,-.425))
        for x in(-1,1): rbox(D,(.05,.03,.06),.012,chrome,(.47,-.065,.22*x+.05))
        tube(D,[(.47,-.075,.27),(.47,-.125,.22),(.47,-.125,-.12),(.47,-.075,-.17)],.018,chrome,res=8); s.hndl=empty(D,(.47,-.125,.05)); rbox(D,(.34,.012,.075),.03,chrome,(0,-.057,.86)); text(D,'POLAR',.055,mat('#b3202a',.3,coat=1),(0,-.066,.86),ext=.003,bev=.001,f=F2)
        # magnets
        use('Kmag'); M=s.mag=empty(D); CC=['#e2342f','#2f7fd6','#f2b51d','#2fa45a','#e8622c','#8a4fc0']; s.mags=[]; r=random.Random(3)
        for row,(wd,z,sz) in enumerate((('MERRY',.60,.20),('CHRISTMAS',.41,.155))):
            w_=.150 if row==0 else .112
            for i,ch in enumerate(wd): o=text(M,ch,sz,mat(CC[(i+row*2)%6],.25,coat=.8),((i-(len(wd)-1)/2)*w_-(.02 if row==0 else .0),-.071,z+r.uniform(-.012,.012)),(pi/2,r.uniform(-.13,.13),0),ext=.012,bev=.005,f=F1); s.mags.append(o)
        pg=s.paper=empty(M,(-.10,-.060,-.14),(0,rad(-3),0)); rbox(pg,(.62,.004,.74),.002,mat('#fffdf4',.8)); cr=lambda c: mat(c,.85,bump=('n_fine.png',14,'box',.6,.01)); 
        def ln(pts,c,r_=.009): tube(pg,[(a,-.006,b) for a,b in pts],r_,cr(c),res=6,bev=2).scale=(1,.35,1)
        def circ(cx,cz,R,c,r_=.009): ln([(cx+R*cos(a)*(1+.04*sin(3*a)),cz+R*sin(a)) for a in np.linspace(.2,2*pi+.35,14)],c,r_)
        circ(-.12,-.17,.095,'#4a86c8'); circ(-.12,-.02,.066,'#4a86c8'); circ(-.12,.095,.05,'#4a86c8'); ln([(-.17,.150),(-.07,.150)],'#444444'); ln([(-.15,.155),(-.15,.215),(-.09,.215),(-.09,.155)],'#444444'); ln([(-.115,.09),(-.055,.082)],'#f07a1e',.011); ln([(-.17,.04),(-.12,.03),(-.07,.042)],'#c8252f',.012)
        circ(.13,.03,.055,'#e58a5a'); ln([(.13,-.03),(.13,-.15)],'#17908c',.034); ln([(.11,-.17),(.10,-.25)],'#17908c',.013); ln([(.15,-.17),(.16,-.25)],'#17908c',.013); ln([(.085,.05),(.05,.02)],'#c4561c',.013); ln([(.175,.05),(.21,.02)],'#c4561c',.013); ln([(.08,.075),(.13,.095),(.18,.075)],'#c4561c',.013); ln([(.11,-.06),(.04,-.09),(-.03,-.05)],'#e58a5a',.009); ln([(.15,-.06),(.21,-.02)],'#e58a5a',.009); ln([(.112,.012),(.13,.004),(.148,.012)],'#c8252f',.006)
        for x,z in((-.14,.105),(-.105,.107),(.113,.038),(.147,.038)): ico(pg,.008,mat('#222222',.6),2,(x,-.006,z),(1,.4,1))
        ln([(.02,.18),(-.03,.235),(.0,.275),(.02,.25),(.04,.275),(.07,.235),(.02,.18)],'#e2342f',.013); ln([(-.29,-.275),(-.1,-.27),(.1,-.278),(.29,-.27)],'#4aa85a',.012); ln([(.21,.27),(.26,.27),(.26,.32),(.21,.32),(.21,.27)],'#f2b51d',.016)
        ico(M,.026,mat('#e2342f',.2,coat=1),3,(-.10,-.072,.205),(1,.5,1)); rbox(M,(.24,.004,.30),.002,mat('#ffffff',.6),(.35,-.060,-.40),(0,rad(6),0)); rbox(M,(.20,.005,.21),.002,mat('#7fb6e0',.5),(.352,-.062,-.375),(0,rad(6),0)); ico(M,.03,mat('#ffffff',.6),2,(.35,-.066,-.44),(1,.2,1)); ico(M,.02,mat('#ffffff',.6),2,(.35,-.066,-.40),(1,.2,1)); ico(M,.022,mat('#2fa45a',.2,coat=1),3,(.36,-.070,-.265),(1,.5,1))
        tube(M,[(.30,-.072,-.02),(.30,-.072,.12),(.33,-.072,.16),(.365,-.072,.12)],.015,mat('#e2342f',.2,coat=1)); 
        use('K')
        # neighbours: counters, cabinets, backsplash, shelf
        dw=mat('#a87345',.38,tex=('darkwood.png',(1,1,1),'box'),bump=('darkwood_b.png',(1,1,1),'box',.4,.01),coat=.4,tint='#ffd9b0')
        for x0,x1 in((-2.9,-.64),(.64,2.9)): cabinet(p,x0,x1,.10,.86,.30,.58,4); rbox(p,(x1-x0+.02,.68,.05),.012,dw,((x0+x1)/2,.56,.89)); subway(p,x0,x1,.92,1.46,.885); cabinet(p,x0,x1,1.50,2.28,.52,.38,4,c='#8fcabb'); rbox(p,(x1-x0,.5,.10),0,mat('#3a2a20',.8),((x0+x1)/2,.60,.05))
        for x,c in((-.80,'#c8252f'),(-.92,'#f0e6d2'),(1.95,'#2d7a6a'),(2.08,'#e8c05a')): mug(p,(x,.42,.915),c)
        e=empty(p,(.92,.55,.915)); lathe(e,[(.001,0),(.085,.0),(.10,.03),(.10,.17),(.085,.20),(.001,.20)],mat('#f4efe2',.25,coat=.6),32,0); lathe(e,[(.001,.24),(.03,.24),(.02,.225),(.09,.20),(.001,.2)],mat('#c8252f',.25,coat=.6),32,0); text(e,'COOKIES',.045,mat('#c8252f',.4),(0,-.103,.10),ext=.002,bev=0,f=F1)
        [cookie(p,.05,(.80+.03*i,.36,.925+.018*i),(0,0,i),i) for i in range(4)]; e=empty(p,(1.35,.55,.915)); 
        for i,(a,h) in enumerate(((-.2,.30),(.0,.34),(.2,.28),(.35,.31))): tube(e,[(0,0,.08),(a*.2,0,h)],.007,dw); ico(e,.026,dw,2,(a*.22,0,h),(.8,.4,1.3))
        cyl(e,.055,.065,.15,mat('#2f6f73',.3,coat=.5),(0,0,.075)); e=empty(p,(-1.35,.52,.915)); cyl(e,.11,.10,.13,mat('#c8252f',.2,coat=.8),(0,0,.075)); cyl(e,.115,.115,.012,mat('#c8252f',.2,coat=.8),(0,0,.145)); ico(e,.017,mat('#222222',.3),2,(0,0,.165)); torus(e,.03,.008,mat('#222222',.3),(-.12,0,.10),(pi/2,0,0),n=16,k=8)
        garland(p,[(-.56,.05,2.0),(-.3,.0,2.03),(0,-.01,2.0),(.3,.0,2.03),(.56,.05,2.0)],16,k=.17,seed=3); string(p,[(-.58,-.02,2.0),(-.3,-.05,1.985),(0,-.06,2.01),(.3,-.05,1.985),(.58,-.02,2.0)],13,r=.016,on=8); e=empty(p,(.22,.42,1.985)); lathe(e,[(.001,0),(.15,0),(.19,.12),(.18,.13),(.14,.02),(.001,.015)],mat('#b98446',.9,bump=('knit_b.png',(8,8,1),'uv',.9,.02)),28,0); [ico(e,.05,mat(c,.3,coat=.4),3,q) for c,q in(('#d3202a',(-.07,0,.10)),('#e8a030',(.06,.02,.10)),('#5a9a3c',(0,-.05,.12)))]
        for sx in(-1,1): string(p,[(sx*.66,.48,1.49),(sx*1.0,.46,1.42),(sx*1.4,.46,1.48),(sx*1.8,.46,1.41),(sx*2.3,.48,1.48)],11,r=.014,on=8)
        # things on the front shelf, seen from inside the fridge
        use('Kshelf'); q=empty(None,(0,.0,0)); gl=mat('#dff2fb',.05,alpha=.35,coat=1,cr=.02); s.shelf=q
        rbox(q,(.98,.20,.016),.005,mat('#d5ecf8',.08,alpha=.55,coat=1),(0,.36,.845)); e=empty(q,(-.105,.36,.853),(0,0,rad(200))); rbox(e,(.075,.075,.13),.006,mat('#f6fbff',.35,coat=.4),(0,0,.065)); obj(pymesh([(-.0375,-.0375,.13),(.0375,-.0375,.13),(.0375,.0375,.13),(-.0375,.0375,.13),(-.0375,0,.165),(.0375,0,.165)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],mat('#2f7fd6',.35,coat=.4),False),e); rbox(e,(.077,.012,.03),.003,mat('#2f7fd6',.35,coat=.4),(0,0,.172)); text(e,'MILK',.030,mat('#2f7fd6',.4),(0,-.039,.07),ext=.001,bev=0,f=F1)
        e=empty(q,(.118,.34,.853)); 
        for i in range(3): cyl(e,.022,.022,.012,mat('#cfc6b8',.9),(-.045+.045*i,0,.008),seg=16); ico(e,.0205,mat(('#f3dcc2','#e8c8a4','#f7e8d6')[i],.45,coat=.2),3,(-.045+.045*i,0,.031),(1,1,1.28))
        # opposite wall with doorway to the hall
        use('Kback'); q=empty(); s.bk=q; Yb=-4.6
        for x0,x1,z0,z1 in((-3.5,-.62,0,2.75),(.62,3.5,0,2.75),(-.62,.62,2.2,2.75)): rbox(q,(x1-x0,.08,z1-z0),0,wl,((x0+x1)/2,Yb,(z0+z1)/2))
        for x in(-1,1): rbox(q,(.12,.12,2.26),.015,wh,(x*.66,Yb+.02,1.13)); rbox(q,(2.88,.05,.14),.01,wh,(x*2.06,Yb+.06,.07))
        rbox(q,(1.5,.12,.13),.015,wh,(0,Yb+.02,2.27)); rbox(q,(2.4,.05,2.7),0,mat('#d79a58',.9,em=.45,emc='#ff9a45'),(0,Yb-2.6,1.35)); rbox(q,(2.4,2.6,.05),0,mat('#b87440',.35,tex=('floor.png',(.6,.6,.6),'box')),(0,Yb-1.3,-.03)); garland(q,[(-.7,Yb+.08,2.33),(-.35,Yb+.10,2.24),(0,Yb+.10,2.33),(.35,Yb+.10,2.24),(.7,Yb+.08,2.33)],18,k=.18); string(q,[(-.7,Yb+.14,2.33),(-.35,Yb+.16,2.24),(0,Yb+.16,2.33),(.35,Yb+.16,2.24),(.7,Yb+.14,2.33)],13,r=.02,on=9)
        cyl(q,.19,.19,.04,mat('#c8252f',.3,coat=.5),(1.35,Yb+.07,1.85),(pi/2,0,0)); cyl(q,.165,.165,.045,mat('#fbf6ea',.5),(1.35,Yb+.072,1.85),(pi/2,0,0)); rbox(q,(.012,.05,.12),.003,mat('#222222',.4),(1.35,Yb+.08,1.90)); rbox(q,(.10,.05,.012),.003,mat('#222222',.4),(1.31,Yb+.08,1.85)); frame(q,.5,.42,(-1.35,Yb+.07,1.65),(0,0,pi),'#6e3a1e',art_snow)
        rbox(q,(1.0,.6,.05),.015,dw,(-1.7,Yb+.75,.78)); [cyl(q,.03,.02,.76,dw,(-1.7+a*.42,Yb+.75+b*.22,.38)) for a in(-1,1) for b in(-1,1)]; e=empty(q,(-1.7,Yb+.75,.81)); cyl(e,.12,.09,.10,mat('#f4efe2',.3,coat=.5),(0,0,.05)); [ico(e,.045,mat(c,.3,coat=.4),3,a) for c,a in(('#d3202a',(-.05,0,.12)),('#e8a030',(.05,.02,.12)),('#5a9a3c',(0,-.05,.13)))]
        s.puddle()
        # lights: night / day
        use('Lknight'); light('AREA',(2.6,-2.2,2.2),40,'#6f94ff',1.4,(0,0,.9)); light('AREA',(-1.2,-2.8,2.5),46,'#ffc487',1.0,(0,-.2,.8)); light('AREA',(0,-4.9,1.3),14,'#ffa552',1.0,(0,0,.9)); light('POINT',(-1.5,.25,1.40),2.2,'#ffc47a',.1); light('POINT',(1.5,.25,1.40),2.2,'#ffc47a',.1)
        use('Lkday'); light('AREA',(3.2,-2.4,2.0),150,'#ffdca8',1.1,(-.3,0,.8)); light('AREA',(-1.4,-3.2,2.5),50,'#fff0dc',2.0,(0,-.1,.9)); light('POINT',(-1.5,.25,1.40),2,'#ffc47a',.1)
        use('Lnk'); light('AREA',(-.75,-2.3,1.75),24,'#ffd2a0',.7,(0,-.3,.9)); use('Lcold'); s.cl=light('AREA',(0,.25,1.86),16,'#c4e6ff',.75,(0,.32,.2)); s.cl2=light('AREA',(0,.10,1.0),7,'#cfe9ff',.8,(0,-1.5,.8))
        s.room()
    def puddle(s):
        use('Kpud'); m=mat('#9fc4de',.03,alpha=.42,coat=1,cr=.02,spec=1); vs=[(0,0,.010)];n=60;fs=[]; s.pud=empty()
        for k,(f,z) in enumerate(((.55,.011),(.86,.010),(1.0,.0))):
            for i in range(n): a=i/n*2*pi; r=f*(1+.16*sin(3*a+1)+.10*sin(5*a)+.05*sin(9*a+2)); vs.append((r*cos(a),r*sin(a),z))
        fs=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+k*n+i,1+(k+1)*n+i,1+(k+1)*n+(i+1)%n,1+k*n+(i+1)%n) for k in range(2) for i in range(n)]; s.pudo=obj(pymesh(vs,fs,m),s.pud); r=random.Random(8); s.trail=[]
        for i in range(12): o=obj(s.pudo.data,s.pud,(r.uniform(-.16,.16),-.55-i*.30,0),(0,0,r.uniform(0,6)),(r.uniform(.06,.17),r.uniform(.05,.13),1)); s.trail.append(o)
    def room(s):
        """the snowman's very own room inside the fridge"""
        use('F'); f=s.f=empty(); sn=SNOWC(); r=random.Random(5)
        o=snowcap(f,.99,.76,.075,(0,.41,.143),2,nx=26,ny=20); 
        for x,z,sx_ in((-.49,.95,1),(.49,.95,-1)): snowcap(f,.70,.05,.03,(x,.44,.51),3,(0,0,pi/2)); snowcap(f,.70,.05,.03,(x,.44,1.41),4,(0,0,pi/2))
        fr=mat('#f4faff',.8,bump=('n_fine.png',4,'box',.8,.02)); 
        for i in range(26): a=r.random(); q=[(-.48,.74),(.48,.74)][i%2]; ico(f,r.uniform(.03,.07),fr,2,(q[0]+r.uniform(-.015,.015),q[1]+.04,.16+1.7*a),(1,1,1.4),amp=.02,freq=9,seed=i)
        # sign
        dw=mat('#b07a48',.5,tex=('darkwood.png',(1.6,1.6,1.6),'box'),bump=('darkwood_b.png',(1.6,1.6,1.6),'box',.6,.01),tint='#ffd9b0',coat=.2); sg=empty(f,(0,.765,1.66),(0,rad(-2),0)); rbox(sg,(.80,.03,.17),.02,dw,seg=3); text(sg,'HOME COLD HOME',.092,mat('#fffaf0',.5),(0,-.018,-.002),ext=.005,bev=.002,f=F1); [tube(sg,[(x*.34,-.01,.08),(x*.10,0,.17)],.004,mat('#d9b98a',.9)) for x in(-1,1)]; snowcap(sg,.80,.05,.028,(0,0,.083),9)
        s.fs=string(f,[(-.48,.60,1.80),(-.26,.52,1.70),(0,.50,1.80),(.26,.52,1.70),(.48,.60,1.80)],15,r=.016,on=8)
        # broccoli christmas tree on a butter dish
        t=empty(f,(-.335,.50,.17)); cyl(t,.095,.105,.16,mat('#f4f0e2',.4,coat=.4),(0,0,.08)); text(t,'BUTTER',.045,mat('#2f7fd6',.4),(0,-.103,.08),ext=.002,bev=0,f=F1); b=empty(t,(0,0,.16)); tube(b,[(0,0,0),(0,0,.14),(.0,0,.24)],.034,mat('#a9c873',.6,sss=.2,ssc=.02),[1.25,.95,1.2]); g=mat('#3c7a2c',.75,noise=(14,'#5da23f',.9),bump=('n_mid.png',9,'box',1.,.02))
        for l,(z,R,n) in enumerate(((.20,.115,9),(.28,.095,8),(.36,.066,6),(.43,.035,4),(.475,.0,1))):
            for i in range(n): a=i/n*2*pi+l; ico(b,.052-.004*l,g,3,(R*cos(a),R*sin(a),z),(1,1,.92),amp=.018,freq=20,seed=i+l*9)
        for i in range(16): a=i*2.4; f_=i/16; ico(b,.0085,glow(LC[i%5],9),2,((.165-.13*f_)*cos(a),(.165-.13*f_)*sin(a),.20+.28*f_))
        vs=[(0,-.012,0),(0,.012,0)]+[((.05 if i%2==0 else .021)*sin(i*pi/5),0,(.05 if i%2==0 else .021)*cos(i*pi/5)) for i in range(10)]; obj(pymesh(vs,[(0,2+i,2+(i+1)%10) for i in range(10)]+[(1,2+(i+1)%10,2+i) for i in range(10)],mat('#ffd25a',.25,metal=.5,em=2.4,emc='#ffb52e'),False),b,(0,0,.565))
        gift(f,(.10,.10,.08),'#c8252f','#f3e6c4',(-.20,.30,.18),.4); gift(f,(.08,.08,.11),'#2d7a6a','#e8c05a',(-.36,.27,.17),-.3)
        # ice-cream tub side table with photo and popsicle lamp
        q=empty(f,(.335,.50,.17)); lathe(q,[(.001,0),(.105,0),(.125,.24),(.133,.245),(.133,.275),(.12,.285),(.001,.285)],mat('#f6d9e2',.35,coat=.4),40,0); cyl(q,.134,.134,.035,mat('#7a4426',.35,coat=.4),(0,0,.27)); text(q,'ICE',.085,mat('#b3355f',.4),(0,-.118,.165),(pi/2-.08,0,0),ext=.003,bev=.001,f=F1); text(q,'CREAM',.058,mat('#b3355f',.4),(0,-.112,.095),(pi/2-.08,0,0),ext=.003,bev=.001,f=F1)
        ph=empty(q,(-.055,-.02,.29),(rad(-12),0,rad(12))); rbox(ph,(.13,.014,.16),.006,mat('#caa04a',.3,metal=1),(0,0,.08)); rbox(ph,(.10,.016,.13),.002,mat('#9cc9de',.6),(0,-.001,.08)); ico(ph,.022,mat('#ffffff',.7),2,(-.020,-.010,.055),(1,.2,1)); ico(ph,.016,mat('#ffffff',.7),2,(-.020,-.010,.090),(1,.2,1)); ico(ph,.017,mat('#c4561c',.7),2,(.022,-.010,.085),(1,.2,1)); ico(ph,.013,mat('#f6b893',.7),2,(.022,-.012,.082),(1,.2,1)); rbox(ph,(.026,.017,.034),.004,mat('#17908c',.7),(.022,-.002,.050))
        po=empty(q,(.055,.03,.285)); rbox(po,(.018,.008,.10),.004,mat('#d9b98a',.7),(0,0,.05)); rbox(po,(.085,.045,.17),.021,mat('#ff6fae',.12,em=2.2,emc='#ff5a9a',coat=1),(0,0,.17),seg=5); rbox(po,(.088,.048,.06),.021,mat('#fff2c0',.12,em=2.2,emc='#ffd66a',coat=1),(0,0,.225),seg=5)
        # frozen peas cushion, ice cubes, lettuce rug, fish trophy
        pe=empty(f,(.02,.62,.30),(rad(-14),0,0)); rbox(pe,(.60,.17,.42),.08,mat('#3f9a4a',.35,coat=.5,bump=('n_big.png',5,'box',.6,.03)),seg=5); text(pe,'FROZEN PEAS',.07,mat('#ffffff',.4),(0,-.088,.13),ext=.002,bev=0,f=F1)
        ic=mat('#cfe9ff',.06,alpha=.55,coat=1,spec=1); [rbox(f,(.055,.055,.055),.010,ic,(x,y,z),(a,a,a*2)) for x,y,z,a in((.20,.22,.205,.2),(.26,.26,.205,.7),(.225,.235,.262,.4),(.42,.24,.205,.1))]
        fi=empty(f,(-.30,.775,1.30)); rbox(fi,(.24,.02,.15),.02,dw); bl=mat('#7fa6c8',.2,metal=.5,coat=.6); ico(fi,.042,bl,3,(0,-.03,0),(1.9,.55,1)); cyl(fi,.001,.04,.05,bl,(.095,-.03,0),(0,pi/2+pi,0),seg=12,bev=0).scale=(1,.3,1); ico(fi,.008,mat('#ffffff',.3),2,(-.05,-.053,.008)); ico(fi,.0045,mat('#111111',.3),2,(-.05,-.060,.008))
        ca=empty(f,(.30,.775,1.27),(0,rad(4),0)); rbox(ca,(.22,.012,.28),.004,mat('#fffdf4',.7)); rbox(ca,(.22,.014,.07),.004,mat('#c8252f',.5),(0,-.001,.105)); text(ca,'DEC',.05,mat('#ffffff',.5),(0,-.01,.105),ext=.001,bev=0,f=F1); text(ca,'25',.13,mat('#222222',.6),(0,-.008,-.02),ext=.001,bev=0,f=F1)
        # cold mist sprites
        use('mist'); m=bpy.data.materials.new('mi'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links.new; b=N['Principled BSDF']; tx=N.new('ShaderNodeTexImage'); tx.image=img('smoke.png',True); oi=N.new('ShaderNodeObjectInfo'); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L(tx.outputs[0],mu.inputs[0]); L(oi.outputs['Alpha'],mu.inputs[1]); L(mu.outputs[0],b.inputs['Alpha']); b.inputs['Base Color'].default_value=lin('#eef6ff'); b.inputs['Roughness'].default_value=1; b.inputs['Emission Color'].default_value=lin('#d9ecff'); b.inputs['Emission Strength'].default_value=.35
        s.mist=[]; me=pymesh([(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)],[(0,1,2,3)],m,False,[(0,0),(1,0),(1,1),(0,1)]); r=random.Random(12)
        for i in range(16): o=obj(me); s.mist.append((o,r.uniform(-.5,.5),r.random(),r.uniform(.16,.34),r.uniform(-1,1),r.uniform(.5,1)))
    def fog(s,t,k=1.,t0=0.,y0=-.05,sp=.5,z0=.16,zr=.0):
        for i,(o,x,ph,sz,rs,al) in enumerate(s.mist):
            u=((t-t0)*sp*.55+ph)%1.0; o.location=(x*(1+.5*u),y0-u*.75,z0+zr*ph+.10*u); o.rotation_euler=(rad(-8),rs*t*.35+ph*6,0); q=sz*(.7+1.2*u); o.scale=(q,1,q*.72); o.color=(1,1,1,al*.55*k*sin(pi*min(1,u*1.02))**.8*(1-u)**.4)
