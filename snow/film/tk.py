import sys
from chars import *; from setk import *
t0=time.time(); S=Snowman(); G=Lily(); H=SetH(); R=SetK(); print('build',round(time.time()-t0,1),flush=True)
W=int(sys.argv[2]); setup(W,W*16//9,int(sys.argv[3]),int(sys.argv[4]),bloom=.35); world('#2a2440',.25)
for w in sys.argv[1].split(','):
    if w=='8': show('snowman','lily','H','Lhall'); S.pose(x=0,y=-1.0,yaw=.0,m=(.06,.9,-.3),eyes=((.7,.75),(.7,.75)),brow=(.8,.5),melt=.7,wet=.8,L=(.5,-.1,1.0),R=(-.5,-.1,1.0),nose=(.5,.1)); G.pose(x=.30,y=-.55,yaw=.0,hy=-.2,m=(.05,.7,-.4),up=1.0,L=(-.1,-.2,.30),R=(-.25,-.2,.30)); camera((.12,-3.3,.62),(.05,-1,.78),24,2,hand=0)
    if w=='9': show('lily','K','Kmag','Kpud','Lknight'); R.door.rotation_euler=(0,0,0); G.pose(x=0,y=-.27,yaw=0,L=(.32,.02,.20),R=(-.32,.02,.20),Lf=(0,.8,.5),Rf=(0,.8,.5),m=(.04,.7,-.1),up=.9,brow=(.6,.4)); camera((0,-2.7,.95),(0,-.2,.92),29,2.8,hand=0)
    if w=='11': show('snowman','K','F','mist','Lkday','Lcold'); R.door.rotation_euler=(0,0,-2.0); S.pose(x=.0,y=.40,z=.155,yaw=.05,m=(.06,.45,-.35),brow=(-.35,-.42),L=(.33,-.30,.86),R=(-.40,-.12,.55)); R.fog(3.,1.); camera((0,-1.75,1.10),(0,.4,.98),28,2.8,hand=0,foc=(0,.15,1.2))
    if w=='12': show('K','Kmag','Lkday'); R.door.rotation_euler=(0,0,0); camera((0,-2.4,1.10),(0,-.1,1.08),30,2.8,hand=0)
    t0=time.time(); render(f'../test/k{w}.png'); print('R',w,round(time.time()-t0,1),flush=True)
