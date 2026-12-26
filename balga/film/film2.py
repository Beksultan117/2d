# Shots 16-39: father, sister, the duel, exile, the book, the one blow, the end card
from film1 import *
def aspear(): return blade(None,4.6,kind='spear',m=mat('#bff4ff',r=.12,metal=.6,em=.5,emc='#3fd8ff'),g=STEEL())
def flight(P=(0,0)):
    key((-2.0+P[0],-2.2+P[1],2.9),105,'#ffd2a6',.9,(P[0],P[1]-.2,1.7)); key((2.0+P[0],1.1+P[1],2.8),200,'#58c8ff',.8,(P[0],P[1],1.8)); key((-2.0+P[0],1.1+P[1],2.6),160,'#b070ff',.8,(P[0],P[1],1.7))
def lipsA(P,T): talk(P,'ake',T,'ake','ake_mid','ake_yell',.22,.55)
def s_nine():
    O=hall(seed=9,weapons=150); P=ake('ake_yell'); flight(); light('POINT',(0,-1.2,1.0),12,'#58e6ff',.2)
    def f(u,T):
        e=MOUTH['ake'][int(T*FPS)]; turn(O,T); crowd(O,T,.02); P.pose((0,0,0),4,lean=K(u,(0,2),(.35,13,'back'),(2.1,16)),head=(-2+4*e,K(u,(0,6),(1.2,-5)),2*sin(T*9)*e),R=K(u,(0,(20,26,0,40)),(.4,(58,30,0,78),'back')),L=K(u,(0,(20,26,0,40)),(.4,(24,46,0,50),'back')),RL=(8,6,4),LL=(-8,6,6)); cloth(P,T,.14); lipsA(P,T); k=u/2.1
        camera(V((-.12,lp(-2.65,-1.95,E(k,'o')),lp(1.30,1.45,k)))+shake(u,.40,.03,2)+shake(u,1.05,.03,2),(0,0,1.78),24,2.8,T,.9,lp(-.03,.05,k),(0,-.40,1.95))
    return f
def s_that():
    O=fallen(seed=9,w=150); A=ake('ake_yell'); D=damir('dam_sad'); H=hammer(crack=4); c=(.62,.15); crater((c[0],c[1]),rough('#2a2456','#4a4288',2,.55)); put(H,V((c[0],c[1],.36))+V((.42,-.30,.75)).normalized()*5.35*ST*1.05,V((-.42,.30,-.75)),.3,ST*1.05); flight((.1,1.7)); key((-1.6,-2.8,2.2),60,'#ffd9b0',1,(-.5,-.6,1.2)); S=aspear()
    def f(u,T):
        e=MOUTH['ake'][int(T*FPS)]; turn(O,T); crowd(O,T,.03); a=K(u,(0,(30,30,0,60)),(.75,(40,34,0,70)),(1.0,(74,8,0,4),'back')); A.pose((-.02,1.75,0),8,lean=K(u,(0,4),(1.0,14,'back'),(2.2,17)),twist=K(u,(.75,-12),(1.0,14,'back')),head=(-6+4*e,-6,0),R=a,L=(10,34,0,40),RL=(16,6,14),LL=(-14,8,10)); cloth(A,T,.16); lipsA(A,T); bpy.context.view_layer.update(); h=A.A['R'][2].matrix_world@V((0,-.1,-.35)); d=(V((c[0]-.05,c[1]+.35,.75))-h).normalized() if u>.75 else V((.15,-.45,.9)); put(S,h-d*.2,V((.15,-.45,.9)).lerp(d,sm(u,.75,1.0)),0,ST*1.15)
        D.pose((-.62,-.75,0),168,lean=K(u,(0,0),(1.0,0),(1.2,-7,'o')),head=(12,-14,0),R=(6,12,0,24),L=(6,12,0,30),RL=(4,6,4),LL=(-6,6,6),hipz=-.05); cloth(D,T,.08); k=u/2.25; camera(V((K(u,(0,.30),(2.25,.05)),-3.85,K(u,(0,1.10),(2.25,.95))))+shake(u,1.0,.04),(.04,1,K(u,(0,1.42),(2.25,1.48))),24,5,T,.6,.03,(0,1.4,1.6))
    return f
def s_once():
    O=hall(seed=9,weapons=170); A=ake('ake'); flight(); key((-.6,-2.6,1.5),60,'#ffd9b0',.8,(0,-.2,1.8)); S=aspear(); B=Boom((.98,-.10,.02),.40,None,40,2,c='#58e6ff',R=2.0,power=.6,da=.25,nd=8,lit=260)
    def f(u,T):
        e=MOUTH['ake'][int(T*FPS)]; turn(O,T); crowd(O,T,.02); z=K(u,(0,.55),(.25,.62),(.40,0,'i')); A.pose((0,0,0),-6,lean=K(u,(0,-3),(.4,5,'i'),(1.0,-5)),head=(4*e+K(u,(0,-4),(1.3,2)),K(u,(0,8),(1.3,0)),0),R=K(u,(0,(30,20,0,70)),(1.05,(20,20,0,80)),(1.45,(84,14,0,96),'back')),L=(40,40,0,64),RL=(2,12,2),LL=(-2,12,4)); cloth(A,T,.16,(.2,.5,0)); put(S,(.98,-.10,.98+z),(0,0,1),0,ST*1.15); reach(A,'L',(.98,-.10,1.20+z),(1,.4,-.5)); lipsA(A,T); B(u)
        camera(V((K(u,(0,.65),(2.2,.10)),K(u,(0,-3.9),(2.2,-3.3)),K(u,(0,.55),(2.2,.85))))+shake(u,.4,.06),(.05,0,K(u,(0,1.35),(2.2,1.50))),24,4,T,.6,K(u,(0,-.05),(2.2,.02)),(0,-.3,1.7))
    return f
def s_son():
    O=hall(seed=9,weapons=90); A=ake('ake'); k1=key((-1.4,-1.8,2.7),70,'#ffd2a6',.7,(0,-.3,1.9)); key((1.6,.9,2.6),190,'#58c8ff',.8,(0,0,1.9)); key((-1.6,.9,2.5),170,'#b070ff',.8,(0,0,1.9)); rd=key((.0,-1.2,.9),0,'#ff3a2a',.6,(0,-.2,1.9))
    def f(u,T):
        e=MOUTH['ake'][int(T*FPS)]; turn(O,T); crowd(O,T,0); j=.006*sin(T*60)*e; A.pose((j,0,0),2,lean=K(u,(0,6),(2.9,15)),head=(-4+5*e,K(u,(0,-7),(1.4,3),(2.9,0)),2*sin(T*7)*e),R=(20,20,0,40),L=(20,20,0,40)); cloth(A,T,.08); lipsA(A,T); q=sm(u,1.2,2.4); rd.data.energy=13*q; k1.data.energy=70*(1-.45*q)
        camera(V((K(u,(0,.14),(2.9,-.02)),K(u,(0,-1.85),(1.2,-1.65),(2.9,-1.42)),K(u,(0,1.62),(2.9,1.60))))+shake(u,2.10,.025,2),(0,0,K(u,(0,1.82),(2.9,1.80))),27,2.2,T,.8,K(u,(0,.06),(2.9,-.05)),(0,-.42,1.92))
    return f
def s_plead():
    O=hall(seed=5,weapons=170); P=apke('apk_c',(.6,1.0)); key((-1.8,-2.2,2.4),100,'#ffd9c0',1.2,(0,0,1.2)); key((1.8,1.2,2.6),180,'#8f9aff',.8,(0,0,1.4))
    def f(u,T):
        turn(O,T); crowd(O,T,.02); r=E(u/.5,'o'); y=lp(2.6,0,r); ph=u*16; s=sin(ph)*(1-r); P.pose((lp(.5,0,r),y,.10*abs(cos(ph))*(1-r)),K(u,(0,-10),(.6,4)),lean=K(u,(0,18),(.5,-6,'o'),(.85,4),(1.9,8)),twist=10*s,head=(4*sin(T*5),K(u,(0,0),(.7,-10),(1.9,6)),3*sin(T*3)),R=K(u,(0,(30,20,0,60)),(.55,(74,16,0,20),'back'),(1.9,(66,18,0,34))),L=K(u,(0,(-20,20,0,60)),(.6,(48,30,0,86)),(1.9,(58,26,0,92))),RL=(40*s,4,20*(1-r)),LL=(-40*s,4,20*(1-r))); cloth(P,T,.15,(.1,.5*(1-r),0)); talk(P,'apke',T,'apk_c','apk_w','apk_g',.3,.8)
        camera((K(u,(0,-.45),(1.9,-.10)),K(u,(0,-2.75),(1.9,-2.0)),K(u,(0,1.0),(1.9,1.28))),(.02,0,K(u,(0,1.30),(1.9,1.44))),27,3,T,.6,K(u,(0,-.05),(1.9,.02)),(0,-.2,1.45))
    return f
