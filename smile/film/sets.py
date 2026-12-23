from cast import *
import lib
TX=B+'tex/'
def reg(n,data=False):
    i=bpy.data.images.load(TX+n); i.colorspace_settings.name='Non-Color' if data else 'sRGB'; lib.IM[(n,data)]=i
for n in('brick.png','wall.png','wallp.png','joke.png','aunt.png','night.png','day.png'): reg(n)
reg('brick_b.png',True)
RB=TX+'Rubik-Black.ttf'; RM=TX+'Rubik-Medium.ttf'
def pic(n,e=1.): return mat('#000000',.5,em=e,tex=(n,(1,1,1),'uv'),uniq='pic'+n)
def quad(p,w,h,m,loc,rot=(0,0,0)): return obj(pymesh([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],m,False,[(0,0),(1,0),(1,1),(0,1)]),p,loc,rot)
WD=lambda c='#a8693c':mat(c,.5,tex=('darkwood.png',2.,'box'),tint=c,coat=.15)
def star(p,r,m,loc,rot=(0,0,0)):
    vs=[(0,-.02,0),(0,.02,0)]+[((r if i%2==0 else r*.45)*sin(i*pi/5),0,(r if i%2==0 else r*.45)*cos(i*pi/5)) for i in range(10)]; return obj(pymesh(vs,[(0,2+i,2+(i+1)%10) for i in range(10)]+[(1,2+(i+1)%10,2+i) for i in range(10)],m,False),p,loc,rot)
def room(wall,floor,base='#ffffff',tint=None,D=1.7,Wd=2.3,H=2.9):
    m=mat(wall,.9,bump=('n_fine.png',2,'box',.12,.01)); rbox(None,(2*Wd,.1,H),0,m,(0,D+.05,H/2)); 
    for x in(-1,1): rbox(None,(.1,6,H),0,m,(x*Wd,D-3,H/2)); rbox(None,(.04,6,.13),.01,mat(base,.5),(x*(Wd-.07),D-3,.065))
    rbox(None,(2*Wd,6,.1),0,mat(floor,.45,tex=('floor.png',.7,'box'),tint=tint or floor,coat=.2) if tint else mat(floor,.5,coat=.15),(0,D-3,-.05)); rbox(None,(2*Wd,.04,.13),.01,mat(base,.5),(0,D-.02,.065))
def window(x,z,w,h,im,D=1.7,e=1.,fr='#ffffff'):
    quad(None,w,h,pic(im,e),(x,D-.01,z)); f=mat(fr,.5)
    for a in(-1,1): rbox(None,(.06,.08,h+.13),.012,f,(x+a*(w/2+.03),D-.033,z)); rbox(None,(w+.12,.07,.06),.012,f,(x,D-.03,z+a*(h/2+.03)))
    rbox(None,(.035,.05,h),.008,f,(x,D-.03,z)); rbox(None,(w+.24,.17,.045),.012,f,(x,D-.07,z-h/2-.07))
def pic_frame(x,z,w,h,bg,D=1.7,kind=0):
    rbox(None,(w,.04,h),.012,WD('#8a5a34'),(x,D-.03,z)); rbox(None,(w-.07,.045,h-.07),.004,mat(bg,.7),(x,D-.032,z))
    if kind==1: star(None,min(w,h)*.3,mat('#ffd23c',.5),(x,D-.07,z))
    if kind==2: ico(None,min(w,h)*.26,mat('#ff6f61',.6),3,(x,D-.055,z),(1,.1,1))
def plant(x,y,k=1.):
    e=empty(None,(x,y,0),scl=k); cyl(e,.11,.15,.24,mat('#e2734a',.7),(0,0,.12)); g=mat('#2f9e57',.6,rand='#6cc24a')
    for i in range(11): a=i*2.4; r=.10+.2*((i*37)%10)/10; h=.55+.4*((i*53)%10)/10; tube(e,[(0,0,.22),(r*.4*cos(a),r*.4*sin(a),h*.6),(r*1.5*cos(a),r*1.5*sin(a),h)],.034,g,[.3,1.3,.1],res=5,bev=3)
