ENV=json.load(open(HERE+'/env.json'))   # loudness of the voice per frame (env.py)
def env(t,g=2.6):
    i=int(t*24); return min(1,max(0,ENV[min(i,len(ENV)-1)]*g))
def cl(x,a=0,b=1): return min(b,max(a,x))
def sm(t,a,b): k=cl((t-a)/(b-a)); return k*k*(3-2*k)
def back(t,a,d=.3): k=cl((t-a)/d); return 0 if k<=0 else 1+2.7*(k-1)**3+1.7*(k-1)**2
def lp(a,b,k): return a+(b-a)*k
def lv(a,b,k): return tuple(lp(x,y,k) for x,y in zip(a,b))
def blink(t,o=0): return ((t+o)%2.3)<.09
S=math.sin
def camera(p,tg,lens,fst=2.8,t=0,hand=1,roll=0):
    p=V(p); tg=V(tg)+V((S(t*1.9)*.012+S(t*4.3)*.006,0,S(t*2.6+1)*.01))*hand*(V(tg)-p).length*.35; cam.location=p; d=tg-p; cam.rotation_euler=(d.to_track_quat('-Z','Y')@Quaternion((0,0,1),roll)).to_euler(); cd.lens=lens; cd.dof.focus_distance=d.length; cd.dof.aperture_fstop=fst
def seatA(t,**k):
    d=dict(x=.0+.05,y=1.5,z=.24,yaw=.42,hip=.72,fL=(.5,-.62,.22),fR=(.05,-.75,.22),knee=.32); d.update(k); aya.pose(**d)
def paper(t,out=.4):
    bpy.context.view_layer.update(); m=roll.matrix_world.translation; a=m+V((0,-.13,0)); sw=S(t*7)*.05
    setpts(strip,[tuple(a),tuple(a+V((.03+sw*.4,-.05,-out*.35))),tuple(a+V((.0+sw,-.02,-out*.7))),tuple(a+V((-.04+sw*1.6,-.08,-out)))])
def sweatf(t,on):
    for i,o in enumerate(sweat):
        o.hide_render=not on; k=(t*.9+i*.37)%1; o.location=((-.38,.36,-.3)[i],-.47,.76-.4*k); o.scale=(1-.5*k,.6,1.4)
def puff(t,t0s):
    for i,e in enumerate(puffs):
        on=False
        if i<len(t0s):
            k=(t-t0s[i])/1.5
            if 0<k<1: on=True; s=(.35+1.15*k**.5)*(1-max(0,k-.75)*3.6); e.scale=(s,s,s); e.location=(-.75-.5*k+(i%3)*.12,.72-.15*(i%2),.75+k*1.5+(i%2)*.2); e.rotation_euler=(k*2,i,k*1.4)
        for c in e.children: c.hide_render=not on
