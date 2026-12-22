# procedural textures -> PNG (run once, before the first render)
import numpy as np, os, sys
from PIL import Image, ImageDraw, ImageFilter
import math, random
D=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'tex',''); os.makedirs(D,exist_ok=True)
rng=np.random.default_rng(3)
def fnoise(h,w,beta=1.6,seed=0,sx=1,sy=1):
    r=np.random.default_rng(seed); fy=np.fft.fftfreq(h)[:,None]*h*sy; fx=np.fft.rfftfreq(w)[None]*w*sx
    f=np.hypot(fx,fy); f[0,0]=1; s=(r.normal(size=f.shape)+1j*r.normal(size=f.shape))/f**beta; s[0,0]=0
    a=np.fft.irfft2(s,s=(h,w)); a-=a.min(); return a/a.max()
def save(a,n): Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).save(D+n)
def hexc(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16)/255 for i in(0,2,4)])
# planks (planks run along x)
def planks(name,base,dark,light,rows=8,H=1024,W=2048,gap=5):
    out=np.zeros((H,W,3)); bmp=np.ones((H,W)); ph=H//rows; r=random.Random(5)
    for i in range(rows):
        cut=r.randint(0,W); 
        for part in(0,1):
            g=fnoise(ph,W,1.25,seed=i*2+part,sx=1,sy=.055); g2=fnoise(ph,W,.75,seed=90+i*2+part,sx=1.0,sy=.02)
            yy=np.linspace(0,1,ph)[:,None]; ring=.5+.5*np.sin((yy*7+g*9+r.random()*6)*2.2)
            t=np.clip(.32*ring+.5*g+.35*g2-.12+r.uniform(-.16,.16),0,1)[...,None]
            c=hexc(dark)*(1-t)+hexc(base)*t; c=c*(1-.35*t**3)+hexc(light)*.35*t**3
            m=np.zeros((ph,W),bool); m[:,:]=False
            xs=(np.arange(W)-cut)%W; m[:, xs< W*.55]=True
            if part: m=~m
            sl=slice(i*ph,(i+1)*ph); out[sl][m]=c[m]; b=.75+.25*g2; bb=bmp[sl]; bb[m]=b[m]
            e=np.minimum(xs, np.abs(xs-int(W*.55))); e=np.minimum(e,W-xs); bb[:,e<3]*=.2; out[sl][:,e<3]*=.35
        k=np.minimum(np.arange(ph),ph-1-np.arange(ph)); ed=np.clip(k/gap,0,1)[:,None]; bmp[i*ph:(i+1)*ph]*=.15+.85*ed; out[i*ph:(i+1)*ph]*=(.4+.6*ed)[...,None]
    save(out,name+'.png'); save(bmp,name+'_b.png')
planks('floor','#b87440','#7a4422','#e0a66a',8)
planks('siding','#c8d3dc','#9fb0bd','#eef4f8',8,gap=9)
planks('darkwood','#7a4a28','#4a2a16','#a8703f',6)
# knit (V stitches) height + color variation
def knit(n=16,S=1024):
    h=np.zeros((S,S)); y,x=np.mgrid[0:S,0:S]/S*n; u=x%1; v=y%1
    for side in(0,1):
        cx=.27 if side==0 else .73; sl=(1 if side==0 else -1)*.42
        for k in(-1,0,1):
            vv=v-k-.5; uu=(u-cx)-sl*vv*.55; d=(uu/.235)**2+(vv/.70)**2; h=np.maximum(h,np.sqrt(np.clip(1-d,0,1)))
    h+=.12*fnoise(S,S,.3,seed=4); h/=h.max(); save(h,'knit_b.png')
    c=.62+.38*h; save(np.repeat(c[...,None],3,2),'knit.png')
knit()
# generic tiling noises
save(fnoise(1024,1024,1.0,seed=11),'n_mid.png'); save(fnoise(1024,1024,.45,seed=12),'n_fine.png'); save(fnoise(1024,1024,1.7,seed=13),'n_big.png')
# pajama pattern
def flake(d,cx,cy,r,col,w):
    for k in range(6):
        a=k*math.pi/3; ex,ey=cx+math.cos(a)*r,cy+math.sin(a)*r; d.line([cx,cy,ex,ey],fill=col,width=w)
        for q in(.5,.78):
            bx,by=cx+math.cos(a)*r*q,cy+math.sin(a)*r*q
            for s in(-1,1): d.line([bx,by,bx+math.cos(a+s*.9)*r*.28,by+math.sin(a+s*.9)*r*.28],fill=col,width=w)
