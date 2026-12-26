# the three voices (speed and tone untouched) + effects ; no music.   python mix.py -> mix.wav
import numpy as np,subprocess,os,sys
A=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,A+'../film'); from bclock import SHOTS,END; SR=48000; N=int(SR*END); S0=dict(SHOTS)
def ld(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2).astype('f8')
fx=np.zeros((N+SR*8,2)); C={}
def s(f,t,g,pan=0,d=None,rate=1,at=None,fade=.05):
    """effect f at time t (at=seconds: its loudest point lands on t+0) , peak gain g dB ; rate changes the pitch of the effect only"""
    f=f if '.' in f else f+'.ogg'
    if f not in C: C[f]=ld(A+'sfx/'+f); assert len(C[f]),f
    x=C[f]
    if rate!=1: i=np.arange(0,len(x)-1,rate); x=np.stack([np.interp(i,np.arange(len(x)),x[:,c]) for c in(0,1)],1)
    if at=='peak': t-=np.abs(x).max(1).argmax()/SR
    x=x[:int(d*SR)].copy() if d else x.copy(); x/=np.abs(x).max(); b=min(len(x),int(fade*SR)); x[-b:]*=np.linspace(1,0,b)[:,None]; x*=10**(g/20)*np.array([min(1,1-pan),min(1,1+pan)]); i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    x=x[:len(fx)-i]; fx[i:i+len(x)]+=x
q=lambda n,u:S0[n]+u
def slam(t,g=0,big=1):
    s('boom-hit-strong.wav',t,-7+g); s('slam_02',t,-9+g); s('bfh1_rock_breaking_01',t+.01,-9+g,.1); s('bfh1_rock_falling_01',t+.18,-17+g,-.2); s('rock-crumble-1',t+.25,-20+g,.2)
    if big: s('cinematic-slam-massive.wav',t,-8+g,at='peak'); s('bass-rumble-medium.wav',t+.05,-17+g)
