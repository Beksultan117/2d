# Anime face decals drawn with PIL. face(name, spec) writes tex/f_NAME.png (transparent), used on the block heads.
import os,math
from PIL import Image,ImageDraw,ImageFilter,ImageChops
D=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'tex',''); S=2048
def bez(P,n=26):
    o=[]
    for k in range(0,len(P)-1,3):
        a,b,c,d=P[k:k+4]
        for i in range(n):
            u=i/n; v=1-u; o.append(tuple(v**3*a[j]+3*v*v*u*b[j]+3*v*u*u*c[j]+u**3*d[j] for j in(0,1)))
    o.append(P[-1]); return o
def hx(h,a=255): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in(0,2,4))+(a,)
def mixc(a,b,k): return tuple(int(x+(y-x)*k) for x,y in zip(a,b))
def stroke(d,pts,w0,w1,c,peak=.5):
    """line with a swelling width"""
    n=len(pts)
    for i in range(n-1):
        u=i/(n-1); w=w0+(w1-w0)*math.sin(math.pi*min(1,u/(2*peak) if u<peak else .5+(u-peak)/(2*(1-peak))))
        d.line([pts[i],pts[i+1]],fill=c,width=max(1,int(w))); r=w/2; d.ellipse([pts[i][0]-r,pts[i][1]-r,pts[i][0]+r,pts[i][1]+r],fill=c)
def eye(im,cx,cy,s,m,q):
    """m=-1 left / +1 right eye on the picture; outer corner is on the m side"""
    op=q.get('open',1.); W=150*s*q.get('ew',1); H=125*s*op; ln=hx(q.get('line','#1c1016')); d=ImageDraw.Draw(im); tilt=q.get('tilt',18)*s
    X=lambda x:cx+m*x; inn=(X(-W),cy+18*s+q.get('inner',0)*s); out=(X(W),cy-tilt)
    if op<.12:
        p=bez([inn,(X(-W*.4),cy+46*s),(X(W*.5),cy+42*s),out]); stroke(d,p,10*s,24*s,ln,.6); return
    top=bez([inn,(X(-W*.72),cy-H*1.18),(X(W*.55),cy-H*1.32),out]); bot=bez([out,(X(W*.80),cy+H*.88),(X(-W*.45),cy+H*1.05),inn])
    msk=Image.new('L',im.size,0); ImageDraw.Draw(msk).polygon(top+bot,fill=255)
    L=Image.new('RGBA',im.size,(0,0,0,0)); e=ImageDraw.Draw(L); e.rectangle([cx-W*1.3,cy-H*1.6,cx+W*1.3,cy+H*1.6],fill=hx('#fbf7f4'))
    lx,ly=q.get('look',(0,0)); ix=cx+lx*W*.45; iy=cy-4*s+ly*40*s; rw=84*s*q.get('iw',1); rh=112*s*q.get('iw',1); A=hx(q['iris'][0]); B=hx(q['iris'][1])
    e.ellipse([ix-rw,iy-rh,ix+rw,iy+rh],fill=ln)
    n=46
    for i in range(n):
        u=i/(n-1); y0=iy-rh*.92+u*rh*1.84; k=1-((y0-iy)/(rh*.93))**2; h=rw*.90*math.sqrt(max(0,k)); e.rectangle([ix-h,y0,ix+h,y0+rh*1.9/n+1],fill=mixc(A,B,min(1,u*1.15)))
    e.ellipse([ix-rw*.40,iy-rh*.42,ix+rw*.40,iy+rh*.36],fill=ln)
    e.pieslice([ix-rw*.62,iy+rh*.05,ix+rw*.62,iy+rh*.84],20,160,fill=mixc(B,(255,255,255,255),.35))
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).polygon(top+[(p[0],p[1]+44*s) for p in top[::-1]],fill=(70,50,90,105)); L.alpha_composite(sh)
    e=ImageDraw.Draw(L); e.ellipse([ix-rw*.62,iy-rh*.66,ix-rw*.02,iy-rh*.16],fill=(255,255,255,255)); e.ellipse([ix+rw*.22,iy+rh*.26,ix+rw*.50,iy+rh*.48],fill=(255,255,255,235))
    L.putalpha(ImageChops.multiply(L.getchannel('A'),msk)); im.alpha_composite(L); d=ImageDraw.Draw(im)
    tw=q.get('lid',34)*s; stroke(d,top,tw*.5,tw,ln,.62)
    if q.get('lash'):
        for a,b in((.86,(70,-46)),(.96,(82,-14))): p=top[int(a*(len(top)-1))]; d.polygon([(p[0],p[1]-12*s),(p[0]+m*b[0]*s,p[1]+b[1]*s),(p[0],p[1]+16*s)],fill=ln)
    d.polygon([(out[0]-m*14*s,out[1]-18*s),(out[0]+m*40*s,out[1]-26*s),(out[0]-m*4*s,out[1]+20*s)],fill=ln)
    stroke(d,bot[4:len(bot)-14],4*s,8*s,ln[:3]+(170,),.4)
    if op>.5: stroke(d,[(p[0],p[1]-44*s) for p in top[8:-4]],3*s,8*s,ln[:3]+(150,),.5)