def lampf(x,y,c='#ffd9a0',h=1.35):
    cyl(None,.13,.12,.03,mat('#2c2c36',.4),(x,y,.015)); cyl(None,.012,.012,h,mat('#2c2c36',.4),(x,y,h/2),bev=0); cyl(None,.19,.12,.24,mat(c,.8,em=1.6),(x,y,h+.05),cap=False)
class Bubble:
    """a 3D chat bubble that carries text; origin at its lower middle"""
    def __init__(s,txt,w,h,me=False,size=.13,p=None,ticks=True,col=None):
        s.o=empty(p); c=col or('#d6f8b8' if me else '#ffffff'); m=mat(c,.45,coat=.2); rbox(s.o,(w,.13,h),.062,m,(0,0,h/2),seg=5); x=(w/2-.02)*(1 if me else -1); obj(pymesh([(x-.10*(1 if me else -1),-.05,.0),(x,-.05,.10),(x+.10*(1 if me else -1),-.03,-.03),(x-.10*(1 if me else -1),.05,.0),(x,.05,.10),(x+.10*(1 if me else -1),.03,-.03)],[(0,2,1),(3,4,5),(0,3,5,2),(2,5,4,1),(1,4,3,0)],m,False),s.o); L=txt.split('\n') if txt else []
        for i,l in enumerate(L): text(s.o,l,size,mat('#1d2a3a',.6),(0,-.071,h/2+((len(L)-1)/2-i)*size*1.0+(.02 if ticks else 0)),ext=.004,bev=.001,f=RB)
        if me and ticks:
            for q in(0,.035): tube(s.o,[(w/2-.16+q,-.072,.055),(w/2-.14+q,-.072,.035),(w/2-.10+q,-.072,.085)],.005,mat('#3fae5a',.5),res=2,bev=2)
    def at(s,x,y,z,k=1.,r=0): s.o.location=(x,y,z); s.o.scale=(max(.001,k),)*3; s.o.rotation_euler=(0,r,0); hide(s.o,k<.01)
def lineb(p,x,z,w,h,me,y=1.5,n=2):
    e=empty(p,(x,y,z)); m=mat('#bfe9a8' if me else '#e9f6fb',.6); rbox(e,(w,.06,h),.05,m,(0,0,0),seg=4)
    for i in range(n): rbox(e,(w*(.75 if i<n-1 else .45),.02,.045),.01,mat('#93c983' if me else '#b4d6e2',.6),(-w*(.0 if i<n-1 else .15),-.035,(n-1)*.05-i*.10)); 
    return e
