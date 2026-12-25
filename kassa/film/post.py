# motion blur, upscale, grade, title, captions, sound
import sys,os,subprocess,numpy as np,math
H_=os.path.dirname(os.path.abspath(__file__)); B=H_+'/../'; sys.path.insert(0,H_+'/../../snow/film')
import cv2; cv2.setNumThreads(1); import mb; from PIL import Image,ImageDraw,ImageFont,ImageFilter
D,OUT=sys.argv[1:3]; PART=[int(x) for x in sys.argv[3:5]]; FPS=24; NF=1043; W,H=1080,1920; FN=B+'../smile/tex/Rubik-Black.ttf'; WH=(255,255,255); YE=(255,214,64); RE=(255,96,84); BL=(150,226,255); INK=(24,16,48)
def card(lines,size,SS=2):
    """lines of 'plain *accent*' , colour"""
    f=ImageFont.truetype(FN,size*SS); o=int(size*.12*SS); LH=int(size*1.2*SS); ws=[''.join(l.split('*')) for l,_ in lines]; w=int(max(f.getlength(x) for x in ws))+2*o+60; im=Image.new('RGBA',(w,LH*len(lines)+2*o+60),INK+(0,)); d=ImageDraw.Draw(im)
    for ps in(0,1):
        for i,(l,c) in enumerate(lines):
            x=(w-f.getlength(ws[i]))/2; y=o+20+i*LH
            if ps==0: d.text((x,y+5*SS),ws[i],font=f,fill=INK,stroke_width=o,stroke_fill=INK); d.text((x,y),ws[i],font=f,fill=INK,stroke_width=o,stroke_fill=INK)
            else:
                for k,p in enumerate(l.split('*')):
                    if p: d.text((x,y),p,font=f,fill=c if k%2 else WH); x+=f.getlength(p)
    return im
TITLE=card([('Шетелдік *клиент*',YE),('*келгенде...*',YE)],88)
OR=(255,186,120)
cap=[(.08,2.1,'Спокойной ночи, / *приятного аппетита!*',BL,74),(4.38,5.62,'*Good morning,* / *teacher!*',BL,84),(5.74,6.34,'*Good morning*',OR,84),(6.4,7.95,'*Sit down, please!*',BL,88),(8.26,9.24,'*One... пуховик?*',BL,88),(9.28,10.1,'Yeah, *one coat*',OR,84),(12.42,13.4,'*One, yes?*',BL,96),(13.68,14.75,'*Yes, yes*',OR,96),
 (14.98,16.05,'*How much is it?*',OR,88),(16.18,17.2,'*My name is Zarangul!*',BL,72),(17.25,19.7,'*Nice to meet you!*',BL,84),(20.28,21.6,'I said: *how much / is it?*',OR,84),(21.92,23.3,'*My name is Zarangul!*',BL,72),(24.1,24.66,'*A-a!*',BL,110),(24.66,26.0,'*One, two, three...*',BL,84),(26.04,26.64,'*Three!*',BL,110),(26.68,27.4,'*Three?*',OR,110),(28.86,30.25,'*Three... five!*',BL,96),(30.35,31.3,'*Thirty... thirty...*',BL,84),(31.35,32.05,'*Thirty-five?*',OR,90),
 (32.12,33.22,'*Қиналмай-ақ қой!*',OR,92),(33.26,34.44,'Қиналып тұрғанымды / *көріп тұрсың ба?!*',RE,78),(34.46,35.64,'Неге *ағылшынша* / *айтасың?!*',RE,86),(35.72,37.1,'*Аласың ба?!*',RE,120),(37.25,38.9,'Иә, алам. *Пакет?*',OR,88),(39.1,40.9,'Ағылшынша... *пакет?*',OR,80),(41.32,42.06,'*Пакет жоқ саған!*',RE,96),(42.08,43.4,'*NO PACKETS!*',RE,118)]
SH={32.12,34.46,35.72,41.32,42.08}
CD=[(a,b,card([(l.strip(),c) for l in t.split('/')],z),a in SH,i) for i,(a,b,t,c,z) in enumerate(cap)]
def put(im,c,s,rot,x,y): q=c.resize((max(2,int(c.width/2*s)),max(2,int(c.height/2*s))),Image.LANCZOS).rotate(rot,Image.BICUBIC,expand=True); im.paste(q,(int(x-q.width/2),int(y-q.height/2)),q)
def pop(u): return .55+.60*(u/.085) if u<.085 else 1.15-.15*min(1,(u-.085)/.11)
yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W/2)/(W*.72))**2+((yy-H/2)/(H*.62))**2); VG=(1-.16*np.clip(r-.45,0,1)**1.6)[:,:,None].astype('f4')
def frame(i):
    im=Image.fromarray(mb.mblur(D,i,max([0]+[c for c in CUTS if c<=i]),min([NF]+[c for c in CUTS if c>i])-1,shutter=.30)[:,:,::-1]).resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,50,2)); a=(np.asarray(im,'f4')/255)**.92; l=(a@np.array([.2126,.7152,.0722],'f4'))[...,None]; a=(l+(a-l)*1.10).clip(0,1); a=(a*.74+a*a*(3-2*a)*.26)*np.array([1.015,1,.975],'f4')*VG; im=Image.fromarray((a.clip(0,1)*255+.5).astype('u1')); t=i/FPS
    put(im,TITLE,(1+.008*math.sin(t*2.2))*(.9+.1*min(1,t/.2)),0,W/2,240)
    for a_,b_,c,z,k in CD:
        if a_-.02<=t<b_: u=t-a_+.02; loud=z; j=math.exp(-u*4)*(1 if loud else 0); put(im,c,pop(u)+.03*loud*math.sin(u*40)*math.exp(-u*3),(-2,1.5,-1.5,2)[k%4]+3*j*math.sin(u*55),W/2+14*j*math.sin(u*70),1500+10*j*math.cos(u*63))
    return im
CUTS=[round(c*24+.499) for c in(5.6333,8.0333,14.9667,19.8333,26,30,33.2333,39.0667,40.9667)]
if __name__=='__main__':
    # python post.py FRAMEDIR OUT.mp4 FIRST END : one silent piece (join.sh runs the pieces side by side and adds the sound)
    a,b=PART; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','1','-preset','medium','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',OUT],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait(); print('ok',OUT)