def s_shield():
    O=fallen(seed=9,w=150); A=ake('ake'); P=apke('apk_c',(.5,.9)); D=damir('dam_sad'); H=hammer(crack=3); put(H,(-1.02,1.0,1.70),(.06,-.05,-1),.3,ST*1.0); S=aspear(); flight((.3,.6)); key((-1.6,-2.4,2.2),80,'#ffd9b0',1,(0,.4,1.2)); 
    def f(u,T):
        turn(O,T); crowd(O,T,.02); A.pose((.98,-1.0,0),158,lean=2,head=(-8,8,0),R=(20,16,0,30),L=(6,20,0,30),RL=(4,6,2),LL=(-4,6,2)); cloth(A,T,.10); put(S,(1.62,-.85,1.2),(-.05,.05,1),0,ST*1.1)
        P.pose((.02,.45,0),12,lean=K(u,(0,-3),(.4,3),(1.5,5)),head=(K(u,(0,8),(1.5,10)),K(u,(0,18),(.9,14),(1.5,20)),3*sin(T*4)),R=(24,72,0,14),L=(30,64,0,20),RL=(4,12,4),LL=(-6,12,6)); cloth(P,T,.13); talk(P,'apke',T,'apk_c','apk_w','apk_g',.3,.8)
        D.pose((-.50,1.25,0),16,lean=6,head=(-4,K(u,(0,18),(1.5,6)),4),R=(30,10,0,70),L=(26,10,0,70),RL=(4,4,2),LL=(-4,4,2),hipz=-.1); D.face('dam_bl' if .5<u<.62 else 'dam_sad'); cloth(D,T,.06)
        camera((K(u,(0,-.55),(1.55,-.35)),K(u,(0,-3.15),(1.55,-2.75)),1.30),(.06,.5,1.28),26,4,T,.6,.03,(0,.4,1.4))
    return f
def s_step():
    O=hall(seed=5,weapons=90); P=apke('apk_g',(.5,.9)); A=ake('ake'); S=aspear(); g=(.05,-.62,.02); B=Boom(g,1.72,None,50,2,c='#58e6ff',R=2.2,power=.7,da=.25,nd=8,lit=320); key((-1.6,-2.4,1.8),90,'#ffd9c0',1.0,(0,-.2,.6)); key((1.8,1.0,2.6),180,'#8f9aff',.8,(0,0,1)); flight((1.6,1.2))
    def f(u,T):
        turn(O,T); crowd(O,T,0); s=K(u,(.55,0),(1.05,1,'io')); lift=sin(pi*cl((u-.55)/.5)); y=lp(.70,.38,s); A.pose((1.55,1.35,0),-22,lean=4,head=(-6,10,0),R=(60,12,0,40),L=(8,24,0,30),RL=(4,8,2),LL=(-4,8,2)); cloth(A,T,.1)
        P.pose((-.10,y,0),2,lean=K(u,(0,6),(1.0,12),(1.70,14),(1.82,-14,'o')),head=(K(u,(0,-4),(1.72,-16),(1.9,-22)),0,0),R=K(u,(0,(20,16,0,40)),(1.72,(40,16,0,50)),(1.85,(76,40,0,60),'o')),L=K(u,(0,(20,16,0,40)),(1.72,(40,16,0,50)),(1.85,(76,40,0,60),'o')),RL=(K(u,(.55,-4),(.8,34),(1.05,26),(1.80,20)),4,K(u,(.55,4),(.8,46),(1.05,4))),LL=(K(u,(.55,4),(1.05,-20)),4,K(u,(.55,4),(1.05,14))),hipz=-.05-.06*s); cloth(P,T,.12,(0,.3,0)); P.face('apk_c' if u<1.72 else 'apk_g')
        z=K(u,(1.40,2.6),(1.72,0,'i')); put(S,(g[0]+.55,g[1]+.20,1.36+z),(-.42,-.14,-1),0,ST*1.15); hide(S,u<1.42); B(u)
        camera(V((K(u,(0,-.75),(2.5,-.45)),K(u,(0,-2.2),(1.2,-2.1),(2.5,-2.9)),K(u,(0,.18),(1.3,.20),(2.5,.42))))+shake(u,1.72,.08),(.02,0,K(u,(0,.42),(1.2,.50),(2.0,1.02),(2.5,1.08))),25,3.2,T,.5,K(u,(0,-.05),(2.5,.05)),(0,-.1,.5))
    return f
def s_lift():
    O=fallen(w=170); st=rough('#2a2456','#4a4288',2,.55); P=damir('dam_grit'); H=hammer(crack=6); key((-2.0,-2.4,2.2),100,'#ffe0bf',1.2,(0,.0,1.1)); key((1.8,1.8,2.8),220,'#7fa0ff',.8,(0,0,1.4)); G=light('POINT',(0,-.5,2.0),0,'#ff8a2a',.3); Z=Sparks((.3,-.3,.4),120,'#ff9a3c',(.5,2.5),(1,6),2,life=1.6,g=3); rubble((.6,-.4),40,.4,1.6,st,4,(.05,.18))
    def f(u,T):
        k=sm(u,.10,1.25); j=.012*sin(T*66); turn(O,T); crowd(O,T,.05,9); a=V((lp(.05,-.05,k)+j,lp(-.40,-.22,k),lp(.80,1.68,k))); d=dirp(lp(52,30,k),lp(-24,72,k)); P.pose((j*.5,0,0),-8,lean=lp(24,-9,k),twist=lp(14,0,k),head=(lp(-6,16,k),lp(18,6,k),0),RL=(18,14,20),LL=(-14,16,18),hipz=lp(-.45,-.12,k)); hd,_=hold(P,H,a,d,.4,ST*1.05); cloth(P,T,.12,(.2,.3,.1)); P.face('dam_grit'); G.location=hd+V((-.1,-.7,.1)); G.data.energy=30+60*k; Z(u-.12)
        camera(V((K(u,(0,-.55),(1.55,.10)),K(u,(0,-3.0),(1.55,-3.35)),K(u,(0,.30),(1.55,.26))))+V((j*.4,0,0)),(.08,0,K(u,(0,1.05),(1.55,1.62))),22,4,T,.6,K(u,(0,.07),(1.55,-.04)),(0,-.2,1.2))
    return f
DUEL=((-.95,0,0),84)
def duel(seed=7):
    O=fallen(seed=seed,w=170); D=damir('dam_grit'); A=ake('ake'); H=hammer(crack=6); key((-1.6,-2.8,2.6),130,'#ffe0bf',1.2,(-.6,0,1.1)); key((2.2,-2.2,2.9),110,'#ffd2a6',1.0,(1.0,0,1.7)); key((0,2.4,3.4),300,'#8f9aff',1.2,(0,0,1.3)); return O,D,A,H