def pose(t):
    for (x,y,p,v,ph,o) in flakes: o.location=(x+S(t*.9+ph)*.25-t*.12,y,5.2-((p*5.2+t*v)%5.2))
    puff(t,[]); sweatf(t,False); phone.scale=(1,1,1); aya.skm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=srgb('#f0a070'); strip.hide_render=False; key.location=(3.5,-4.2,4.2); man.root.scale=(1,1,1)
    P_=lambda **k: man.pose(**k)
    if t<2.9:   # walk in
        k=t/2.9; ph=t*7.2; wk=1-sm(t,2.2,2.6); x=lp(6.2,1.85,sm(t,-.7,2.6)); st=S(ph)*.42*wk
        P_(x=x,y=.2,yaw=lp(-1.25,-.85,sm(t,2.1,2.6)),bz=abs(S(ph))*.05*wk,tilt=S(ph)*.04*wk,lean=-.02,hy=lp(.3,-.1,sm(t,1.9,2.4)),hr=S(ph)*.03,fL=(.2,-st,max(0,S(ph+1.57))*.2*wk),fR=(-.2,st,max(0,-S(ph+1.57))*.2*wk),L=(.62,st*.7-.1,.85),R=(-.36,-.62,1.36),Rb=(-.22,.05,-.12),Rc=.5,Rr=0,brow='up' if t<2.15 else 'wow',eye=1 if t<2.15 else 1.15,px=-.2,mo=.0 if t<2.3 else .35,mw=.7,shut=blink(t,1.4))
        g=S(t*9)*.02*(S(t*1.8)>0); seatA(t,lean=.22+g,hp=.22,hy=-.1,L=(.5,-.88,1.05),R=(-.2,-.5,.95),Lc=.8,Rc=.7,shut=t<2.2,brow='sad',smile=-1); paper(t,.45); puff(t,[.5,1.5])
        camera(lv((5.3,-6.2,1.9),(1.0,-6.6,1.75),sm(t,-.2,2.9)),lv((4.6,1,1.65),(.9,1,1.55),sm(t,-.1,2.8)),lp(31,27,k),4,t)
    elif t<4.68:  # O, Ayaz ata!
        u=t-2.9; a=back(t,2.98,.35); e=env(t); j=S(t*13)*.07
        P_(x=1.85,y=.2,yaw=-.5,bz=max(0,S(u*11))*.09*(1-sm(t,3.9,4.5)),lean=-.05*a,tilt=S(t*6)*.04,hr=S(t*6)*.07,hp=-.08*a,L=lv((.62,-.1,.85),(.72+j,-.32,2.0),a),Lb=(.28,0,-.1),Lc=.03,Ls=1,Lr=3.14,R=(-.42,-.6,1.38),Rb=(-.25,.05,-.12),Rc=.5,brow='wow',eye=1.12,px=-.45,mo=.12+e*.9,mw=lp(.72,1.1,sm(t,3.4,3.6)))
        seatA(t,lean=.1,hp=.1,L=(.5,-.88,1.05),Lc=.8,R=(-.2,-.5,.95)); paper(t)
        camera(lv((1.0,-4.0,1.85),(1.25,-3.3,1.9),sm(t,2.9,4.6)),(1.95,.2,1.72),36,2,t)
    elif t<6.18:  # Santa weak wave
        u=t-4.68; a=back(t,4.75,.35); wv=S(t*12)*.12*a; e=env(t,9)
        seatA(t,lean=.1+S(t*3)*.02,hp=-.02,hy=.12,hr=S(t*5)*.05,R=lv((-.2,-.5,.95),(-.86+wv,-.3,1.95),a),Rb=(-.25,0,-.05),Rc=.05,Rs=.8,Rr=3.14,L=(.5,-.88,1.05),Lc=.8,brow='sad',eye=.8,px=.35,mo=e*.75,mw=.85,shut=blink(t,.2)); paper(t); sweatf(t,True)
        P_(x=1.85,y=.2,yaw=-.75,L=(.72,-.3,1.6),Lc=.1,brow='up',px=-.4,smile=1); camera(lv((1.55,-4.0,1.75),(1.15,-3.4,1.8),u/1.5),(.1,.9,1.6),33,2.2,t)
    elif t<7.46:  # Qalaisyz? two-shot
        u=t-6.18; a=back(t,6.2,.3); e=env(t)
        P_(x=2.05-.1*a,y=.15,yaw=-.85,lean=.16*a,hp=-.05,hr=-.12*a,L=lv((.7,-.3,1.4),(.58,-.72,1.5),a),Lb=(.2,0,-.12),Lc=.05,Ls=.7,Lr=1.6,R=(-.36,-.62,1.3),Rb=(-.25,.05,-.12),Rc=.5,brow='up',px=-.25,mo=.1+e*.85,mw=1.05)
        g=sm(t,6.5,6.9); q=S(t*42)*.012*g; seatA(t,lean=.1+.14*g,tilt=q,hp=.05+.1*g,hy=.2,R=lv((-.7,-.4,1.3),(-.12,-.56,1.0),g),Rc=.6,L=(.5,-.88,1.05),Lc=.8,brow='sad',eye=1.1,px=.4,smile=-1); paper(t); sweatf(t,True); puff(t,[6.7,7.0])
        camera(lv((1.1,-6.3,1.7),(1.05,-5.8,1.7),u/1.3),(.85,.9,1.5),26.5,3,t)
    elif t<9.98:  # Ai balam, ana jaqqa bar!
        u=t-7.46; a=back(t,7.95,.28); b=back(t,8.62,.25); e=env(t,3.2); st=sm(t,8.95,9.15); sh=S(t*55)*.022*st
        seatA(t,x=.05+sh,lean=lp(.02,.3,st),tilt=sh+.05*S(t*9)*(1-st),hp=lp(-.05,.12,st),hy=lp(.15,-.1,a)+sh*2,hr=.06*S(t*8),R=lv(lv((-.12,-.56,1.0),(-1.12+.16*S(t*15)*(1-st),-.45,1.62),a),(-.2,-.55,.95),st),Rb=(-.1,-.05,.05),Rc=lp(.1,.95,st),Rs=.4,Rr=1.3,L=lv((.5,-.88,1.05),(.4,-.8,1.05),st),Lc=.85,brow='mad' if st<.5 else 'sad',eye=1.15,shut=st>.5,px=.35*(1-a),mo=.08+e*.8 if st<.5 else .45+.2*S(t*40),mw=.95 if st<.5 else 1.2); paper(t,.5); sweatf(t,True)
        c1=srgb('#f0a070'); c2=srgb('#e8482c'); aya.skm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=lv(c1,c2,st*.8); puff(t,[8.9,9.05,9.2,9.35,9.5,9.65])
        P_(x=1.95,y=.2,yaw=-.85,brow='wow',mo=.2,mw=.6,px=-.3); camera(lv((1.1,-3.9,1.75),(.8,-3.1,1.8),sm(t,7.4,9.6)),lv((-.16,.9,1.7),(.2,.9,1.66),sm(t,8.8,9.2)),lp(30.5,34,sm(t,8.8,9.2)),2.2,t,hand=1+2.5*st)
    elif t<11.05:  # reveal: roll + paper
        u=t-9.98; pull=S(t*9)*.16; r=sm(t,10.3,10.8); 
        seatA(t,lean=.2,hp=.02,hy=.12,L=(.6,-.92,1.12+pull*.3),Lc=.8,R=(.1,-.66,.92-pull*.4),Rc=.75,brow='sad',eye=.95,px=.4,mo=env(t,5)*.5,mw=.7); paper(t,.72); sweatf(t,True); puff(t,[8.7,9.0,9.3,9.6,9.9,10.2,10.5])
        P_(x=1.8,y=.15,yaw=lp(-.85,-.35,r),lean=-.1*r,L=lv((.6,-.5,1.3),(.1,-.68,1.82),r),Lb=(.35,0,0),Lc=.6,R=(-.55,-.45,1.1),Rc=.5,brow='wow',eye=1.2,px=lp(-.4,-.3,r),pz=-.3*(1-r),mo=.25+.2*env(t,5),mw=.6); camera(lv((1.1,-5.7,1.45),(1.0,-6.2,1.65),u),(.85,.9,1.45),26.5,3,t)
    else:  # laughs, runs left to the sign
        u=t-11.05; go=sm(t,11.45,12.75); x=lp(1.8,-7.35,go); ph=t*15; rn=1 if go>0 else 0; e=env(t,2.6); y=lp(.15,-.3,sm(t,11.3,11.7)); st=S(ph)*.5*rn; end=sm(t,12.7,12.95)
        st*=1-end; rn*=1-end; turn=sm(t,11.3,11.6)
        P_(x=x,y=y,yaw=lp(lp(-.3,-1.35,turn),.25,end),bz=abs(S(ph))*.1*rn+abs(S(t*19))*.05*(1-turn),lean=.16*rn-.08*(1-turn),hp=-.18*(1-turn),hr=S(t*17)*.05,fL=(.2,-st,max(0,S(ph+1.57))*.32*rn),fR=(-.2,st,max(0,-S(ph+1.57))*.32*rn),L=lv(lv((.32,-.5,1.0),(.62,-.45,1.75),turn),(.74,-.35,1.95+S(t*14)*.08),end),Lb=(.25,0,0),Lc=.3,R=lv((-.3,-.5,1.0),(-.62,.2-st*.5,1.45),turn),Rb=(-.25,0,0),Rc=.5,brow='up',shut=True,hy=.2*turn*(1-end),mo=.35+e*.65,mw=1.2)
        seatA(t,lean=.05,hy=-.35,R=lv((.1,-.66,.92),(-1.05,-.5,1.7+S(t*14)*.08),back(t,11.3,.3)),Rc=.2,Rr=1.3,L=(.55,-.88,1.1),Lc=.8,brow='mad',px=-.4,mo=.2,mw=.8); paper(t,.65); puff(t,[10.6,11.0,11.4]); sweatf(t,True)
        k=sm(t,11.35,12.95); camera(lv((1.0,-6.2,1.65),(-7.2,-6.4,1.7),k),lv((.85,.9,1.45),(-7.2,1.2,2.55),k),lp(26.5,25.5,k),3.5,t)