class Sets:
    def __init__(s):
        # ------------------------------------------------ stage
        use('stage'); D=1.5; rbox(None,(7,.1,4),0,mat('#8b4a55',.85,tex=('brick.png',.55,'box'),bump=('brick_b.png',.55,'box',.8,.03)),(0,D+.05,2)); rbox(None,(7,4,.3),.02,mat('#b06b3a',.4,tex=('floor.png',.8,'box'),tint='#c98a58',coat=.3),(0,-.2,-.15)); rbox(None,(7,.05,.34),.01,mat('#2a1a2c',.5),(0,-2.22,-.17)); rbox(None,(14,8,.1),0,mat('#140f20',.8),(0,-6,-.75))
        cu=mat('#a8182f',.75,sheen=.5)
        for sg in(-1,1):
            vs=[];n=70
            for j in(0,1):
                for i in range(n+1): u=i/n; vs.append((sg*(1.25+1.6*u),1.15+.075*sin(u*44)+.02*sin(u*97),3.6*j))
            obj(pymesh(vs,[(i,i+1,n+2+i,n+1+i) for i in range(n)],cu),None)
        s.neon=glow('#ffcf33',3.2); s.neon2=glow('#ff4f9a',3.2); C_=(0,D-.07,1.98)
        tube(None,[(C_[0]+.40*sin(a),C_[1],C_[2]+.40*cos(a)) for a in np.linspace(0,2*pi,17)[:-1]],.017,s.neon,cyc=True); tube(None,[(C_[0]+.22*sin(a),C_[1],C_[2]-.02-.22*cos(a)) for a in np.linspace(-1.25,1.25,7)],.017,s.neon2)
        for x in(-.13,.13): tube(None,[(C_[0]+x,C_[1],C_[2]+.07),(C_[0]+x,C_[1],C_[2]+.17)],.020,s.neon2)
        for sg in(-1,1):
            for k in range(3): a=sg*(1.05+.35*(k-1)); tube(None,[(C_[0]+.50*sin(a+sg*.52),C_[1],C_[2]+.50*cos(a+sg*.52)),(C_[0]+.62*sin(a+sg*.52),C_[1],C_[2]+.62*cos(a+sg*.52))],.013,s.neon2)
        w=WD('#d9a066')  # stool
        cyl(None,.17,.17,.05,w,(.78,.45,.62)); [tube(None,[(.78+.10*cos(a),.45+.10*sin(a),.60),(.78+.19*cos(a),.45+.19*sin(a),0)],.018,w,res=2) for a in(.6,2.2,3.7,5.3)]; torus(None,.15,.012,w,(.78,.45,.25)); cyl(None,.035,.03,.15,mat('#bfe4f5',.1,alpha=.7,coat=1),(.78,.45,.72))
        s.cm=mat('#1a1428',.9); s.crowd=[]
        for i in range(9): e=empty(None,(-1.25+.31*i+.06*sin(i*5),-2.75-.22*(i%2),-.42+.05*sin(i*3))); ico(e,.13,s.cm,3,(0,0,.23)); ico(e,.21,s.cm,3,(0,0,-.03),(1,.7,.8)); s.crowd.append(e)
        use('Lstage'); light('SPOT',(-1.1,-3.0,3.6),330,'#ffeccc',.12,(0,0,.8),spot=.62); light('AREA',(-.5,-3.2,1.7),24,'#ffe9d0',.8,(0,0,1.0)); light('AREA',(1.8,-2.2,1.6),14,'#6f8cff',1.2,(0,0,.9)); light('AREA',(-1.5,.9,2.4),30,'#ff5fae',.6,(0,0,1)); light('AREA',(1.6,1.0,2.4),30,'#4fb2ff',.6,(0,0,1)); light('POINT',(0,1.1,1.95),14,'#ffb347',.25)
        # ------------------------------------------------ chat world
        use('chat'); R_=[(-8,0)]; vs=[];uv=[];n=14; pr=[(-7,0),(1.2,0)]+[(1.2+.9*sin(a),.9-.9*cos(a)) for a in np.linspace(.2,pi/2,8)]+[(2.1,7)]; L=0; q=None; fs=[]
        for i,(y,z) in enumerate(pr):
            if q: L+=hypot(y-q[0],z-q[1])
            q=(y,z)
            for x in(-7,7): vs.append((x,y,z)); uv.append((x*.42,L*.42))
        obj(pymesh(vs,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pr)-1)],mat('#3fa3cc',.8,tex=('wall.png',(1,1,1),'uv')),True,uv)); s.lb=[]
        for i,(x,z,w,h,me) in enumerate(((-.85,2.55,1.0,.30,0),(.85,2.12,.95,.30,1),(-.95,1.55,.8,.30,0),(1.0,1.05,.7,.30,1),(.75,3.0,1.1,.30,1),(-1.1,.75,.6,.3,0))): s.lb.append((lineb(None,x,z,w,h,me,1.75+.06*(i%2)),x,z))
        use('Lchat'); light('AREA',(-2.0,-3.0,3.4),115,'#fff1dc',1.4,(0,0,.6)); light('AREA',(2.6,-2.2,2.0),26,'#cfe6ff',2,(0,0,.6)); light('AREA',(0,.9,3.4),60,'#ffffff',1.6,(0,0,.4))
        use('pad'); s.pad=Bubble('',1.55,.30,True,ticks=True); s.pad.o.scale=(1,6.5,1)
        use('disco'); s.dl=[light('SPOT',(-1.4,-1.2,3.2),0,'#ff3fa4',.1,(0,0,.4),spot=.5),light('SPOT',(1.4,-1.2,3.2),0,'#38b6ff',.1,(0,0,.4),spot=.5),light('SPOT',(0,.8,3.4),0,'#ffd23c',.1,(0,0,.4),spot=.5)]; s.ball=empty(None,(0,.5,2.15)); ico(s.ball,.20,mat('#dfe6f2',.08,metal=1),3).data.polygons.foreach_set('use_smooth',[False]*1280); cyl(s.ball,.004,.004,2,mat('#333344',.5),(0,0,1.2),bev=0)
        CC=['#ff3f7f','#ffd23c','#38c6ff','#6fe07a','#ffffff']; s.conf=[Bits(26,mat(c,.5,em=.2),0) for c in CC]
        # ------------------------------------------------ friend's room
        use('fr_room'); room('#5a45b8','#6a4b8f',base='#3a2c7a'); quad(None,4.6,2.9,mat('#5b3aa8',.9,tex=('wallp.png',(2.3,1.45,1),'uv')),(0,1.69,1.45)); s.led=glow('#ff4fd0',2.4); tube(None,[(-2.2,1.62,2.2),(2.2,1.62,2.2)],.018,s.led,res=1); pic_frame(-.62,1.62,.42,.55,'#ff8f3c',kind=1); pic_frame(.70,1.68,.46,.42,'#2cc3a8',kind=2)
        rbox(None,(1.15,.5,.05),.015,WD('#e6b27a'),(-.85,1.35,.60)); [rbox(None,(.05,.45,.6),.01,mat('#30284f',.5),(x,1.35,.30)) for x in(-1.38,-.32)]; rbox(None,(.62,.05,.38),.02,mat('#1c1b29',.3),(-.80,1.45,.92)); quad(None,.57,.33,glow('#48e0ff',1.1),(-.80,1.42,.92)); rbox(None,(.05,.05,.14),.01,mat('#1c1b29',.3),(-.8,1.47,.69)); 
        for x,h in((.55,.34),(.9,.5)): cyl(None,.03,.03,h,mat('#30284f',.4),(x+.2,1.5,h/2),bev=0)
        for i,c in enumerate(('#ff6f61','#ffd23c','#38c6ff','#6fe07a')): rbox(None,(.50-.04*i,.34,.07),.012,mat(c,.7),(1.02,1.35,.04+.072*i),(0,0,.1*(-1)**i))
        plant(1.55,1.2,.9); cyl(None,.95,.95,.03,mat('#ffb33c',.95),(0,0,0),seg=64)
        use('Lfr'); light('AREA',(-1.5,-2.4,2.4),75,'#ffe3c4',1.1,(0,0,.8)); light('AREA',(1.7,-1.2,1.7),11,'#ff8ad8',1,(0,0,.8)); light('AREA',(.4,1.3,2.5),30,'#7f9bff',.9,(0,0,.8))
        # ------------------------------------------------ my room at night
        use('home'); room('#2f7f86','#b8794a',base='#e9dcc6',tint='#c98f62'); window(-.62,1.58,.72,.92,'night.png',e=.9,fr='#f0e4d0'); pic_frame(.55,1.72,.62,.44,'#f7c65a',kind=2); so=mat('#e5533d',.85,bump=('n_fine.png',6,'box',.35,.01),sheen=.4); s2=mat('#f06a50',.85,bump=('n_fine.png',6,'box',.35,.01),sheen=.4)
        rbox(None,(1.75,.72,.24),.07,so,(0,.72,.22),seg=5); rbox(None,(1.75,.26,.62),.10,so,(0,1.02,.56),seg=5)
        for x in(-1,1): rbox(None,(.25,.78,.48),.10,so,(x*.93,.70,.32),seg=5); rbox(None,(.78,.60,.15),.06,s2,(x*.40,.66,.385),seg=5); rbox(None,(.74,.18,.40),.075,s2,(x*.39,.86,.62),(rad(-10),0,0),seg=5); [cyl(None,.022,.03,.09,WD(),(x*.85,.72+q,.045)) for q in(-.28,.26)]
        rbox(None,(.32,.10,.32),.05,mat('#ffd23c',.9,sheen=.4),(-.66,.66,.60),(rad(-16),rad(12),0),seg=5); lampf(1.45,1.1); plant(-1.6,1.15,1.05); cyl(None,1.05,1.05,.03,mat('#f3e3c4',.95,sheen=.3),(0,-.25,0),seg=64)
        use('Lhome'); light('AREA',(-1.0,-2.4,2.0),72,'#ffdcb4',1.1,(0,.3,.8)); light('POINT',(1.4,.8,1.45),20,'#ffb866',.2); light('AREA',(-.7,1.4,1.7),16,'#7f9bff',.7,(0,0,.8)); light('AREA',(1.8,-1.6,1.3),10,'#9fb4ff',1.2,(0,0,.8))
        # ------------------------------------------------ aunt's kitchen
        use('kit'); room('#ffd98a','#e8f0f2',base='#ffffff'); window(.0,1.62,.86,.80,'day.png',e=1.35); cw=mat('#3fa99a',.5,coat=.2); tp=mat('#f7f2e6',.35,coat=.3)
        for i in range(5): x=-1.72+.86*i; rbox(None,(.84,.55,.80),.02,cw,(x,1.42,.42)); rbox(None,(.70,.02,.62),.012,mat('#54c0b0',.5,coat=.2),(x,1.14,.42)); ico(None,.02,mat('#f4c23c',.3,metal=.8),2,(x+.27,1.12,.60))
        rbox(None,(4.4,.60,.06),.015,tp,(0,1.40,.85))
        for x in(-1.35,1.35): rbox(None,(1.15,.36,.72),.02,cw,(x,1.5,1.98)); [rbox(None,(.50,.02,.60),.012,mat('#54c0b0',.5,coat=.2),(x+q,1.31,1.98)) for q in(-.27,.27)]
        for i in range(24): rbox(None,(.17,.012,.17),.006,mat('#ffffff',.3,coat=.4) if (i)%2 else mat('#ff9f7a',.3,coat=.4),(-2.06+.18*i,1.69,1.0))
        s.pot=empty(None,(-.78,1.32,.88)); cyl(s.pot,.17,.18,.20,mat('#e04545',.25,coat=.8),(0,0,.10)); cyl(s.pot,.19,.05,.05,mat('#c23636',.25,coat=.8),(0,0,.225)); ico(s.pot,.026,mat('#222222',.4),2,(0,0,.27)); torus(s.pot,.19,.014,mat('#222222',.4),(0,0,.15)); 
        for i,(x,c) in enumerate(((.62,'#ff8f3c'),(.78,'#6fbf4a'),(.95,'#e04545'))): cyl(None,.055,.05,.17+.03*(i%2),mat(c,.4,coat=.4),(x,1.38,.97)); cyl(None,.04,.04,.03,WD(),(x,1.38,1.07+.03*(i%2)))
        use('tab'); rbox(None,(1.7,.62,.05),.02,WD('#e6b27a'),(0,-.42,.50)); [cyl(None,.028,.022,.48,WD('#c98f5a'),(x,-.42+q,.24)) for x in(-.76,.76) for q in(-.22,.22)]
        s.food=empty(None,(.50,-.42,.525)); rbox(s.food,(.34,.24,.13),.035,mat('#4aa8ff',.3,coat=.6),(0,0,.065),seg=4); rbox(s.food,(.36,.26,.04),.018,mat('#ffffff',.4),(0,0,.145),seg=4); tube(s.food,[(-.14,0,.15),(-.11,0,.27),(.11,0,.27),(.14,0,.15)],.012,mat('#ffffff',.4)); s.steam=[ico(s.food,.03,mat('#ffffff',.9,alpha=.35),2) for _ in range(5)]
        use('Lkit'); light('AREA',(-1.7,-2.4,2.5),75,'#fff0d8',1.2,(0,0,.8)); light('AREA',(1.8,-1.6,1.7),24,'#ffd9e6',1.2,(0,0,.8)); light('AREA',(0,1.35,1.9),40,'#dff1ff',.8,(0,-.5,.8)); use('Lang'); light('AREA',(1.3,-1.4,.5),32,'#ff3a20',.6,(0,0,1.0)); light('AREA',(-1.3,-1.2,.5),24,'#ff3a20',.6,(0,0,1.0))
        # ------------------------------------------------ hospital
        use('hos'); room('#bfe6dc','#dfeeee',base='#ffffff'); rbox(None,(4.5,.02,.9),0,mat('#8fd0c4',.8),(0,1.69,.45)); window(.75,1.62,.70,.84,'day.png',e=1.3); wh=mat('#ffffff',.4,coat=.2); me=mat('#c9d3da',.25,metal=.9)
        cr=mat('#e04545',.5); rbox(None,(.40,.03,.40),.05,wh,(-.62,1.67,1.82)); rbox(None,(.26,.03,.08),.01,cr,(-.62,1.65,1.82)); rbox(None,(.08,.03,.26),.01,cr,(-.62,1.65,1.82))
        rbox(None,(1.02,1.85,.16),.06,wh,(-.12,.62,.46),seg=5); rbox(None,(1.06,.06,.75),.03,mat('#8fc7e8',.5),(-.12,1.56,.62)); rbox(None,(1.06,.05,.36),.03,mat('#8fc7e8',.5),(-.12,-.33,.42)); [cyl(None,.03,.03,.40,me,(-.12+x,.62+y,.2),bev=0) for x in(-.46,.46) for y in(-.82,.88)]
        rbox(None,(.72,.24,.52),.10,mat('#f6fbff',.9),(-.12,1.38,.76),(rad(-14),0,0),seg=5); s.blan=lathe(None,[(.001,.30),(.12,.295),(.26,.26),(.40,.16),(.46,.0)],mat('#4a90d9',.85,bump=('n_fine.png',5,'box',.4,.01)),32,20,(-.12,.48,.53)); s.blan.scale=(1.15,1.45,1.)
        cyl(None,.012,.012,1.75,me,(.62,1.2,.87),bev=0); tube(None,[(.50,1.2,1.75),(.62,1.2,1.78),(.74,1.2,1.75)],.010,me); rbox(None,(.15,.05,.24),.03,mat('#bfe6ff',.1,alpha=.75,coat=1),(.72,1.18,1.58)); cyl(None,.14,.12,.03,me,(.62,1.2,.02)); tube(None,[(.72,1.18,1.45),(.70,.9,.95),(.42,.75,.70)],.006,mat('#e9f6ff',.2))
        rbox(None,(.40,.10,.30),.03,mat('#e8eef2',.4),(-1.05,1.45,1.12)); quad(None,.33,.22,glow('#0b3a33',.6),(-1.05,1.395,1.13)); s.ecg=tube(None,[(-1.05+.03*(i-5),1.385,1.13+h) for i,h in enumerate((0,0,0,.02,-.02,.08,-.05,.01,0,0,0))],.004,glow('#5dff9a',2.5),res=1); rbox(None,(.45,.4,.9),.03,wh,(-1.05,1.42,.45))
        use('Lhos'); light('AREA',(-1.7,-2.2,2.5),72,'#f4fbff',1.3,(0,.4,.8)); light('AREA',(1.8,-1.4,1.9),30,'#d9f0ff',1.2,(0,.4,.8)); light('AREA',(0,1.3,2.6),30,'#ffffff',1,(0,.4,.8))
        # ------------------------------------------------ big phone + flying things
        use('jokes'); J=[('Талғат —\nбалғат!',1.15,.46),('ха-ха-ха!',1.0,.32),('тағы біреуі...',1.15,.32),('шутка!',.8,.32),('қатырдым ә?',1.12,.32),('Талғат —\nпалғат',1.1,.46),('ахахахах',1.05,.32),('шутка №27',1.05,.32),('ржу',.62,.32)]; s.J=[Bubble(a,w,h,False,.135) for a,w,h in J]
        use('big'); s.bj=Bubble('Талғат —\nбалғат!',1.5,.74,False,.235)
        use('okb'); s.okb=Bubble('OK',.62,.36,True,.20)
        use('fly'); s.fly=[]; 
        for i,(c,t) in enumerate((('#3f9be0','DOC'),('#ff6b4a','PDF'),('#35b36b','XLS'),('#8a5cf0','ZIP'))): e=empty(); rbox(e,(.30,.035,.38),.03,mat(c,.4,coat=.3),(0,0,0),seg=4); rbox(e,(.22,.04,.12),.01,mat('#ffffff',.6),(0,-.003,-.07)); text(e,t,.085,mat(c,.5),(0,-.026,-.07),ext=.003,bev=.0005,f=RB); [rbox(e,(.18-.04*k,.04,.022),.005,mat('#ffffff',.6),(-.02*k,-.003,.12-.05*k)) for k in range(2)]; s.fly.append(e)
        for i,im in enumerate(('day.png','night.png','day.png')): e=empty(); rbox(e,(.40,.03,.44),.012,mat('#ffffff',.5),(0,0,0)); quad(e,.34,.32,pic(im,.9 if im=='day.png' else 1.1),(0,-.017,.03)); s.fly.append(e)
        use('plane'); s.pl=empty(); wm=mat('#ffffff',.4,coat=.3); gm=mat('#c4dcf0',.5); obj(pymesh([(0,-.55,0),(.34,.35,.10),(-.34,.35,.10),(0,.35,-.14),(.05,.35,.06),(-.05,.35,.06)],[(0,1,4),(0,5,2)],wm,False),s.pl); obj(pymesh([(0,-.55,0),(0,.35,-.14),(.05,.35,.06),(-.05,.35,.06)],[(0,1,2),(0,3,1)],gm,False),s.pl)
    def confetti(s,t,on=True,y=0,k=1.):
        for j,b in enumerate(s.conf):
            i=np.arange(26); h=np.modf(np.sin(i*12.9898+j*78.23)*43758.5)[0]%1; g=np.modf(np.sin(i*39.3+j*11.1)*24634.6)[0]%1; x=(h-.5)*3.4+.12*np.sin(t*2.2+i); z=3.2-((g*3.4+t*.9*(.7+.5*h))%3.4); P=np.stack([x,y+(g-.5)*1.6+.4,z],1)
            if not on: P[:,2]=-50
            b.set(P,np.full(26,.022*k),np.stack([np.abs(np.cos(t*5+i))*.9+.15,np.full(26,.3),np.abs(np.sin(t*4+i*2))*.9+.2],1))
    def disco(s,t,on):
        for i,l in enumerate(s.dl): l.data.energy=(260*(.55+.45*sin(t*2*pi*2+i*2.1))) if on else 0; l.rotation_euler=((V((.6*sin(t*3+i*2),.0,.5))-l.location).to_track_quat('-Z','Y')).to_euler()
        s.ball.rotation_euler=(0,0,t*1.6)
    def drift(s,t):
        for i,(e,x,z) in enumerate(s.lb): e.location.z=z+.03*sin(t*1.2+i*1.7); e.location.x=x+.015*sin(t*.9+i)
    def steamf(s,t,on=True):
        for i,o in enumerate(s.steam): u=(t*.55+i/5)%1; o.location=(.05*sin(u*6+i),0,.17+.36*u); o.scale=(.6+1.2*u,)*3; o.hide_render=True
