from lib import *
def cookie(p,r,loc,rot=(0,0,0),seed=0,chips=9):
    e=empty(p,loc,rot); ico(e,r,mat('#d79a50',.85,noise=(12,'#a9682c',.8),bump=('n_mid.png',7,'box',.7,.01)),4,scl=(1,1,.22),amp=.05*r*4,freq=10/r*.05,seed=seed); g=random.Random(seed)
    for i in range(chips): a=i*2.4; q=r*.80*sqrt((i+.4)/chips); ico(e,r*.115*g.uniform(.8,1.2),mat('#3a1a0e',.35,coat=.4),2,(q*cos(a),q*sin(a),r*.19),(1,1,.75))
    return e
