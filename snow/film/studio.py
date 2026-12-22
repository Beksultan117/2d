import sys; sys.argv=[sys.argv[0]]+sys.argv[1:]
from chars import *
t0=time.time(); S=Snowman(); G=Lily(); print('build',time.time()-t0)
use('st'); fl=mat('#6b7f8c',.8); rbox(None,(12,12,.1),0,fl,(0,0,-.05)); rbox(None,(12,.1,8),0,mat('#51626e',.9),(0,2.6,4))
light('AREA',(-1.8,-2.6,2.6),70,'#ffd9b0',1.2,(0,0,.8)); light('AREA',(2.4,-1.5,1.6),18,'#8fb6ff',1.5,(0,0,.8)); light('AREA',(1.2,1.8,2.4),45,'#ffc48a',.8,(0,0,.9)); world('#46566a',.35)
which=sys.argv[1]; W=int(sys.argv[2]); spp=int(sys.argv[3]); setup(W,W*4//3,spp,4,bloom=.3)
for w in which.split(','):
    if w=='s': S.pose(yaw=.25,hy=-.1,m=(.075,.55,.9),brow=(.5,.12)); show('snowman','st'); camera((0,-3.2,1.05),(0,0,.80),48,2,hand=0)
    if w=='sf': S.pose(yaw=.1,m=(.05,.0,-.5),brow=(.4,.45),look=(.3,.2)); show('snowman','st'); camera((0,-1.7,1.2),(0,0,1.16),50,2,hand=0)
    if w=='l': G.pose(yaw=-.25,hy=.15,m=(.045,.5,.9),up=.85,L=(.26,-.16,.30),R=(-.22,-.10,.02),Lf=(.05,.8,1)); show('lily','st'); camera((0,-3,.75),(0,0,.60),52,2,hand=0)
    if w=='lf': G.pose(yaw=-.12,m=(.040,.0,.9),up=.78,look=(.3,.1),brow=(.2,.0)); show('lily','st'); camera((0,-1.5,.95),(0,0,.90),56,2,hand=0)
    if w=='melt': S.pose(yaw=.2,melt=1,wet=1,m=(.06,.6,-.7),brow=(.6,.5),eye=(.6,.6),nose=(.7,.3),bk=(.25,.02,-.02,0)); show('snowman','st'); camera((0,-3.2,1.05),(0,0,.80),48,2,hand=0)
    if w=='both': S.pose(x=-.38,yaw=.2,hy=.4,shut='happy',m=(.07,.5,.9)); G.pose(x=.42,yaw=-.3,hy=-.35,up=.9,m=(.045,.6,.9),L=(.2,-.15,.38),R=(-.2,-.15,.38)); show('snowman','lily','st'); camera((0,-3.4,1.0),(0,0,.75),40,2,hand=0)
    t0=time.time(); render(f'../test/{w}.png'); print('R',w,round(time.time()-t0,1),flush=True)
