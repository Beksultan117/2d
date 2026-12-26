import sys; from rbx import *
W=int(sys.argv[1]); use('t'); names=sys.argv[2].split(','); world('#5b6a88',.7)
fn={'damir':damir,'ake':ake,'apke':apke,'kol':kol}
for i,n in enumerate(names): P=fn[n](); P.pose((i*1.55,0,0),rz=float(sys.argv[3]),R=(8,10,0,18),L=(-6,10,0,14),RL=(6,3,2),LL=(-6,3,6),head=(0,8,0))
if 'ham' in sys.argv[4:]: h=hammer(); h.scale=(ST,)*3; h.location=(-1.6,.2,.05)
rbox(None,(20,14,.1),0,mat('#4a4658',r=.35),(0,0,-.05)); n=len(names); light('AREA',(-3,-4,5),420,'#ffe2bd',2.2,(1,0,.8)); light('AREA',(5,2,4),420,'#7fa8ff',2,(1,0,1)); light('AREA',(-4,4,4),260,'#ff9ad0',2,(0,0,1))
x=(n-1)*1.55/2-(.6 if 'ham' in sys.argv[4:] else 0); camera((x,-7.4,1.5),(x,0,.95),float(sys.argv[5]) if len(sys.argv)>5 else 34,8,hand=0); setup(W,int(W*.62),16,4,bloom=.2,exposure=.3); render('/home/user/2d/balga/test/turn_%s.png'%names[0])