def s_miss1():
    O,D,A,H=duel(); hit=.86; L,rz=DUEL
    def a(u): return V((K(u,(0,-.25),(.5,-.34),(hit,.16,'i')),K(u,(0,-.22),(.5,.02),(hit,-.40,'i')),K(u,(0,1.10),(.5,1.18),(hit,.74,'i')))),dirp(K(u,(0,-120),(.5,-152),(.62,-120,'i'),(hit,22,'lin')),K(u,(0,12),(.5,26),(.7,14),(hit,-23,'i')))
    fn=headfn(L,rz,a); p,q=fn(hit); g=((p+q)/2); B=Boom((g.x,g.y,.03),hit,None,130,5,c='#ff9a3c',R=3.6,power=1.05,da=.17,nd=16,life=1.3); TR=Trail(fn,'#ff9a3c',16,.16,6)
    def f(u,T):
        turn(O,T); crowd(O,T,.05,9); m=E((u-.52)/.26,'o'); ax=lp(1.05,1.42,m); A.pose((ax,lp(.05,.55,m),.12*sin(pi*cl((u-.52)/.26))),K(u,(0,-82),(.8,-62),(2.1,-54)),lean=K(u,(0,0),(.62,-10),(1.0,2)),twist=K(u,(.5,0),(.7,-26),(1.2,0)),head=(K(u,(0,-6),(1.2,-12)),K(u,(0,0),(1.3,-10)),0),R=(-24,10,0,60),L=(-24,10,0,60),RL=(6,6,4),LL=(-6,6,6)); cloth(A,T,.14,(0,.9*exp(-3*max(0,u-.6))*(u>.5),0),7); lipsA(A,T)
        A_,d=a(u); D.pose(L,rz,lean=K(u,(0,4),(.5,-8),(hit,26,'i'),(2.1,20)),twist=K(u,(0,-26),(.5,-44),(hit,22,'i')),head=(K(u,(0,2),(hit,-6),(1.4,14)),K(u,(0,26),(.5,42),(hit,-10),(1.5,6)),0),RL=(18,12,20),LL=(-18,14,18),hipz=K(u,(0,-.15),(hit,-.42,'i'))); hold(D,H,A_,d,.4); cloth(D,T,.12,(.0,.7*(.5<u<1.2),0),8); D.face('dam_grit' if u<1.25 else 'dam_gasp'); B(u); TR(u); TR.o.hide_render=not .45<u<hit+.12
        camera(V((K(u,(0,-.45),(.86,.25),(2.1,.05)),K(u,(0,-4.4),(.86,-4.0),(2.1,-4.3)),K(u,(0,.80),(2.1,1.0))))+shake(u,hit,.13),(K(u,(0,-.05),(.86,.25),(2.1,.28)),0,1.22),20.5,5,T,.6,K(u,(0,.08),(.86,-.07),(2.1,.0)),(0,0,1.2))
    return f
def s_throat():
    O=fallen(w=110); D=damir('dam_gasp'); A=ake('ake_cold'); S=aspear(); key((-1.8,-2.0,2.4),95,'#ffe0bf',1.0,(-.3,0,1.4)); key((1.6,-.8,2.2),70,'#58c8ff',.7,(-.3,0,1.4)); key((.8,2.8,3.2),260,'#8f9aff',1,(.6,1,1.6)); B=Bits(120,glow('#ffe6a8',7),1); R=np.random.default_rng(6); b=R.uniform(-1,1,(120,3))*(1.6,1.6,1.1)+(0,.4,1.5); Z=Sparks((-.02,-.24,1.44),26,'#ff5a4a',(.3,1.2),(-.5,1),1,life=.6,g=3,size=(.004,.010))
    def f(u,T):
        sl=.12+.88*exp(-7*u); turn(O,T); crowd(O,T,0); D.pose((-.30,.05,0),K(u,(0,48),(.2,40)),lean=K(u,(0,2),(.22,-11,'o'),(2,-9)),head=(K(u,(0,0),(.22,10,'o')),K(u,(0,8),(.22,-20,'o'),(2,-14)),-3),R=(30,20,0,60),L=(30,30,0,70)); cloth(D,T*.3,.08); D.face('dam_gasp' if u<.22 else 'dam_cut'); A.pose((1.15,1.25,0),-46,lean=18,twist=-14,head=(-6,10,0),R=(60,10,0,20),L=(30,20,0,70),RL=(30,8,30),LL=(-24,8,10),hipz=-.2); cloth(A,T*.4,.1); A.face('ake_cold')
        tip=V((-.06,-.12,1.47)); d=V((-.72,-.66,-.10)).normalized(); x=K(u,(0,1.5),(.22,0,'i'),(2,.03)); L=1.5+4.6*.55; put(S,tip-d*(L*ST*1.15+x),d,0,ST*1.15); reach(A,'R',tip-d*(2.15+x),(-1,.4,-.4)); reach(A,'L',tip-d*(1.62+x),(1,.3,-.6)); Z((u-.22)*.6); B.set(b+(0,0,.02*u),.006+.004*np.sin(np.arange(120)+T))
        camera(V((K(u,(0,-.62),(2,-.40)),K(u,(0,-2.1),(.22,-1.9,'o'),(2,-1.55)),1.42))+shake(u,.22,.05),(K(u,(0,.10),(2,.0)),0,1.47),27,2.0,T,.4,K(u,(0,.08),(2,.03)),(-.2,-.2,1.47))
    return f
def s_scar():
    O=fallen(w=90); D=damir('dam_cut'); S=aspear(); k1=key((-1.6,-2.0,2.4),95,'#ffe0bf',1.0,(0,0,1.4)); key((1.5,.9,2.2),190,'#58c8ff',.7,(0,0,1.4)); key((-1.5,1,2.4),120,'#b070ff',.8,(0,0,1.4))
    def f(u,T):
        turn(O,T); crowd(O,T,0); D.pose((0,0,0),K(u,(0,10),(2.4,0)),lean=K(u,(0,-8),(1.2,2),(2.4,8)),head=(K(u,(0,8),(1.0,2),(1.9,-10)),K(u,(0,-12),(1.4,4)),K(u,(0,-3),(2.4,3))),R=(20,16,0,50),L=(20,16,0,50)); cloth(D,T,.06); D.face('dam_cut' if u<1.05 else 'dam_cutbl' if u<1.2 or 2.05<u<2.2 else 'dam_cut2'); x=K(u,(0,0),(.35,0),(1.0,1.4,'i')); d=V((-.80,-.35,-.08)).normalized(); put(S,V((.36,-.36,1.44))-d*((1.5+4.6*.55)*ST*1.15+x),d,0,ST*1.15)
        camera((K(u,(0,-.10),(2.4,.10)),K(u,(0,-1.38),(2.4,-1.12)),K(u,(0,1.36),(2.4,1.40))),(K(u,(0,.02),(2.4,.0)),0,K(u,(0,1.44),(2.4,1.40))),29,2.0,T,.5,K(u,(0,-.05),(2.4,.03)),(0,-.26,1.45))
    return f
def s_miss2():
    O,D,A,H=duel(); hit=.68; L,rz=(-.85,0,0),76
    def a(u): return V((0,K(u,(0,-.20),(.42,.05),(hit,-.44,'i')),K(u,(0,1.2),(.42,1.52),(hit,.72,'i')))),dirp(4,K(u,(0,60),(.42,122),(hit,-22,'i')))
    fn=headfn(L,rz,a); p,q=fn(hit); g=(p+q)/2; B=Boom((g.x,g.y,.03),hit,None,150,8,c='#ff9a3c',R=4,power=1.2,da=.17,nd=18,life=1.2); TR=Trail(fn,'#ff9a3c',16,.16,6)
    def f(u,T):
        turn(O,T); crowd(O,T,.06,10); m=cl((u-.40)/.62); z=1.05*4*m*(1-m); A.pose((lp(.62,1.35,E(m,'io')),lp(0,.70,E(m,'io')),z),K(u,(0,-78),(.6,-70),(1.1,-48)),lean=K(u,(0,0),(.5,16),(1.0,14),(1.4,2)),head=(-8,K(u,(0,0),(1.2,-8)),0),R=K(u,(0,(-20,10,0,60)),(.6,(-50,40,0,20)),(1.2,(-20,10,0,60))),L=K(u,(0,(-20,10,0,60)),(.6,(-50,50,0,20)),(1.2,(-20,10,0,60))),RL=K(u,(.35,(6,6,4)),(.6,(74,10,90)),(1.0,(20,8,24)),(1.4,(4,6,4))),LL=K(u,(.35,(-6,6,6)),(.6,(50,10,100)),(1.0,(10,8,30)),(1.4,(-4,6,4)))); cloth(A,T,.16,(0,.3,1.0*(m>0 and m<.8)),8); lipsA(A,T)
        A_,d=a(u); D.pose((L[0],L[1],.16*sin(pi*cl((u-.25)/(hit-.25)))),rz,lean=K(u,(0,0),(.42,-22),(hit,34,'i'),(1.7,28)),head=(K(u,(0,0),(.42,14),(hit,-4),(1.2,20)),0,0),RL=K(u,(0,(14,10,16)),(.45,(-20,12,60)),(hit,(30,12,40))),LL=K(u,(0,(-14,12,14)),(.45,(20,12,50)),(hit,(-26,14,20))),hipz=K(u,(0,-.1),(.42,0),(hit,-.5,'i'))); hold(D,H,A_,d,0); cloth(D,T,.12,(0,.8*(.4<u<1),.4*(.3<u<.7)),8); D.face('dam_grit'); B(u); TR(u); TR.o.hide_render=not .40<u<hit+.12
        camera(V((K(u,(0,.55),(1.7,-.10)),K(u,(0,-3.9),(hit,-4.3),(1.7,-4.5)),K(u,(0,.34),(1.7,.62))))+shake(u,hit,.16),(K(u,(0,-.10),(1.7,.18)),0,K(u,(0,1.35),(.55,1.65),(1.7,1.20))),20.5,5,T,.6,K(u,(0,-.07),(1.7,.06)),(0,0,1.2))
    return f
