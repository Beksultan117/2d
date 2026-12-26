# python bpost.py FRAMEDIR OUT.mp4 FIRST END : motion blur, upscale, grade, hit flashes, captions, end title (one silent piece ; join.sh joins them)
import sys,os,subprocess,numpy as np,math
H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_+'/../../snow/film')
import cv2; cv2.setNumThreads(1); import mb; from PIL import Image,ImageDraw,ImageFont,ImageFilter
sys.path.insert(0,H_); from bclock import FPS,CUT,SHOTS,captions
W,H=1080,1920; FN=H_+'/../fonts/Montserrat-Black.ttf'; WH=(255,255,255); YE=(255,210,31); RE=(255,74,61); VI=(190,160,255); INK=(18,16,26); S0=dict(SHOTS); SS=2
def words(ws,size,maxw=.88):
    """one line, every word its own colour ; returns [(image, x centre from the middle)]"""
    while True:
        f=ImageFont.truetype(FN,size*SS); L=[f.getlength(w) for w,_ in ws]; g=size*SS*.27; T=sum(L)+g*(len(ws)-1)
        if T<W*SS*maxw: break
        size-=2
    o=int(size*.13*SS); x=-T/2; out=[]
    for (w,c),l in zip(ws,L):
        im=Image.new('RGBA',(int(l)+2*o+40,int(size*1.5*SS)+2*o),INK+(0,)); d=ImageDraw.Draw(im); y=im.height/2; sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).text((o+20,y+5*SS),w,font=f,fill=(0,0,0,150),stroke_width=o+4,stroke_fill=(0,0,0,150),anchor='lm'); im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(5*SS))); d=ImageDraw.Draw(im)
        d.text((o+20,y),w,font=f,fill=c,stroke_width=o,stroke_fill=INK,anchor='lm'); out.append((im,(x+l/2)/SS)); x+=l+g
    return out
ACC=dict(damir=YE,ake=RE,apke=VI); BIG={'БІР!':150,'ЕКІ!':150,'ҮШ!':170,'БІР...':140,'ЕКІ...':140,'КЕТ.':150}
CD=[]
for a,b,ws,who in captions():
    if 74.6<a<75 or 78.8<a<79.6: continue   # these words are written on the page itself
    t0=ws[0][0]; z=BIG.get(t0,86) if len(ws)==1 else 86; CD.append((a,b,words([(w,ACC[who] if c else WH) for w,c,_ in ws],z),[q for _,_,q in ws],z>90 or who=='ake'))
q_=lambda n,u:S0[n]+u
FL=[(q_('gift',.80),.35,(255,240,190)),(q_('star',.40),.30,(255,236,190)),(q_('split',1.02),.60,(255,246,220)),(q_('fall',.50),.45,(255,226,190)),(q_('step',1.72),.22,(190,240,255)),(q_('miss1',.86),.28,(255,220,180)),(q_('miss2',.68),.34,(255,220,180)),(q_('miss3',1.18),.40,(200,244,255)),(q_('what',1.86),.42,(255,226,180)),(q_('hit',.32),.85,(255,250,236)),(q_('title',.36),.35,(255,222,180))]
TT=[words([('БАЛҒАШЫ',YE)],176,.94),words([('БІР СОҚҚЫ ЖЕТЕДІ',WH)],74)]
def put(im,c,s,rot,x,y,al=1):
    q=c.resize((max(2,int(c.width/SS*s)),max(2,int(c.height/SS*s))),Image.LANCZOS)
    if rot: q=q.rotate(rot,Image.BICUBIC,expand=True)
    im.paste(q,(int(x-q.width/2),int(y-q.height/2)),q if al>=1 else q.getchannel('A').point(lambda v:int(v*al)))
def pop(u): return .62+.52*(u/.07) if u<.07 else 1.14-.14*min(1,(u-.07)/.10)
yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W/2)/(W*.72))**2+((yy-H/2)/(H*.62))**2); VG=(1-.20*np.clip(r-.45,0,1)**1.6)[:,:,None].astype('f4')
def frame(D,i):
    lo=max(c for c in CUT if c<=i); hi=min(c for c in CUT if c>i)-1; im=Image.fromarray(mb.mblur(D,i,lo,hi,shutter=.36)[:,:,::-1]).resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.7,65,2)); t=i/FPS
    a=(np.asarray(im,'f4')/255)**.94; l=(a@np.array([.2126,.7152,.0722],'f4'))[...,None]; a=(l+(a-l)*1.10).clip(0,1); a=(a*.72+a*a*(3-2*a)*.28)*VG
    for ft,k,c in FL:
        u=t-ft+.5/FPS
        if 0<=u<.22: k=k*math.exp(-u*15); a=a*(1-k)+np.array(c,'f4')/255*k
    im=Image.fromarray((a.clip(0,1)*255+.5).astype('u1')); y0=int(H*.735)
    for a_,b_,W_,st,loud in CD:
        if a_-.03<=t<b_-.03:
            for k,((c,x),w) in enumerate(zip(W_,st)):
                u=t-w+.03
                if u<0: continue
                j=math.exp(-u*5)*loud; put(im,c,pop(u)*(1+.035*j*math.sin(u*45)),0,W/2+x+9*j*math.sin(u*70),y0+7*j*math.cos(u*63))
    u=t-q_('title',.36)
    if u>=0:
        j=math.exp(-u*6); s=1+1.3*max(0,1-u/.10); put(im,TT[0][0][0],s*(1+.01*math.sin(t*3)),0,W/2+16*j*math.sin(u*70),H*.755+12*j*math.cos(u*60),min(1,.3+u*9)); v=u-.42
        if v>=0: put(im,TT[1][0][0],pop(v),0,W/2,H*.835)
    return im
if __name__=='__main__':
    D,OUT=sys.argv[1:3]; a,b=int(sys.argv[3]),int(sys.argv[4])
    if OUT.endswith('.jpg'): S=[frame(D,i).resize((360,640),Image.LANCZOS) for i in map(int,sys.argv[3:])]; o=Image.new('RGB',(364*len(S),640)); [o.paste(s,(k*364,0)) for k,s in enumerate(S)]; o.save(OUT,quality=90); sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','1','-preset','medium','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',OUT],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(D,i).tobytes())
    p.stdin.close(); assert p.wait()==0; print('ok',OUT)
