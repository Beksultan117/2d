import sys
from chars import *; from setx import *
t0=time.time(); S=Snowman(); G=Lily(); X=SetX(); print('build',round(time.time()-t0,1),flush=True)
use('li'); 
use('Lnight'); light('AREA',(-5,-7,7),420,'#7fa6ff',4,(0,-1,0)); light('AREA',(5,-9,6),160,'#6f8fe0',4,(1,-1,.5))
use('Lwin'); light('AREA',(0,.55,1.45),34,'#ffb25e',1.0,(0,-2,.8),sy=1.1); light('POINT',(1.42,-.32,1.75),7,'#ffb060',.06)
use('Lin'); light('AREA',(-.9,1.6,2.1),26,'#ffbf7a',.8,(0,0,1.0)); light('AREA',(1.0,1.4,.9),9,'#ff9d52',.6,(0,0,1.0)); 
W=int(sys.argv[2]); setup(W,W*16//9,int(sys.argv[3]),int(sys.argv[4]),bloom=.35)
for w in sys.argv[1].split(','):
    X.flakes(3.0)
    if w=='1':
        show('snowman','X','Xcur','Xin','sky','flakes','Lnight','Lin','Xout'); world('#0d1c3c',1.0); X.fog.default_value=.5
        S.pose(y=-.40,yaw=pi,hp=.03,eye=(1.08,1.12),look=(0,.1),brow=(.55,.30),m=(.045,.0,.55)); camera((.10,2.35,1.36),(0,0,1.20),30,2.0,hand=0,foc=(0,-.1,1.1))
    if w=='2':
        show('snowman','X','Xcur','Xroom','Xout','sky','flakes','Lnight','Lwin'); world('#0d1c3c',1.0); X.door.rotation_euler=(0,0,0); X.fog.default_value=0
        S.pose(x=.05,y=-1.35,yaw=pi-.15,hp=.0); camera((-1.7,-6.3,1.7),(.55,-.3,1.35),33,2.0,hand=0)
    if w=='2b':
        show('snowman','X','Xcur','Xroom','Xout','sky','flakes','Lnight','Lwin'); world('#0d1c3c',1.0); X.fog.default_value=0
        S.pose(x=.0,y=-.98,yaw=pi-.55,hy=-.15,hp=.08,brow=(.6,.5),look=(-.1,.15),eye=(1.05,1.05),m=(.04,0,-.45)); camera((-1.75,-.78,1.22),(-.05,-.95,1.12),44,1.8,hand=0,foc=(-.2,-.85,1.15))
    if w=='3':
        show('snowman','lily','X','Xcur','Xroom','Xout','sky','flakes','Lnight','Lwin'); world('#0d1c3c',1.0); X.door.rotation_euler=(0,0,1.75)
        S.pose(x=.35,y=-1.05,yaw=pi-1.1,hy=.0); G.pose(x=2.22,y=-.05,z=.16,yaw=-.65,hy=-.15,L=(.34,-.12,.34),R=(-.34,-.12,.34),Lf=(0,.9,1),Rf=(0,.9,1),m=(.05,.75,.9),up=.95,brow=(.5,.1)); camera((-1.15,-3.0,1.35),(1.35,-.35,1.02),30,2.2,hand=0,foc=(2.2,-.1,1.1))
    t0=time.time(); render(f'../test/x{w}.png'); print('R',w,round(time.time()-t0,1),flush=True)