def swing(t,g=0,pan=0): s('whoosh-slow-hard.wav',t,-13+g,pan,at='peak',rate=.85)
def steps(k,ts,g,pan=0): [s(f'step-{k}-{i%4+1}',t,g,pan) for i,t in enumerate(ts)]
# ---- air of the two places
s('eerie_wind',0,-33,d=37.8,fade=2); s('eerie_wind',36,-33,d=30.2,fade=1); s('eerie_wind',66,-27,d=22.6,fade=.6)
# ---- the hall, the four chosen ones
s('sword-draw-1',.35,-22,-.4); s('whoosh-slow-medium.wav',.15,-20,.3); s('whoosh-slow-medium.wav',1.05,-21,-.3); s('sword-draw-2',1.5,-26,.4)
s('reverse-whoosh-medium-strong.wav',q('gift',.0),-22); s('lightning-1',q('gift',.80),-13); s('sword-clash-1',q('gift',.80),-20); s('kids-going-wow.mp3',q('gift',.95),-30,d=1.6,fade=.5); s('sparkle-1',q('gift',.95),-24)
s('enchant-1',q('draw',.1),-26,d=1.1); s('whoosh-fast-hard.wav',q('draw',1.12),-12,.2); s('magic-missile-1',q('draw',1.12),-17,.3)
s('boom-hit-medium.wav',q('star',.40),-13); s('sparkle-2',q('star',.45),-20,.2); s('sparkle-1',q('star',.75),-24,-.2)
steps('stone',[q('neon',.1+.21*i) for i in range(7)],-23); s('whoosh-medium-hard.wav',q('neon',1.2),-20,.3); s('whoosh-fast-hard.wav',q('dash',.12),-13,at='peak'); s('whoosh-medium-hard.wav',q('dash',.30),-15,at='peak'); s('sword-draw-3',q('dash',.45),-17)
s('lightning-2',q('bolt',.25),-27,-.2,d=1.6,fade=.6); s('whoosh-1',q('bolt',.85),-20,.2); s('whoosh-2',q('bolt',1.15),-20,-.2); s('thunder-far-1',q('bolt',1.5),-22,d=1.5,fade=.6)
s('whoosh-medium-hard.wav',q('split',.72),-14,at='peak'); s('thunder-crack-1',q('split',1.02),-9); s('cinematic-slam-big.wav',q('split',1.02),-10,at='peak'); s('bfh1_rock_breaking_02',q('split',1.06),-13); s('rock-crumble-2',q('split',1.25),-18,.2)
# ---- the hammer picks him
s('whoosh-slow-medium.wav',q('ring',.4),-24,-.3); s('whoosh-slow-medium.wav',q('ring',1.6),-24,.3); s('sword-draw-2',q('ring',2.3),-30,.3); s('dread-drone-1',q('dread',.0),-20,d=1.7); s('heartbeat-1',q('dread',.35),-16); s('heartbeat-1',q('dread',1.05),-13)
s('faller-2s-strong.wav',q('fall',-.75),-20,d=1.3); slam(q('fall',.50),3); s('metal_slam_01',q('fall',.51),-14); s('gasp',q('fall',.75),-24)
s('chains-rattle-1',q('tug',.1),-26,.2,d=.9); s('stones_01',q('tug',.4),-22,.3); s('slam_07',q('tug',1.22),-17,-.2)
s('reverse-whoosh-long-strong.wav',q('three',.55),-22); [s('sword-clash-2',q('three',t),-24-2*(i<2),rate=.8+.12*i,d=.5) for i,t in enumerate((.42,1.15,1.80))]; swing(q('three',2.0)); s('slam_02',q('three',2.10),-15)
[s('whoosh-2',q('blades',.12+.16*i),-23,(-.4,.4,-.2,.3)[i]) for i in range(4)]; s('whoosh-fast-hard.wav',q('blades',1.60),-11,at='peak'); s('sword-draw-3',q('blades',1.60),-13); s('blade_01',q('blades',1.66),-14); s('heartbeat-1',q('blades',2.0),-16); s('heartbeat-1',q('blades',2.55),-13)
# ---- the father
s('boom-hit-medium.wav',30.25,-14); s('bass-rumble-long.wav',30.2,-24); s('whoosh-medium-hard.wav',q('that',.90),-19,at='peak'); s('boom-hit-strong.wav',q('once',.40),-11); s('metal_slam_01',q('once',.40),-15); s('bfh1_rock_hit_01',q('once',.42),-14); s('dread-drone-2',q('son',.8),-21,d=2.1,fade=.4); s('boom-drop-strong.wav',q('son',2.05),-17,d=1.0,fade=.4)
steps('stone',[q('plead',.05),q('plead',.27)],-21); steps('stone',[q('step',.08),q('step',1.05)],-15); s('whoosh-medium-hard.wav',q('step',1.66),-16,at='peak'); s('boom-hit-strong.wav',q('step',1.72),-10); s('metal_slam_01',q('step',1.72),-14); s('bfh1_rock_breaking_03',q('step',1.74),-13); s('gasp',q('step',1.95),-24)
s('rock-crumble-3',q('lift',.15),-18); s('bass-rumble-medium.wav',q('lift',.1),-19,d=1.4,fade=.4); s('enchant-1',q('lift',.35),-23,rate=.75,d=1.2)
swing(q('miss1',.72),1,-.2); slam(q('miss1',.86),1,0); s('whoosh-2',q('miss1',.60),-19,.4)
s('blade_02',q('throat',.18),-13,.3); s('sword-draw-1',q('throat',.10),-14,.3); s('heartbeat-1',q('throat',.75),-15); s('heartbeat-1',q('throat',1.45),-15); s('blade_01',q('scar',.35),-23,.2)
swing(q('miss2',.58),1); slam(q('miss2',.68),2,0); s('whoosh-slow-medium.wav',q('miss2',.35),-20,.3)
swing(q('miss3',.45),0,-.3); swing(q('miss3',.70),2,.2); s('boom-hit-strong.wav',q('miss3',.72),-7); s('metal_slam_01',q('miss3',.72),-9); s('sword-clash-1',q('miss3',.72),-18); s('cinematic-slam-big.wav',q('miss3',1.18),-10,at='peak'); s('lightning-1',q('miss3',1.18),-19,d=.9,fade=.4); s('whoosh-medium-hard.wav',q('miss3',1.24),-14,-.3); s('slam_07',q('miss3',1.80),-14,-.2); s('bfh1_rock_falling_03',q('miss3',1.85),-19,-.2)
steps('stone',[q('leave',1.95),q('leave',2.4)],-17); s('whoosh-slow-medium.wav',q('leave',1.75),-23)
# ---- the question, the crash behind
steps('stone',[q('what',.15),q('what',.6),q('what',1.05)],-20,-.4); s('rock-crumble-3',q('what',.3),-17); s('stones_01',q('what',.7),-17); s('metal_hit_01',q('what',1.2),-15,rate=.7); s('faller-2s-strong.wav',q('what',.6),-24,d=1.26); s('cinematic-slam-massive.wav',q('what',1.86),-5,at='peak'); s('metal_slam_01',q('what',1.86),-10,rate=.8); s('bfh1_rock_breaking_01',q('what',1.88),-9); s('sword-clash-2',q('what',2.0),-20,.2); s('rock-crumble-2',q('what',2.1),-15); s('bfh1_rock_falling_05',q('what',2.5),-19,.3); s('gasp',q('what',2.15),-23)
# ---- the forest and the book
steps('grass',[q('exile',.15+.507*i) for i in range(4)],-15); s('rock-crumble-3',q('exile',.0),-23,.3,rate=.8); s('chains-rattle-2',q('exile',.7),-29,.3); steps('grass',[q('road',.1+.58*i) for i in range(6)],-16); s('chains-rattle-1',q('road',1.4),-28,-.3)
s('book_01',q('page1',-.02),-15); s('page-turn-1',q('page1',.12),-13); s('boom-hit-medium.wav',74.69,-17); [s(f'page-turn-{i%4+1}',q('flip',.15+.17*i),-12-(i%2)*2,(-.2,.2)[i%2]) for i in range(6)]; [s(f'page-turn-{i%4+1}',q('last',.02+.13*i),-13,(-.2,.2)[i%2]) for i in range(4)]
s('sparkle-1',78.90,-20); s('boom-hit-medium.wav',78.92,-17); s('boom-hit-strong.wav',79.55,-14); s('enchant-1',79.50,-22)
s('book_02',q('stand',.02),-16); steps('grass',[q('stand',.35)],-15); s('chains-rattle-2',q('stand',.9),-24,-.3); s('creature_roar_01',q('stand',1.35),-17,.2,rate=.6); s('bass-rumble-long.wav',q('stand',1.3),-17,d=4.0,fade=.3); s('dread-drone-2',q('stand',1.5),-22,d=2.4)
# ---- one, two, three
[s('boom-hit-medium.wav',q('one',.17+.349*i),-19+1.5*i,.2,d=.5) for i in range(4)]; s('creature_roar_02',q('two',.05),-13,.3,rate=.62); s('whoosh-slow-hard.wav',q('two',.9),-19,-.2); s('reverse-whoosh-long-strong.wav',q('two',.12),-17); s('heartbeat-1',q('one',.95),-14); s('heartbeat-1',q('two',.9),-12)
h=q('hit',.32); fx[int((h-.09)*SR):int(h*SR)]*=np.linspace(1,.05,int(h*SR)-int((h-.09)*SR))[:,None]; fx[int(h*SR):int((h+.0)*SR)]=0
s('whoosh-fast-hard.wav',h-.06,-9,at='peak'); s('cinematic-slam-massive.wav',h,-2,at='peak'); s('boom-hit-strong.wav',h,-4); s('metal_slam_01',h,-8); s('bass-sub-drop-long.wav',h+.05,-14,d=2.2,fade=.8); s('thunder-crack-2',h+.18,-11); s('bfh1_rock_breaking_01',h+.20,-7); s('bfh1_rock_breaking_02',h+.26,-9,.3); s('rock-crumble-1',h+.45,-13,.3); s('bfh1_rock_falling_01',h+.75,-17,.4); s('bfh1_rock_falling_03',h+1.05,-19,-.2); s('bfh1_rock_falling_05',h+1.4,-21,.3); s('creature_roar_03',h+.08,-17,.4,rate=.55,d=1.2,fade=.5)
s('whoosh-slow-hard.wav',q('title',.24),-13,at='peak'); slam(q('title',.36),2); s('metal_slam_01',q('title',.36),-11)
vo=np.fromfile(A+'vo.f32','f4').reshape(3,-1)[:,:N].astype('f8'); v=np.zeros((N,2)); m=vo.sum(0); v[:len(m)]=m[:,None]
e=np.convolve(np.abs(m[::48]),np.ones(160)/160,'same'); e=np.interp(np.arange(N),np.arange(len(e))*48,e); duck=1-.32*np.clip(e/.06,0,1); t=np.arange(N)/SR
x=np.tanh((v*1.5+fx[:N]*.95*duck[:,None])*.8)/.8*np.clip((END-t)/.5,0,1)[:,None]; x.astype('f4').tofile(A+'x.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',A+'x.f32','-af','loudnorm=I=-14:TP=-1.3:LRA=11','-ar','48000','-t',str(END),A+'mix.wav'],check=True); os.remove(A+'x.f32')
rm=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9); sp=e>.02; print('voice %.1f dB  effects while talking %.1f dB  effects in the gaps %.1f dB'%(rm(v[sp]*1.5),rm((fx[:N]*.95*duck[:,None])[sp]),rm(fx[:N][~sp])))
