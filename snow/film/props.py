from lib import *
RND=random.Random(11)
WHITE=lambda: mat('#f3efe6',.45,coat=.2)
def instance(src,p,loc=(0,0,0),rot=(0,0,0),scl=None): return link(bpy.data.objects.new('i',src.data if hasattr(src,'data') else src),p,loc,rot,scl)
# ------------------------------------------------ snow
SNOWG=lambda: mat('#dfe9f6',.7,bump=('n_fine.png',.9,'box',.5,.03),sheen=.2,uniq='g')
SNOWC=lambda: mat('#eef4fb',.65,bump=('n_fine.png',2.2,'box',.4,.015),sheen=.2,uniq='c')
def snowcap(p,w,d,h,loc,seed=0,rot=(0,0,0),nx=None,ny=None):
    """soft pillow of snow lying on a w x d top"""
    nx=nx or max(6,int(w/.05)); ny=ny or max(5,int(d/.05)); vs=[];fs=[]
    for j in range(ny+1):
        for i in range(nx+1):
            u=i/nx*2-1; v=j/ny*2-1; e=(1-abs(u)**5)**.5*(1-abs(v)**4)**.5; n=mnoise.fractal(V((u*w*1.4+seed*3.1,v*d*1.4,seed)),1,2,3); z=h*e*(1+.55*n); ov=.012*(1-e); vs.append((u*(w/2+ov),v*(d/2+ov),z-.012*(1-e)))
    for j in range(ny):
        for i in range(nx): a=j*(nx+1)+i; fs.append((a,a+1,a+nx+2,a+nx+1))
    return obj(pymesh(vs,fs,SNOWC()),p,loc,rot)
def bulb(p,c,loc,r=.022,on=9.,rot=(0,0,0),L=1.6):
    e=empty(p,loc,rot); ico(e,r,glow(c,on),2,(0,0,-r*1.2),(1,1,L)); cyl(e,r*.55,r*.62,r*1.0,mat('#1d3a2a',.5),(0,0,r*.45),seg=10,bev=0); return e
LC=['#ff3a2e','#ffc23a','#37d65c','#3aa0ff','#ff5cc8']
def string(p,pts,n,wire='#17301f',r=.022,on=9.,cols=LC,w=.0045,down=True):
    q=cat(pts,max(n*3,24)); tube(p,[tuple(a) for a in q[::3]],w,mat(wire,.6),res=4,bev=2); o=[]
    for i in range(n): a=q[int((i+.5)/n*(len(q)-1))]; o.append(bulb(p,cols[i%len(cols)],tuple(a),r,on,(RND.uniform(-.3,.3),RND.uniform(-.3,.3),0)))
    return o
# ------------------------------------------------ fir branch + tree
def branch_mesh(seed,m,n=230,droop=.16,stem=True):
    r=random.Random(seed); vs=[];fs=[]
    def needle(o,d,l,w):
        d=V(d).normalized(); s=d.cross(V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1)))).normalized()*w; a=len(vs); o=V(o); vs.extend([o-s,o+s,o+d*l*.6+s*.8,o+d*l,o+d*l*.6-s*.8]); fs.extend([(a,a+1,a+2,a+4),(a+4,a+2,a+3)])
    twigs=[((0,0,0),(1,0,0),1.0)]
    for k in range(4):
        for s in(-1,1): u=.25+.17*k; twigs.append(((u,0,-droop*u*u),(cos(.75),s*sin(.75),-.05),.44*(1-u*.55)))
    for (o,d,L) in twigs:
        d=V(d).normalized(); k=int(n*L)
        for i in range(k):
            u=(i+r.random())/k; a=r.uniform(0,2*pi); q=V(o)+d*L*u+V((0,0,-droop*(o[0]+L*u*d.x)**2+droop*o[0]**2)); f=1-.35*u; x=d.cross(V((0,0,1))).normalized(); y=x.cross(d); needle(q,d*.75+(x*cos(a)+y*sin(a))*1.0,.115*f,.0055)
    me=pymesh(vs,fs,m,False); return me
