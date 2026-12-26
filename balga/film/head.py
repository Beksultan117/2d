import sys; from rbx import *
n=sys.argv[1]; use('t'); world('#5b6a88',.7); P={'damir':damir,'ake':ake,'apke':apke,'kol':kol}[n](); P.pose(rz=float(sys.argv[2])); k=1.3 if n=='ake' else 1
light('AREA',(-3,-4,5),420,'#ffe2bd',2.2,(0,0,1.4)); light('AREA',(5,2,4),420,'#7fa8ff',2,(0,0,1.4)); light('AREA',(-4,4,4),260,'#ff9ad0',2,(0,0,1)); camera((0,-3.0*k,1.45*k),(0,0,1.36*k),44,8,hand=0); setup(560,640,12,1,bloom=.2,exposure=.3); render('/home/user/2d/balga/test/h_%s.png'%n)