def s_miss3():
    O,D,A,H=duel(); c=.72; rel=1.18; L0=V((-.98,-.05,0)); hd0=V((.90,-.02,1.12)); W=Ring(hd0,'#58e6ff',2.6,.5,(0,pi/2,0),11); W2=Ring(hd0,'#ffd08a',1.6,.4,(0,pi/2,0),11); Z=Sparks(hd0,140,'#ffd08a',(1,6),(-3,5),3,e=13); Z2=Sparks(hd0,160,'#8ff4ff',(3,10),(-1,4),4,dirn=(-1,-.2),spread=.5,e=13); DU=Dust((-.5,-.1,.1),16,'#b9a4e0',.3,.55,4,(.5,1.1),(2,5),(.1,.9),dirn=(-1,-.35),spread=.6); G=light('POINT',tuple(hd0+V((0,-.6,.2))),0,'#8ff4ff',.3)
    def a(u): return V((0,-.42,1.12)),dirp(0,K(u,(0,-6),(c,2)))
    def rz(u): return K(u,(0,-300),(.22,-286),(c,88,'i'))
    def fn(u):
        r=rz(min(u,c)); M=Matrix.Rotation(rad(r),4,'Z'); A_,d=a(min(u,c)); p=L0+M@A_; q=M.to_3x3()@d; o=p-q*.42; return o+q*4.1*ST*1.05,o+q*6.5*ST*1.05
    TR=Trail(fn,'#ff9a3c',22,.22,2.6)
    def f(u,T):
        turn(O,T); crowd(O,T,.05,9); d=max(0,u-c); b=max(0,u-rel); A.pose((1.52,.02,0),-88,lean=K(u,(0,0),(c,8),(rel,2),(rel+.10,16,'o'),(2.2,4)),twist=K(u,(0,0),(c,16),(rel,6),(rel+.1,26,'o')),head=(-4,0,0),L=(-20,12,0,50),R=(80,6,0,20),RL=(16,8,12),LL=(-14,8,8),hipz=-.05); lipsA(A,T); cloth(A,T,.16,(0,1.4*exp(-4*d)*(d>0),.2),8)
        fl=E(b/.62,'o'); jz=.55*4*(q:=cl(b/.55))*(1-q); L=L0+V((.05*fl,-1.35*fl,jz)); r=rz(min(u,c)); j=.02*sin(u*90)*(0<d)*(b==0)*exp(-3*d); D.pose(L+V((j,0,0)),r if b==0 else 88-40*fl,lean=K(u,(0,8),(c,12),(rel,14),(rel+.12,-46,'o'),(rel+.6,-30),(2.2,10)),twist=K(u,(0,-10),(c,0)),head=(K(u,(0,0),(rel,0),(rel+.15,20)),K(u,(c,0),(rel,0),(2.2,30)),0),RL=K(u,(0,(12,14,16)),(rel,(20,12,16)),(rel+.15,(70,14,50)),(2.0,(60,14,96))),LL=K(u,(0,(-12,14,16)),(rel,(-20,12,16)),(rel+.15,(50,20,60)),(2.0,(-14,14,70))),hipz=K(u,(0,-.12),(rel+.35,-.1),(rel+.6,-.75),(2.2,-.62)))
        A_,dr=a(min(u,c)); 
        if b>0: A_=V((0,lp(-.42,-.36,fl),lp(1.12,.85,fl))); dr=dirp(lp(0,35,fl),lp(2,64,fl) if b<.35 else K(b,(.35,50),(.62,-14,'i'),(1.1,-20)))
        hold(D,H,A_,dr,pi/2,ST*1.05); reach(A,'R',hd0+V((.30,0,0)) if u<rel+.12 else V((.72,-.02,1.25)),(-.8,.4,-.6)) if u>.35 else None
        cloth(D,T,.12,(0,-.9*(b>0)*(b<.6),.6*(b>0)*(b<.6)),8); D.face('dam_grit' if u<c+.1 else 'dam_cut' if u<rel+1.0 else 'dam_cut2'); [q_(d if d>0 else -1) for q_ in(W2,Z)]; [q_(b if b>0 else -1) for q_ in(W,Z2)]; DU(b-.40 if b>0 else -1); G.data.energy=420*exp(-7*d)*(d>0)+700*exp(-6*b)*(b>0); TR(u); TR.o.hide_render=not .2<u<c+.1
        camera(V((K(u,(0,-.30),(c,.35),(rel,.40),(2.2,-.35)),K(u,(0,-4.5),(c,-3.6,'i'),(rel,-3.3),(rel+.3,-4.7,'o'),(2.2,-5.1)),K(u,(0,1.3),(c,.9),(2.2,.62))))+shake(u,c,.10)+shake(u,rel,.16),(K(u,(0,-.1),(c,.25),(rel,.35),(rel+.5,.05),(2.2,-.10)),0,K(u,(0,1.15),(2.2,1.10))),21,5,T,.6,K(u,(0,.05),(c,-.08),(2.2,.04)),(0,-.2,1.2))
    return f
def s_leave():
    O=fallen(seed=9,w=120); A=ake('ake_cold'); flight(); S=aspear(); D=Dust((.0,1.4,.1),12,'#b9a4e0',.22,.5,4,(.6,1.2),(.2,.8),(.1,.5),life=4)
    def f(u,T):
        t=sm(u,1.75,2.6); turn(O,T); crowd(O,T,0); A.pose((lp(0,.10,t),lp(0,.35,t),.03*abs(sin(u*6))*t),lp(-4,120,t),lean=K(u,(0,0),(1.2,6)),twist=18*sm(u,1.6,1.95)*(1-t),head=(K(u,(0,-12),(1.7,-9),(2.2,0)),K(u,(0,4),(1.5,0),(1.9,40),(2.6,0)),0),R=(10,14,0,20),L=(16,24,0,50),RL=(16*t,6,10*t),LL=(-16*t,6,14*t)); cloth(A,T,.14,(-1.5*sin(pi*t),.6*sin(pi*t),0),6); put(S,A.root.location+V((.95*cos(rad(lp(-4,120,t))),.95*sin(rad(lp(-4,120,t))),1.05)),(0,0,1),0,ST*1.15); reach(A,'L',A.root.location+V((.95*cos(rad(lp(-4,120,t))),.95*sin(rad(lp(-4,120,t))),1.2)),(1,.4,-.5)); talk(A,'ake',T,'ake_cold','ake_coldo','ake_coldo',.2,.6); D(u+.4)
        camera((K(u,(0,.18),(2.6,.0)),K(u,(0,-2.35),(1.8,-1.95),(2.6,-2.5)),K(u,(0,1.12),(2.6,1.25))),(.02,0,K(u,(0,1.72),(2.6,1.68))),25,2.8,T,.4,K(u,(0,-.04),(2.6,.02)),(0,-.35,1.9))
    return f