def brow(im,cx,cy,s,m,q):
    d=ImageDraw.Draw(im); c=hx(q.get('brow','#3a1d10')); a=q.get('ba',0); w=q.get('bw',30)*s; L=165*s*q.get('ew',1); y=cy-(215+q.get('by',0))*s; X=lambda x:cx+m*x
    p=bez([(X(-L),y+a*1.0*s),(X(-L*.4),y-10*s+a*.35*s),(X(L*.4),y-26*s-a*.3*s),(X(L),y+14*s-a*.42*s)]); n=len(p); U=[];O=[]
    for i,(x,yy) in enumerate(p): u=i/(n-1); h=w*(1-.78*u**1.6)*(.75+.25*min(1,u*8)); U.append((x,yy-h/2)); O.append((x,yy+h/2))
    d.polygon(U+O[::-1],fill=c)
def mouth(im,cx,cy,s,q):
    d=ImageDraw.Draw(im); k=q.get('mouth','flat'); ln=hx('#3a1418')
    if k=='flat': stroke(d,bez([(cx-62*s,cy+4*s),(cx-20*s,cy-6*s),(cx+20*s,cy-6*s),(cx+62*s,cy+4*s)]),6*s,13*s,ln)
    if k=='frown': stroke(d,bez([(cx-95*s,cy+24*s),(cx-40*s,cy-22*s),(cx+40*s,cy-22*s),(cx+95*s,cy+24*s)]),7*s,16*s,ln)
    if k=='smile': stroke(d,bez([(cx-90*s,cy-14*s),(cx-34*s,cy+26*s),(cx+44*s,cy+26*s),(cx+100*s,cy-26*s)]),6*s,14*s,ln)
    if k in('open','yell','gasp'):
        w,h={'open':(80,46),'yell':(190,125),'gasp':(56,62)}[k]; w*=s; h*=s; f=.25 if k!='gasp' else 1
        pts=bez([(cx-w,cy+h*.35),(cx-w*.8,cy-h*(.9)),(cx+w*.8,cy-h*(.9)),(cx+w,cy+h*.35),(cx+w*.85,cy+h*1.15),(cx-w*.85,cy+h*1.15),(cx-w,cy+h*.35)])
        M=Image.new('L',im.size,0); ImageDraw.Draw(M).polygon(pts,fill=255); L=Image.new('RGBA',im.size,hx('#5a1220')); e=ImageDraw.Draw(L)
        e.ellipse([cx-w*.62,cy+h*.30,cx+w*.62,cy+h*1.7],fill=hx('#d8566a'))
        if k!='gasp': e.rectangle([cx-w,cy-h,cx+w,cy-h*.16],fill=hx('#fffaf2'))
        if k=='yell':
            e.rectangle([cx-w,cy+h*.68,cx+w,cy+h*1.3],fill=hx('#f1e7dd'))
            for i in range(-3,4): e.line([(cx+i*w*.27,cy-h),(cx+i*w*.27,cy-h*.16)],fill=hx('#cbb9b4'),width=int(5*s))
        L.putalpha(M); im.alpha_composite(L); stroke(ImageDraw.Draw(im),pts,9*s,13*s,ln)