def pj(name,bg,fg):
    S=2048; im=Image.new('RGB',(S,S),bg); d=ImageDraw.Draw(im); n=4; st=S//n
    for i in range(-1,n+1):
        for j in range(-1,n+1):
            cx=(i+.5)*st; cy=(j+.5)*st; flake(d,cx,cy,st*.27,fg,22); 
            d.ellipse([cx+st/2-20,cy+st/2-20,cx+st/2+20,cy+st/2+20],fill=fg)
    im=im.resize((1024,1024),Image.LANCZOS); im.save(D+name)
pj('pj.png','#17908c','#f6fbfb')
# wallpaper: soft stripes + small sprigs
def wall():
    S=1024; im=Image.new('RGB',(S,S),'#2f5d50'); d=ImageDraw.Draw(im); n=4; st=S//n
    for i in range(n*2):
        if i%2: d.rectangle([i*st/2,0,(i+1)*st/2,S],fill='#346558')
    for i in range(-1,n+1):
        for j in range(-1,n+1):
            cx=(i+.25+(j%2)*.5)*st; cy=(j+.5)*st; c='#d9b86a'
            for k in range(3): 
                w=34-9*k; yy=cy+18-k*20; d.polygon([(cx-w,yy),(cx+w,yy),(cx,yy-34)],fill=c)
            d.rectangle([cx-4,cy+18,cx+4,cy+34],fill=c)
    im=im.filter(ImageFilter.GaussianBlur(.8)); im.save(D+'wall.png')
wall()
# frost for window corners: alpha
def frost():
    S=1024; y,x=np.mgrid[0:S,0:S]/(S-1)*2-1; r=np.sqrt((np.abs(x)**3.2+np.abs(y)**3.2))**(1/1.6); 
    n=fnoise(S,S,1.25,seed=21); f=fnoise(S,S,.62,seed=22); g=fnoise(S,S,.2,seed=23)
    # fern-like crystals: radial streak noise
    a=np.arctan2(y,x); st=np.abs(np.sin(a*46+n*26))**.6; m=np.clip((r-.62+(n-.5)*.55)*1.5,0,1); m=m*m*(3-2*m); m=m*(.50+.32*f+.28*st*(1-m))*(.85+.3*g); save(np.clip(m,0,.96),'frost.png')
frost()
# soft smoke sprite
def smoke():
    S=512; y,x=np.mgrid[0:S,0:S]/(S-1)*2-1; r=np.hypot(x,y); n=fnoise(S,S,1.5,seed=31); save(np.clip((1-r)*1.6,0,1)**1.6*np.clip((n-.25)*1.8,0,1),'smoke.png')
smoke()
# hair streaks: along u constant, across v varying
v=fnoise(8,1024,.55,seed=41,sy=.01); save(np.repeat(v[:1],64,0).T,'hair_b.png')
# plaid for blanket / stocking stripes
def rug():
    S=1536; y,x=np.mgrid[0:S,0:S]/(S-1)*2-1; r=np.hypot(x,y); a=np.arctan2(y,x); cols=[hexc(c) for c in('#8c2a2a','#e9dcc0','#2d6a6a','#d9a441','#8c2a2a','#e9dcc0','#2d6a6a','#8c2a2a','#d9a441','#2d6a6a','#8c2a2a','#e9dcc0')]
    k=np.clip((r*len(cols)).astype(int),0,len(cols)-1); im=np.stack([np.array([c[i] for c in cols])[k] for i in range(3)],-1)
    t=.5+.5*np.sin(a*(40+k*26)+ (r*len(cols)%1)*3.2); prof=np.sqrt(np.clip(1-((r*len(cols)%1)*2-1)**2,0,1)); h=prof*(.7+.3*t); im=im*(.55+.45*h[...,None]); save(im,'rug.png'); save(h,'rug_b.png')
rug()
print(os.listdir(D))