def kneel(P,H,loc,rz,u,T,face,look=-16):
    b=.012*sin(T*2.2); P.pose((loc[0],loc[1],0),rz,lean=16+80*b,head=(look,-6,0),RL=(70,8,86),LL=(-4,10,86),hipz=-.80+b,L=(38,4,-20,44)); hold(P,H,V((-.62,-.40,1.02+b*.3)),V((-.02,.08,-1)),.3,ST*1.0,hands='R'); P.face(face); cloth(P,T,.06)
def s_right():
    O=fallen(w=110); P=damir('dam_cut2'); H=hammer(crack=2.2); key((-1.8,-2.2,2.4),80,'#cfd8ff',1.0,(0,0,1)); key((1.7,1.4,2.6),190,'#7fa0ff',.8,(0,0,1)); G=light('POINT',(-.1,-.9,.5),14,'#ff8a2a',.3); rubble((0,0),50,.8,2.4,rough('#2a2456','#4a4288',2,.55),5,(.05,.2)); D=Dust((0,.8,.1),12,'#b9a4e0',.2,.5,4,(.6,1.3),(.2,.8),(.1,.5),life=6); TR_=ico(None,.018,mat('#d8f4ff',r=.05,em=1.2),2)
    def f(u,T):
        turn(O,T); crowd(O,T,0); kneel(P,H,(0,0),12,u,T,'dam_cutbl' if 1.15<u<1.45 else 'dam_cut2',K(u,(0,-20),(1.0,-24),(1.7,-8),(2.75,-12))); D(u+.8); bpy.context.view_layer.update(); q=P.head.matrix_world@V((.38,-.80,-.10)); z=max(0,u-1.45); TR_.location=q-V((0,.004*z,min(.16,.08*z)+2.6*max(0,z-.45)**2)); TR_.scale=(1,1,1.35); TR_.hide_render=u<1.45 or TR_.location.z<.02
        camera((K(u,(0,.70),(2.75,.30)),K(u,(0,-2.55),(2.75,-1.75)),K(u,(0,.55),(2.75,.86))),(K(u,(0,-.02),(2.75,.03)),0,K(u,(0,.92),(2.75,1.08))),26,2.6,T,.4,K(u,(0,.05),(2.75,.0)),(0,-.3,1.1))
    return f
def s_what():
    O=fallen(w=150); D=damir('dam_cut2'); H=hammer(crack=5); A=ake('ake_cold'); key((-2.0,-2.6,2.6),70,'#ffd2a6',1,(-.8,-1,1.8)); key((1.7,-.6,2.6),90,'#8f9aff',.8,(.4,.8,1)); L0=V((.40,.75,0)); pts=[V((.42,1.3,.02))]; R=R_(4)
    for i in range(16): pts.append(pts[-1]+V((R.uniform(-.42,.42)-pts[-1].x*.12,.62,0)))
    cr=tube(None,pts,.05,glow('#ff8a2a',10),[1.0]*4+[1.4]*9+[1]*4,res=1,bev=1); cr.data.bevel_factor_mapping_end='SPLINE'; br=[]
    for i in range(3,15,2): p=pts[i]; s=R.choice((-1,1)); t=tube(None,[p,p+V((s*.5,.35,0)),p+V((s*.95,.45,0)),p+V((s*1.6,.9,0))],.03,glow('#ff8a2a',10),[1,.8,.5,.1],res=1,bev=1); br.append((t,i))
    big=1.86; B=Boom((0,10.5,.3),big,None,170,4,c='#ffb04a',R=9,power=2.6,da=.42,nd=24,life=2.4,lit=9000); B2=Boom((.4,1.5,.02),.30,None,40,6,c='#ff8a2a',R=1.4,power=.5,da=.2,nd=6,ring=False,lit=120); FL=light('POINT',(0,8,5),0,'#ffc070',1)
    def f(u,T):
        d=max(0,u-1.20); fall=max(0,min(1,(u-1.20)/(big-1.20)))**2; turn(O,T,.1); O['A'].location=(0,13-1.5*fall,6.2-4.6*fall); O['A'].rotation_euler=(-.55*fall-.05*sin(u*40)*(.9<u<1.3),.35*fall,0); O['halo'].hide_render=u>1.3; crowd(O,T,.0+.12*(u>1.3),12)
        for i,o in enumerate(O['orb']): o.scale=(1+.25*fall*(i%2),1,1+.1*fall)
        k=cl((u-.30)/.75); cr.data.bevel_factor_end=max(.001,k); [setattr(t,'hide_render',k<i/16) for t,i in br]; FL.data.energy=3000*exp(-2*max(0,u-big))*(u>big)
        kneel(D,H,L0,176,u,T,'dam_cut2',K(u,(0,-14),(1.0,-10),(1.7,12))); y=180; A.pose((-1.02,lp(-.15,-.55,cl(u/1.1)),.03*abs(sin(u*7))*(u<1.1)),10,lean=4,twist=K(u,(1.35,0),(1.75,-26,'o')),head=(K(u,(0,-10),(1.6,2)),K(u,(0,0),(1.35,0),(1.70,-46,'o')),0),R=(8,14,0,24),L=(14,14,0,40),RL=(14*sin(u*7)*(u<1.1),6,6),LL=(-14*sin(u*7)*(u<1.1),6,6)); A.face('ake_cold' if u<1.5 else 'ake_mid' if u<2.5 else 'ake'); cloth(A,T,.12,(0,.8*(u>big)*exp(-1.5*max(0,u-big)),0),6); B(u); B2(u)
        camera(V((K(u,(0,.10),(3.15,.32)),K(u,(0,-3.55),(1.2,-3.9),(3.15,-4.5)),K(u,(0,.95),(3.15,1.55))))+shake(u,.3,.03)+shake(u,big,.12,2.6),(K(u,(0,-.05),(3.15,-.06)),3,K(u,(0,1.35),(1.5,2.0),(3.15,1.85))),23,7,T,.5,K(u,(0,.03),(3.15,-.03)),(0,0,1.3))
    return f
# ------------------------------------------------ the forest, the book
def walk(P,ph,loc,rz,lean=10,k=1,**kw): s=sin(ph); P.pose(loc,rz,lean=lean,RL=(24*s*k,4,6+26*max(0,-cos(ph))),LL=(-24*s*k,4,6+26*max(0,cos(ph))),hipz=-.08+.05*abs(cos(ph)),**kw)
def s_exile():
    forest(); P=damir('dam_cut2',True); H=hammer(crack=3); key((-2.4,-1.8,2.8),130,'#7fd0ff',1.0,(0,0,1)); key((1.6,2.2,2.8),240,'#6fb8ff',.9,(0,0,1.1)); Z=Sparks((0,0,0),1,'#ffb04a'); B=Bits(40,glow('#ff9a3c',9),1); R=np.random.default_rng(3); r=R.uniform(size=(40,4)); G=light('POINT',(0,0,0),14,'#ff8a2a',.2)
    def f(u,T):
        y=lp(-1.35,.35,u/1.95); walk(P,u*6.2,(-.05,y,0),K(u,(0,184),(1.95,176)),12,.9,head=(-14,4*sin(u*3),0),L=(10*sin(u*6.2),12,0,20)); hd,_=hold(P,H,V((-.52,.14,.70)),dirp(-172,-22.5),pi/2,ST*1.05,hands='R'); cloth(P,T,.13,(.2,.35,0),4); q=(u*2.2+r[:,3])%1; p=np.stack([hd.x+(r[:,0]-.5)*.7+(r[:,1]-.5)*q*.6,hd.y-.1-q*.5*r[:,2],.03+q*(1-q)*1.0*r[:,2]],-1); B.set(p,.009*(1-q)); G.location=hd+V((0,-.2,.15))
        camera((K(u,(0,.62),(1.95,.42)),-5.0+.45*u/1.95,K(u,(0,.46),(1.95,.62))),(K(u,(0,-.05),(1.95,-.02)),0,1.05),23,3.6,T,.5,K(u,(0,.04),(1.95,-.03)),(0,y,1))
    return f