class Fir:
    def __init__(s,p,H,R,loc=(0,0,0),levels=15,snow=0,lights=0,balls=0,star=False,g1='#1f5a33',g2='#3d8a4a',seed=1,on=9.,per=15):
        s.o=empty(p,loc); m=mat(g1,.75,noise=(5,g2,.9),sheen=.1); B=[branch_mesh(seed*10+i,m) for i in range(3)]; r=random.Random(seed); cyl(s.o,.05*H,.012,H*.96,mat('#4a2f1d',.9),(0,0,H*.48),bev=0); s.bulbs=[]; tips=[]
        for l in range(levels):
            f=l/(levels-1); z=H*(.13+.83*f); rad_=R*(1-f)**.86+.05*R; n=max(5,int(per*(1-f*.72)))
            for i in range(n):
                a=(i+.5*(l%2)+r.uniform(-.2,.2))/n*2*pi; k=rad_*r.uniform(.88,1.1); dr=lp(.30,-.55,f)+r.uniform(-.08,.08); o=obj(B[r.randrange(3)],s.o,(0,0,z),(r.uniform(-.25,.25),dr,a),(k,max(.30,k)*.95,max(.30,k)*.95)); q=V((cos(a)*cos(dr),sin(a)*cos(dr),-sin(dr)))*k; tips.append((V((0,0,z))+q*.90,a,f,k))
                if snow and r.random()<snow: ico(s.o,.5,SNOWC(),2,tuple(V((0,0,z+.02))+q*.72),(k*.42,k*.34,.05+.04*k),amp=.05,freq=3,seed=i+l*9).rotation_euler=(0,dr,a)
        s.tips=tips; bc=['#c81e2b','#d9a22e','#d9a22e','#1f8f96','#c81e2b','#e8e4da']
        for i in range(balls):
            q,a,f,k=tips[int((i*.618%1)*len(tips))]; e=empty(s.o,tuple(q+V((cos(a)*.02,sin(a)*.02,-.055)))); rr=.042*(1-.35*f)*(1 if i%3 else 1.25); ico(e,rr,mat(bc[i%6],.12,metal=.55 if i%6!=5 else .2,coat=1,cr=.03),3); cyl(e,rr*.25,rr*.25,rr*.35,mat('#d6b25a',.3,metal=1),(0,0,rr*1.05),seg=12,bev=0)
        for i in range(lights):
            f=(i+.5)/lights; a=i*2.39996; z=H*(.12+.82*f); q=V((cos(a),sin(a),0))*(R*(1-f)**.86*.86+.03); e=empty(s.o,(q.x,q.y,z-.02-.05*(1-f)),(0,.3,a)); b=ico(e,.0165,glow(LC[i%5] if i%2 else '#ffcf7a',on),2,scl=(1,1,1.5)); s.bulbs.append(b)
        if star:
            vs=[(0,-.035,0),(0,.035,0)]+[(( .135 if i%2==0 else .056)*sin(i*pi/5),0,(.135 if i%2==0 else .056)*cos(i*pi/5)) for i in range(10)]; fs=[(0,2+i,2+(i+1)%10) for i in range(10)]+[(1,2+(i+1)%10,2+i) for i in range(10)]; s.star=obj(pymesh(vs,fs,mat('#ffd25a',.25,metal=.5,coat=1,em=2.6,emc='#ffb52e'),False),s.o,(0,0,H+.10))
def pine(p,H,R,loc,seed=0,snow=True):
    """background stylised pine: scalloped skirts with snow on top"""
    e=empty(p,loc,(0,0,seed*1.3)); g=mat('#17402f',.85,noise=(4,'#245a3c',.8)); cyl(e,.05*H,.04*H,.3*H,mat('#3b271a',.9),(0,0,.1*H),bev=0); n=5
    for l in range(n):
        f=l/n; z=H*(.14+.72*f); r=R*(1-f*.80); h=H*.34*(1-.35*f); k=9+seed%3
        def fn(co,a,u,ph=seed+l*1.7,k=k,r=r): q=1+.13*cos(k*a+ph)*min(1,co[2]*-1/h*1.2 if co[2]<0 else .0); return [co[0]*q,co[1]*q,co[2]-.10*r*(1+cos(k*a+ph))*(np.hypot(co[0],co[1])/r)**2]
        lathe(e,[(.002,0),(r*.30,-h*.28),(r*.66,-h*.68),(r,-h),(r*.93,-h*1.03),(r*.5,-h*.86),(.01,-h*.7)],g,36,16,(0,0,z+h),fn=fn)
        if snow: lathe(e,[(.002,.018),(r*.30,-h*.25),(r*.64,-h*.625),(r*.80,-h*.79),(r*.74,-h*.78),(r*.3,-h*.31)],SNOWC(),36,14,(0,0,z+h+.02),fn=lambda co,a,u,ph=seed+l*1.7,k=k,r=r,h=h: [co[0]*(1+.17*cos(k*a+ph)*np.hypot(co[0],co[1])/r),co[1]*(1+.17*cos(k*a+ph)*np.hypot(co[0],co[1])/r),co[2]-.10*r*(1+cos(k*a+ph))*(np.hypot(co[0],co[1])/r)**2])
    return e
