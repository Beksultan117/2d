import json,os
# line starts (s) for narrator lines 0..8 and the snowman's two lines; cuts derived from them
D=dict(L=[.30,2.35,5.45,8.10,9.55,11.10,14.35,15.25,20.20],S=[23.35,24.90],
 cut=dict(s1=0,s2a=2.25,s2b=3.75,s3a=5.40,s3b=7.35,s4=8.05,s5=9.45,s6=11.05,s7=14.10,s8a=15.15,s8b=17.20,s9=18.30,s10=20.15,s11=21.60,s12=26.45,end=27.60))
f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'timing.json')
if os.path.exists(f): D=json.load(open(f))
C=D['cut']; NAMES=[k for k in C if k!='end']; ORDER=NAMES+['end']
def shot_at(t):
    for a,b in zip(ORDER,ORDER[1:]):
        if t<C[b]-1e-6: return a
    return NAMES[-1]