def s_road():
    forest(); P=damir('dam_cut2',True); H=hammer(crack=3); key((-2.0,-2.6,2.4),95,'#9fd8ff',1.0,(0,-.4,1.2)); key((1.9,1.4,2.6),260,'#4fe8ff',.9,(0,-.2,1.2)); key((1.4,-2.4,1.0),26,'#ff8ad0',.8,(0,-.4,1.1)); st=1.42
    def f(u,T):
        w=u*5.4; y=lp(.95,-.75,u/3.4); tr=sin(pi*cl((u-st)/.55)); walk(P,w,(.02,y,0),K(u,(0,4),(3.4,-4)),14+16*tr,.8,head=(-12-10*tr,K(u,(0,-5),(3.4,7)),4*sin(w*.5)),L=(8*sin(w)+40*tr,14+20*tr,0,24)); hd,_=hold(P,H,V((-.40,-.30,1.02-.06*tr)),dirp(-158,34),pi/2,ST*1.05,hands='R'); cloth(P,T,.13,(.35,.45,0),4); P.face('dam_cutbl' if .9<u<1.02 or 2.6<u<2.72 else 'dam_cut2')
        camera((K(u,(0,-.42),(3.4,.22)),y-K(u,(0,3.3),(3.4,2.35)),K(u,(0,.72),(3.4,1.0))),(.03,y,K(u,(0,1.10),(3.4,1.24))),25,3.0,T,.5,K(u,(0,-.03),(3.4,.03)),(0,y-.2,1.2))
    return f