def bow(p,s,m,loc,rot=(0,0,0)):
    e=empty(p,loc,rot,s)
    for x in(-1,1):
        tube(e,[(0,0,0),(x*.55,-.05,.42),(x*1.0,0,.18),(x*.6,.02,-.16),(0,0,0)],.0,m,flat=(.20,.02),res=8,tilt=pi/2); tube(e,[(0,0,0),(x*.35,-.03,-.45),(x*.55,0,-1.0)],.0,m,flat=(.17,.02),res=6,tilt=pi/2)
    ico(e,.2,m,3,(0,-.05,0),(1,.7,.95)); return e
def wreath(p,R,loc,rot=(0,0,0),g=None):
    e=empty(p,loc,rot); m=mat('#1f5a33',.75,noise=(6,'#3d8a4a',.9)); B=[branch_mesh(70+i,m,120,.1) for i in range(2)]; n=34
    for i in range(n):
        a=i/n*2*pi
        for k in(-1,0,1): obj(B[i%2],e,(R*cos(a),-.02,R*sin(a)),(0,-(a+pi/2+k*.62),0),(.20,.20,.20)).rotation_euler=Euler((k*.2,-(a+pi/2+k*.55),0))
    for i in range(9): a=i/9*2*pi+.3; ico(e,.021,mat('#d3202a',.15,coat=1),2,((R+.012)*cos(a),-.075,(R+.012)*sin(a)))
    bow(e,.095,mat('#c21f2c',.5,sheen=.5),(0,-.10,-R*1.0)); return e
def gift(p,s,c,rc,loc,rz=0,bowk=.5):
    e=empty(p,loc,(0,0,rz)); rbox(e,s,.012,mat(c,.45,coat=.25),(0,0,s[2]/2)); w=.16*min(s[0],s[1])+.012; m=mat(rc,.35,coat=.5,sheen=.3); rbox(e,(w,s[1]+.008,s[2]+.008),.004,m,(0,0,s[2]/2)); rbox(e,(s[0]+.008,w,s[2]+.008),.004,m,(0,0,s[2]/2)); bow(e,.12*bowk*2*min(1,max(s)/.3),m,(0,0,s[2]+.035)); return e
def lantern(p,loc,on=14.,s=1.):
    e=empty(p,loc,scl=s); k=mat('#1c1f24',.4,metal=.7); rbox(e,(.17,.17,.025),.006,k,(0,0,-.13)); rbox(e,(.17,.17,.025),.006,k,(0,0,.13)); cyl(e,.12,.02,.09,k,(0,0,.185),seg=4,bev=0,rot=(0,0,pi/4))
    for x in(-1,1):
        for y in(-1,1): rbox(e,(.014,.014,.25),.003,k,(x*.07,y*.07,0))
    ico(e,.036,glow('#ffbd62',on),3,(0,0,-.03),(1,1,1.6)); cyl(e,.03,.03,.06,mat('#f5ead2',.6),(0,0,-.10),bev=.004); return e
def garland(p,pts,n,m=None,k=.2,seed=0):
    m=m or mat('#1f5a33',.75,noise=(6,'#3d8a4a',.9)); B=[branch_mesh(90+i,m,110,.05) for i in range(2)]; q=cat(pts,n); r=random.Random(seed)
    for i in range(n):
        d=V(q[i+1])-V(q[i]); rt=d.to_track_quat('X','Z').to_euler()
        for s in(-1,1): obj(B[(i+s)%2],p,tuple(q[i]),(rt.x+r.uniform(-1,1),rt.y+r.uniform(-.25,.25),rt.z+s*.42+(pi if i%2 else 0)),(k,k,k))
def candle(p,loc,h=.12,r=.022,c='#f7efdd',on=16.):
    e=empty(p,loc); cyl(e,r,r*.96,h,mat(c,.5,sss=.4,ssc=.02),(0,0,h/2),bev=.004); f=ico(e,.011,glow('#ffb84a',on),3,(0,0,h+.026),(1,1,2.1)); cyl(e,.0015,.0015,.014,mat('#222222',.9),(0,0,h+.006),seg=6,bev=0); return f