def face(name,q):
    fn=D+'f_'+name+'.png'; im=Image.new('RGBA',(S,S),(0,0,0,0)); s=q.get('s',1.35); ex=q.get('ex',385); ey=q.get('ey',1010); d=ImageDraw.Draw(im)
    if q.get('blush'):
        b=Image.new('RGBA',im.size,(255,90,70,0)); g=Image.new('L',im.size,0); e=ImageDraw.Draw(g)
        for m in(-1,1): e.ellipse([1024+m*(ex+70)-150,ey+190,1024+m*(ex+70)+150,ey+330],fill=int(130*q['blush']))
        b.putalpha(g.filter(ImageFilter.GaussianBlur(50))); im.alpha_composite(b)
    d=ImageDraw.Draw(im)
    for x,y in q.get('freckles',[]): d.ellipse([1024+x-13,ey+y-11,1024+x+13,ey+y+11],fill=hx(q.get('fc','#b4603a'),190))
    for l in q.get('wrinkle',[]): stroke(d,bez([(1024+a,ey+b) for a,b in l]),4,13,hx('#8a4a3a',190))
    for m in(-1,1):
        e=dict(q); e.update(q.get('L' if m<0 else 'R',{})); eye(im,1024+m*ex,ey,s,m,e); brow(im,1024+m*ex,ey,s,m,e)
    d=ImageDraw.Draw(im)
    for l,c,w in q.get('scar',[]): stroke(d,[(1024+a,ey+b) for a,b in bez(l)] if len(l)>=4 else [(1024+a+(l[1][0]-a)*i/20,ey+b+(l[1][1]-b)*i/20) for (a,b) in l[:1] for i in range(21)],6,w,hx(c,235),.4)
    if q.get('nose',1): stroke(d,bez([(1016,ey+210),(1006,ey+255),(1000,ey+285),(1034,ey+290)]),4,11,hx(q.get('nc','#9a5a48'),200))
    if q.get('plaster'):
        P=Image.new('RGBA',(330,120),(0,0,0,0)); e=ImageDraw.Draw(P); e.rounded_rectangle([4,4,326,116],50,fill=hx('#f0c98f'),outline=hx('#b98a4e'),width=7); e.rectangle([112,8,218,112],fill=hx('#fbe6bf')); P=P.rotate(9,expand=True,resample=3); im.alpha_composite(P,(1024-P.width//2,ey+205-P.height//2))
    mouth(im,1024+q.get('mx',0),ey+q.get('my',455),s*q.get('ms',1),q); im.resize((1024,1024),Image.LANCZOS).save(fn); return fn
FR=[(-520,250),(-440,300),(-590,320),(-360,262),(520,250),(440,300),(590,320),(360,262)]
DAM=dict(s=1.5,ex=398,my=420,iris=('#0b5a55','#5ff0c8'),brow='#7a2a10',freckles=FR,plaster=1,blush=.5,line='#1d1418')
AKE=dict(ey=900,ex=400,iris=('#174a86','#8fe6ff'),brow='#565b66',bw=74,ba=92,by=-52,s=1.42,ew=1.02,iw=.66,tilt=30,lid=40,open=.78,inner=26,my=570,wrinkle=[[(-250,-330),(-90,-370),(90,-370),(250,-330)],[(-200,-420),(-70,-450),(70,-450),(200,-420)],[(-55,-190),(-30,-150),(-34,-110),(-50,-70)],[(55,-190),(30,-150),(34,-110),(50,-70)]],scar=[([(430,-300),(520,330)],'#c8604e',26)],nc='#7a4638')
APK=dict(ex=395,iris=('#4a1a9a','#d79bff'),brow='#2a2456',lash=1,lid=38,blush=.6,s=1.52,bw=24)
CUT_=[([(470,90),(250,190)],'#d23a3a',30)]
ALL={'dam':dict(DAM,mouth='flat',ba=22),'dam_sad':dict(DAM,mouth='flat',ba=-38,by=16,look=(-.3,-.25)),'dam_gasp':dict(DAM,mouth='gasp',ba=-30,by=34,iw=.86,open=1.1),'dam_det':dict(DAM,mouth='frown',ba=62,by=-34,open=.82),
 'ake':dict(AKE,mouth='frown',ms=1.1),'ake_yell':dict(AKE,mouth='yell',my=575,ms=1.0),
 'apk':dict(APK,mouth='smile',ba=18),'apk_w':dict(APK,mouth='open',ba=-44,by=16,ms=.8),
  'dam_bl':dict(DAM,mouth='flat',ba=22,open=.05),'dam_low':dict(DAM,mouth='frown',ba=-40,by=20,open=.55,look=(0,.75),ms=.7),'dam_cut':dict(DAM,mouth='flat',ba=-22,by=22,iw=.80,open=1.12,scar=CUT_),'dam_cut2':dict(DAM,mouth='frown',ms=.7,ba=-34,by=12,open=.62,look=(0,.7),scar=CUT_),'dam_cutbl':dict(DAM,mouth='frown',ms=.7,ba=-34,by=12,open=.05,scar=CUT_),
 'dam_wow':dict(DAM,mouth='open',ms=.7,ba=-12,by=30,open=1.1,scar=CUT_),'dam_calm':dict(DAM,mouth='flat',ba=48,by=-22,open=.86,scar=CUT_),'dam_say':dict(DAM,mouth='open',ms=.75,ba=50,by=-22,open=.86,scar=CUT_),'dam_roar':dict(DAM,mouth='yell',ms=.85,my=455,ba=78,by=-40,open=.95,iw=.86,scar=CUT_),'dam_grit':dict(DAM,mouth='yell',ms=.62,my=430,ba=70,by=-34,open=.7),
 'ake_mid':dict(AKE,mouth='open',my=575,ms=1.35),'ake_cold':dict(AKE,mouth='flat',my=560,ba=60,by=-30,open=.62,ms=1.1),'ake_coldo':dict(AKE,mouth='open',my=570,ba=60,by=-30,open=.62,ms=1.0),
 'apk_c':dict(APK,mouth='frown',ms=.55,ba=-44,by=16),'apk_bl':dict(APK,mouth='smile',ba=18,open=.05),'apk_g':dict(APK,mouth='gasp',ba=-46,by=26,ms=.95,iw=.9,open=1.08),'ats_d':dict(iris=('#a04a08','#ffd76a'),brow='#a8487a',ba=52,by=-22,open=.8,mouth='flat',lash=1,blush=.7,s=1.45,look=(.35,-.4)),
 'kol':dict(iris=('#7a0f5a','#ff5fd0'),brow='#15121c',ba=56,by=-32,open=.72,mouth='none',nose=0,s=1.52,ex=395),'ats':dict(iris=('#a04a08','#ffd76a'),brow='#a8487a',ba=30,mouth='smile',lash=1,blush=.7,s=1.4,look=(.35,-.3))}
if __name__=='__main__':
    os.makedirs(D,exist_ok=True); os.makedirs(os.path.join(D,'..','test'),exist_ok=True)
    for k,q in ALL.items(): face(k,q)
    im=Image.new('RGB',(7*400,4*400),'#f0b48c')
    for i,k in enumerate(ALL): f=Image.open(D+'f_'+k+'.png').resize((400,400)); im.paste(f,(i%7*400,i//7*400),f)
    im.save(os.path.join(D,'..','test','faces.jpg'))
