import sys
from chars import *; from setl import *
t0=time.time(); S=Snowman(); G=Lily(); R=SetL(); print('build',round(time.time()-t0,1),flush=True)
W=int(sys.argv[2]); setup(W,W*16//9,int(sys.argv[3]),int(sys.argv[4]),bloom=.35); world('#2a2440',.25)
for w in sys.argv[1].split(','):
    R.tick(3.0)
    if w=='4': show('snowman','lily','L','Lliv'); S.pose(x=.12,y=.75,yaw=-.05,shut='happy',m=(.075,.6,.95),L=(.52,-.14,1.05),R=(-.52,-.14,1.02),Lf=(0,.8,0),Rf=(0,.8,0)); G.pose(x=-.62,y=.35,yaw=.35,hy=.2,up=.9,L=(.16,-.17,.36),R=(-.16,-.17,.36),m=(.045,.6,.95)); camera((-.05,-2.35,1.05),(.12,.8,.98),27,2,hand=0)
    if w=='6': show('snowman','lily','L','Lliv'); S.pose(x=R.fx,y=1.18,yaw=pi,shut='happy',m=(.055,.12,.9),L=(.22,-.42,.62),R=(-.22,-.42,.62),Lf=(-.1,.6,0),Rf=(-.1,.6,0),melt=.2,wet=.5); G.pose(x=R.fx-.62,y=.35,yaw=pi-.6,up=.8); camera((R.fx+.02,2.52,.50),(R.fx,1.1,.86),21,2.4,hand=0,foc=(R.fx,1.45,1.0))
    t0=time.time(); render(f'../test/l{w}.png'); print('R',w,round(time.time()-t0,1),flush=True)