def imat(name,em=.25,alpha=False):
    k=('im',name,em)
    if k in MC: return MC[k]
    m=bpy.data.materials.new('i'); m.use_nodes=True; N,L=nodes(m); b=N['Principled BSDF']; t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(TX+name); L(t.outputs[0],b.inputs['Base Color']); L(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=em; b.inputs['Roughness'].default_value=.75
    if alpha: L(t.outputs[1],b.inputs['Alpha'])
    m.cycles.emission_sampling='NONE'; MC[k]=m; return m
PW,PH=.62,.88
def pagemesh(m,p=None): n=14; return obj(pymesh(np.zeros(((n+1)*2,3)),[(i*2,i*2+2,i*2+3,i*2+1) for i in range(n)],m,True,[(i/n,j) for i in range(n+1) for j in(0,1)]),p)
def bend(o,ang,curl=0,z=0,side=1):
    """page hinged on the spine (x=0): ang 0 = lying right, pi = lying left"""
    n=14; v=[]; x=0;h=0
    for i in range(n+1):
        for j in(0,1): v.append((x,(j-.5)*PH,h+z))
        a=ang+curl*sin(i/n*pi)+(.32*(1-i/n)**2 if ang<.02 else -.32*(1-i/n)**2 if ang>pi-.02 else 0); x+=PW/n*cos(a); h+=PW/n*sin(a)
    o.data.vertices.foreach_set('co',np.array(v,'f4').ravel()); o.data.update()
def book(right,left='p3.png'):
    B=empty(None); lt=rough('#5a1f1a','#7a3224',6,.6,0,.5); rbox(B,(PW*2+.10,PH+.08,.03),.012,lt,(0,0,-.075)); pg=mat('#d8bf8a',r=.8)
    for m in(-1,1): rbox(B,(PW-.01,PH-.02,.075),.006,pg,(m*PW/2,0,-.03))
    for x in(-1,1):
        for y in(-1,1): rbox(B,(.12,.12,.045),.01,GOLD(),(x*(PW-.01),y*(PH/2-.02),-.075))
    r=pagemesh(imat(right,.10),B); bend(r,0,0,.012); l=pagemesh(imat(left,.10),B); bend(l,pi,0,.012); return B,r,l
def layer(B,name,em,z=.0165): o=pagemesh(imat(name,em,True),B); bend(o,0,0,z); o.visible_shadow=False; return o
def stump(p=(0,0,0)): b=rough('#4a3222','#6a4a30',3,.9,0,.6); lathe(None,[(.62,-.7),(.56,-.45),(.50,-.12),(.47,-.03),(.001,0)],b,30,20,p); cyl(None,.46,.46,.02,rough('#b08a5a','#8a6438',9,.8),(p[0],p[1],p[2]+.0),seg=32)
def s_page1():
    forest(); B,r,l=book('p1.png'); B.location=(0,-.4,.66); B.rotation_euler=(rad(22),0,rad(-3)); stump((0,-.35,.52)); w=layer(B,'w1.png',.5); tw=74.69-71.35; key((-1.2,-1.6,2.2),42,'#ffd9a0',.6,(.2,-.4,.7)); key((1.5,.4,2.0),70,'#5ad0ff',.6,(.2,-.4,.7)); F_=Bits(26,glow('#a8fff0',8),1); R=np.random.default_rng(3); b=R.uniform(-1,1,(26,3)); T3=pagemesh(imat('p3.png',.1),B)
    def f(u,T):
        a=K(u,(0,pi*.55),(.38,pi,'io')); bend(T3,min(a,pi-.021),.5*sin(a),.014); T3.hide_render=u>.42; w.hide_render=u<tw; s=K(u,(tw,1.25),(tw+.10,1,'i'),(tw+.2,1)); w.scale=(s,s,1); w.location=(-(s-1)*PW*.5,(s-1)*.2,(s-1)*.25); F_.set(np.stack([.31+b[:,0]*.7+.05*np.sin(T+b[:,1]*9),-.5+b[:,1]*.5,.95+b[:,2]*.25+.04*np.sin(T*1.3+b[:,0]*7)],-1),.006)
        M=B.matrix_world if 0 else Matrix.Translation((0,-.4,.66))@Matrix.Rotation(rad(-3),4,'Z')@Matrix.Rotation(rad(22),4,'X'); tg=M@V((K(u,(0,.20),(1.2,.31),(4.2,.31)),K(u,(0,.18),(1.4,.12),(tw,-.10),(4.2,-.12)),0)); n=(M.to_3x3()@V((K(u,(0,-.12),(4.2,.03)),-.22,1))).normalized(); camera(tg+n*K(u,(0,1.75),(1.6,1.40),(tw,1.30),(4.25,1.18))+shake(u,tw+.1,.025),tg,28,2.6,T,.4,K(u,(0,-.02),(4.2,.03)))
    return f
def s_last():
    forest(); B,r,l=book('p2.png'); B.location=(0,-.4,.66); B.rotation_euler=(rad(22),0,rad(-3)); stump((0,-.35,.52)); w1=layer(B,'w2a.png',1.1); w2=layer(B,'w2b.png',1.2,.0205); t1,t2=78.90-77.10,79.50-77.10; key((-1.2,-1.6,2.2),32,'#ffd9a0',.6,(.2,-.4,.7)); key((1.5,.4,2.0),70,'#5ad0ff',.6,(.2,-.4,.7)); G=light('AREA',(.3,-.55,1.5),0,'#ffb52e',.6,(.3,-.4,.66)); fl=[pagemesh(imat('p3.png',.1),B) for _ in range(5)]; F_=Bits(70,glow('#ffd36a',9),1); R=np.random.default_rng(3); b=R.uniform(size=(70,4))
    def f(u,T):
        for i,o in enumerate(fl): a=pi*E((u+.12-i*.13)/.34,'io'); a=min(max(a,.021),pi-.021); bend(o,a,.7*sin(a),.013+.0006*i); o.hide_render=(u+.12-i*.13)/.34>=1 
        r.data.materials[0]=imat('p3.png',.1) if u<.40 else imat('p2.png',.10)
        for w,t_ in((w1,t1),(w2,t2)): w.hide_render=u<t_; s=K(u,(t_,1.3),(t_+.10,1,'i'),(t_+.3,1)); w.scale=(s,s,1); w.location=(-(s-1)*PW*.5,(s-1)*.2,(s-1)*.25)
        G.data.energy=1.6*sm(u,t1,t1+.1)+1.8*sm(u,t2,t2+.12); q=np.clip(u-t1-b[:,3]*1.6,0,9); F_.set(np.stack([.31+(b[:,0]-.5)*.55,-.62+b[:,1]*.35,.70+q*.45*(b[:,2]+.3)],-1),.0065*(q>0)*np.clip(1.6-q,0,1))
        M=Matrix.Translation((0,-.4,.66))@Matrix.Rotation(rad(-3),4,'Z')@Matrix.Rotation(rad(22),4,'X'); tg=M@V((.31,K(u,(0,.08),(t1,-.04),(3.4,-.14)),0)); n=(M.to_3x3()@V((K(u,(0,.12),(3.4,-.03)),-.24,1))).normalized(); camera(tg+n*K(u,(0,1.62),(t1,1.44),(3.45,1.30))+shake(u,t1+.1,.018)+shake(u,t2+.1,.03),tg,28,2.6,T,.4,K(u,(0,.03),(3.4,-.02)))
    return f
def s_flip():
    forest(); P=damir('dam_cut2',True); B,r,l=book('p3.png'); B.scale=(.8,)*3; stump((0,.15,.42)); key((-2.0,-1.8,2.6),60,'#7fd0ff',1.0,(0,0,1)); key((1.8,1.4,2.6),220,'#4fe8ff',.9,(0,0,1.1)); G=light('AREA',(0,-.46,.86),9,'#ffc46a',.5,(0,-.2,1.4)); fl=[pagemesh(imat('p3.png',.1),B) for _ in range(5)]
    def f(u,T):
        P.pose((0,.12,-.10),6,lean=K(u,(0,16),(1.5,20)),head=(K(u,(0,-16),(.9,-14),(1.3,-6)),K(u,(0,-6),(.9,6),(1.5,0)),3),RL=(82,12,82),LL=(80,14,80),hipz=-.62,R=(40,8,0,60),L=(40,8,0,60)); B.location=(0,-.62,.62); B.rotation_euler=(rad(26),0,rad(4)); reach(P,'L',(.44,-.60,.60),(1,.2,-.6)); reach(P,'R',(-.44+.5*sm(u,.2,.5)*(1-sm(u,.7,1.0)),-.60,.64),(-1,.2,-.6)); cloth(P,T,.07); P.face('dam_cut2' if u<.86 else 'dam_cutbl' if u<.96 else 'dam_wow')
        for i,o in enumerate(fl): a=pi*E((u-.15-i*.17)/.40,'io'); a=min(max(a,.021),pi-.021); bend(o,a,.7*sin(a),.013+.0006*i)
        G.data.energy=3+5*sm(u,.85,1.3); camera((K(u,(0,.55),(1.5,.18)),K(u,(0,-2.55),(1.5,-2.0)),K(u,(0,1.16),(1.5,1.22))),(0,-.1,K(u,(0,1.0),(1.5,1.08))),27,2.8,T,.5,K(u,(0,.04),(1.5,.0)),(0,-.3,1.2))
    return f
def gwalk(G,ph,k=1): 
    s=sin(ph); G['lR'].rotation_euler.x=-.6*s*k; G['lL'].rotation_euler.x=.6*s*k; G['aR'].rotation_euler.x=.8*s*k; G['aL'].rotation_euler.x=-.8*s*k; G['body'].location.z=1.35+.10*abs(cos(ph)); G['body'].rotation_euler=(.22*k,.06*s,0)
def fl2(P=(0,0)): key((-2.2+P[0],-2.4+P[1],2.6),110,'#9fd8ff',1.0,(P[0],P[1],1.2)); key((1.9+P[0],1.4+P[1],2.6),250,'#4fe8ff',.9,(P[0],P[1],1.2))
def s_stand():
    forest(); P=damir('dam_calm',True); H=hammer(crack=6); fl2(); G=golem((.55,9.0,-.05),6,.95); RD=light('POINT',(.5,7.2,2.6),0,'#ff3a4a',.4); ey=glow('#ff3a5a',14).node_tree.nodes['E'].inputs[1]
    def f(u,T):
        t=sm(u,.05,.75); w=sm(u,.75,1.35); a=V((-.42,-.26,lp(.62,1.04,w))); d=dirp(lp(-150,-160,w),lp(-24,40,w)); P.pose((-.12,0,0),K(u,(0,-24),(.8,4)),lean=lp(38,-3,t),head=(lp(-26,4,t),K(u,(0,-10),(.9,-4),(1.7,-16),(2.2,2)),0),RL=(lp(30,2,t),10,lp(50,4,t)),LL=(lp(-10,-4,t),12,lp(60,6,t)),hipz=lp(-.7,-.04,t),L=(lp(30,8,t),14,0,30)); hold(P,H,a,d,pi/2,ST*1.05,hands='R'); cloth(P,T,.12,(.3,.4,0),4); P.face('dam_cut2' if u<.4 else 'dam_cutbl' if u<.55 or 1.62<u<1.72 else 'dam_calm')
        k=sm(u,1.25,1.7); ey.default_value=.2+13.8*k*(1 if not 1.42<u<1.5 else .1); RD.data.energy=260*k; r=sm(u,1.5,2.4); G['root'].location=(.62,lp(9.6,8.0,r),lp(-1.5,-.05,r)); gwalk(G,u*4,.3); camera((K(u,(0,.30),(2.65,-.12)),K(u,(0,-3.1),(2.65,-2.35)),K(u,(0,.80),(2.65,1.02))),(K(u,(0,-.05),(2.65,.06)),0,K(u,(0,1.10),(2.65,1.34))),25,3.4,T,.5,K(u,(0,.03),(2.65,-.02)),(0,-.25,1.35))
    return f
def s_one():
    forest(); P=damir('dam_calm',True); H=hammer(crack=7); fl2(); G=golem((.6,8,-.05),4,.95); glow('#ff3a5a',14); RD=light('POINT',(.5,6,2.6),300,'#ff3a4a',.4); st=[]
    def a(u): k=E((u-.12)/1.05,'io'); return V((lp(-.30,-.38,k),lp(-.30,-.02,k),lp(1.05,1.16,k))),dirp(lp(-150,-168,k),lp(38,-8,k))
    def f(u,T):
        A,d=a(u); k=E(u/1.2,'io'); P.pose((-.10,0,0),lp(6,-22,k),lean=lp(0,16,k),twist=lp(-4,-44,k),head=(lp(2,-2,k),lp(-2,46,k),0),RL=(lp(4,-26,k),12,lp(4,18,k)),LL=(lp(-4,28,k),14,lp(4,34,k)),hipz=lp(-.03,-.36,k)); hold(P,H,A,d,pi/2,ST*1.05); cloth(P,T,.12,(.3,.4,0),4); talk(P,'damir',T,'dam_calm','dam_say','dam_say',.15,.5)
        y=lp(8.2,4.6,(u/1.25)**1.4); G['root'].location=(.70,y,-.05+.12*abs(sin(u*9))); gwalk(G,u*9,1); RD.location=(.5,y-1.8,2.6); s=.035*exp(-6*((u*9/pi)%1)*.35)*sin(u*80); camera(V((K(u,(0,.02),(1.25,.30)),K(u,(0,-2.5),(1.25,-2.75)),K(u,(0,.92),(1.25,.62))))+V((0,0,s*.5)),(.10,0,K(u,(0,1.32),(1.25,1.26))),24,4.5,T,.5,K(u,(0,.0),(1.25,-.06)),(0,-.25,1.35))
    return f
def s_two():
    forest(); P=damir('dam_calm',True); H=hammer(crack=9); fl2((-.35,0)); G=golem((2.6,2.6,0),-70,.72); RD=light('POINT',(1.4,.2,2.8),160,'#ff3a4a',.4); Lz=(-.35,0,0),62
    def a(u): k=E(u/1.3,'i'); return V((lp(-.36,-.20,k),lp(.02,-.06,k),lp(1.08,1.20,k))),dirp(lp(-168,-130,k),lp(-14,2,k))
    G2=light('POINT',(0,0,0),30,'#ff8a2a',.2)
    def f(u,T):
        A,d=a(u); k=u/1.3; P.pose(Lz[0],Lz[1],lean=lp(14,2,k),twist=lp(-46,-34,k),head=(lp(4,12,k),lp(36,28,k),0),RL=(-26,14,22),LL=(28,14,38),hipz=lp(-.40,-.32,k)); hd,_=hold(P,H,A,d,pi/2,ST*1.05); cloth(P,T,.12,(.2,.5,0),5); talk(P,'damir',T,'dam_calm','dam_say','dam_say',.15,.5); G2.location=hd+V((0,-.4,.2)); G2.data.energy=20+70*k
        j=cl((u-.10)/1.25); z=3.0*(1-(1-min(1,j*1.15))**2); G['root'].location=(lp(2.4,1.30,j),lp(2.8,.55,j),z*.62); G['root'].rotation_euler=(0,0,rad(-62)); G['body'].rotation_euler=(lp(-.15,.25,j),0,0); [G[n].__setattr__('rotation_euler',(lp(-.6,-2.9,E(j/.6,'o')),s*.25,0)) for n,s in(('aR',-1),('aL',1))]; G['lR'].rotation_euler.x=lp(.3,-1.0,j); G['lL'].rotation_euler.x=lp(-.3,.5,j)
        camera((K(u,(0,-.35),(1.3,-.10)),K(u,(0,-4.3),(1.3,-4.7)),K(u,(0,.62),(1.3,.42))),(K(u,(0,-.16),(1.3,-.02)),0,K(u,(0,1.25),(1.3,1.70))),19.5,5,T,.5,K(u,(0,.05),(1.3,-.04)),(-.5,0,1.2))
    return f
def s_hit():
    forest(); P=damir('dam_roar',True); H=hammer(crack=10); fl2((-.35,0)); key((-.3,-3.0,1.6),45,'#ffe0c0',1,(-.35,0,1.2)); G=golem((1.30,.55,1.9),-62,.72); L,rz=(-.35,0,0),62; c=.32; hold_=.20
    def a(u): k=u; return V((K(k,(0,-.20),(c,.10,'i'),(c+.5,.30,'o')),K(k,(0,-.06),(c,-.42,'i'),(c+.5,-.30,'o')),K(k,(0,1.20),(c,1.18,'i'),(c+.5,1.42,'o')))),dirp(K(k,(0,-130),(c,6,'i'),(c+.45,118,'o')),K(k,(0,2),(c,24,'i'),(c+.45,38,'o')))
    fn=headfn(L,rz,a); p,q=fn(c); g=(p+q)/2; TR=Trail(fn,'#ffb04a',22,.20,8); W=[Ring(g,'#fff0c0',5.5,.55,(pi/2,0,.4),13),Ring(g,'#ff9a3c',3.4,.7,(.5,.6,0),11)]; Z=Sparks(g,320,'#ffb04a',(2,13),(-3,8),2,size=(.008,.026),life=2.6,dirn=(1,.6),spread=1.6,e=14,g=3); D=Dust(tuple(g),20,'#8fa8e8',.15,.7,4,(.5,1.2),(1.5,5),(-.3,1.6),life=1.5); S=Shards(tuple(g),260,rough('#4a4f80','#7a80b4',1.1,.85,0,.4),4,(.5,5),(1,8),(.03,.15),(.6,.6),1.5,r0=.5); LT=light('POINT',tuple(g+V((0,-.8,.3))),0,'#ffc070',.4); LK=light('AREA',(0,2,4),0,'#ffd8a0',2,(0,0,1)); G['root'].location=(1.30,.55,1.86); G['root'].rotation_euler=(0,0,rad(-62))
    bpy.context.view_layer.update(); R=R_(6); RK=[(o,o.matrix_world.copy()) for o in G['root'].children_recursive if o.type in('MESH','CURVE')]; V_=[]; ce=g
    for o,M in RK: q_=M.translation-ce; v=(q_.normalized()*R.uniform(1.5,4)+V((R.uniform(-.5,4),R.uniform(.5,4),R.uniform(2,7)))); V_.append((v,V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized(),R.uniform(2,8),R.uniform(.25,.5)))
    def f(u,T):
        s=u if u<c else c if u<c+hold_ else u-hold_; d=max(0,s-c); A,dr=a(s); P.pose(L,rz+K(s,(c,0),(c+.45,24,'o')),lean=K(s,(0,4),(c,-6,'i'),(c+.5,-12,'o')),twist=K(s,(0,-34),(c,16,'i'),(c+.4,46,'o')),head=(K(s,(0,12),(c,8),(1.8,2)),K(s,(0,28),(c,-10),(c+.5,-46),(2.2,-66)),0),RL=(-24,14,16),LL=(26,14,28),hipz=-.24); hold(P,H,A,dr,pi/2,ST*1.05); cloth(P,T,.14,(0,.6+1.2*exp(-3*d)*(d>0),.2),7); P.face('dam_roar' if s<c+.55 else 'dam_calm'); TR(s); TR.o.hide_render=d>.35
        for (o,M),(v,ax,w,fl) in zip(RK,V_):
            if d<=0: N=M if s<c-.001 else Matrix.Translation(V((.012*sin(u*150),0,.012*cos(u*131))))@M
            else:
                x=(1-exp(-1.1*d))/1.1; p_=M.translation+v*x-V((0,0,1))*4.6*x*x*1.25; p_.z=max(p_.z,fl*.6); N=Matrix.Translation(p_)@Quaternion(ax,w*x).to_matrix().to_4x4()@Matrix.Translation(-M.translation)@M
            o.matrix_world=N
        [w(d if d>0 else -1) for w in W]; Z(d if d>0 else -1); D(d if d>0 else -1); S(d if d>0 else -1); fz=c<=u<c+hold_; LT.data.energy=2600*exp(-4*d)*(d>0)+900*fz; LK.data.energy=500*exp(-1.2*d)*(d>0)
        camera(V((K(s,(0,-.10),(c,.20,'i'),(2.4,-.35)),K(s,(0,-4.5),(c,-3.9,'i'),(c+.35,-4.7,'o'),(2.4,-5.3)),K(s,(0,.42),(c,.55),(2.4,.80))))+shake(s,c+.001,.20,3.2)+(V((sin(u*140),0,cos(u*120)))*.02*fz),(K(s,(0,.10),(c,.25),(2.4,.0)),0,K(s,(0,1.75),(c,1.55),(2.4,1.38))),K(s,(0,20),(c,22),(2.4,21)),5,T,.5,K(s,(0,-.05),(c,.09),(2.4,-.02)),(-.4,0,1.3))
    return f
def s_title():
    sky(['#1a0a2e','#140a30','#0a0720','#050410'],.7,[('#7a2fd0',1.6,.50,.85),('#c04a2a',2.0,.56,.88)],.9,-.2,.7); st=rough('#2a2456','#4a4288',2,.6,0,.5); F=os.path.join(HERE,'..','fonts','Montserrat-Black.ttf'); g=GOLD(); hit=.36; cyl(None,6,6,.3,rough('#171533','#262052',1.2,.13,.0,.0),(0,1.5,-.15),seg=60); torus(None,2.0,.02,glow('#4fe0ff',4),(0,.3,.004),scl=(1,1,.4),n=90,k=6)
    H=hammer(crack=9); B=Boom((0,.35,.03),hit,st,150,4,c='#ff9a3c',R=4,power=1.0,da=.3,nd=18,life=1.9); key((-2,-3,3),180,'#ffd9b0',1.4,(0,0,.6)); key((2.4,-1.6,2),120,'#5ac8ff',1,(0,0,.6)); key((0,3,3.5),260,'#b070ff',1.6,(0,0,.8)); cracks((0,.35),13,2.6,glow('#ff8a2a',7),2,.028); G=light('POINT',(0,-.5,.9),0,'#ff8a2a',.4); C=bpy.context.scene.objects
    def f(u,T):
        d=u-hit; z=lp(6,0,cl(u/hit)**1.7); b=.10*exp(-6*d)*abs(sin(d*20)) if d>0 else 0; put(H,V((.10,.50,.66+z+b))+V((.14,.10,1)).normalized()*5.35*ST*1.05,-V((.14,.10,1)),.2,ST*1.05); B(u); G.data.energy=30+220*exp(-4*max(0,d))*(d>0)
        camera(V((K(u,(0,.35),(2.2,-.12)),K(u,(0,-4.6),(2.2,-4.15)),K(u,(0,.95),(2.2,.85))))+shake(u,hit,.15),(0,0,K(u,(0,1.25),(hit,1.0,'o'),(2.2,.98))),23.5,6,T,.5,K(u,(0,.04),(2.2,-.01)),(0,-.1,.6))
    return f
