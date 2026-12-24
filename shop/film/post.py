# python post.py FRAMEDIR OUT.mp4 : motion blur, upscale, grade, title, captions, sound
import sys,os,subprocess,numpy as np,math
H_=os.path.dirname(os.path.abspath(__file__)); B=H_+'/../'; sys.path.insert(0,H_+'/../../snow/film')
import mb; from PIL import Image,ImageDraw,ImageFont,ImageFilter
D,OUT=sys.argv[1:3]; FPS=24; NF=251; W,H=1080,1920; FN=B+'../smile/tex/Rubik-Black.ttf'; WH=(255,255,255); YE=(255,214,64); RE=(255,96,84); BL=(150,226,255); INK=(24,16,48)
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
TITLE=card([('Клиент *сәлемге*',YE),('*жауап бермегенде...*',YE)],82)
cap=[(.06,.86,'*Саламатсыз ба!*',BL,96),(.90,2.05,'Қандай киім *іздедіңіз?*',BL,74),(2.16,3.0,'*Шық!*',RE,150),(3.12,3.98,'*Шық #@*%!'.replace('#@*%!','#@&%!*'),RE,140),(4.03,5.2,'*Шық!*',RE,160),(5.36,6.34,'Шық *магазиннен!*',RE,96),(6.42,7.5,'*Жоғал!*',RE,150)]
CD=[(a,b,card([(t,c)],z),z,i) for i,(a,b,t,c,z) in enumerate(cap)]
def put(im,c,s,rot,x,y): q=c.resize((max(2,int(c.width/2*s)),max(2,int(c.height/2*s))),Image.LANCZOS).rotate(rot,Image.BICUBIC,expand=True); im.paste(q,(int(x-q.width/2),int(y-q.height/2)),q)
def pop(u): return .55+.60*(u/.085) if u<.085 else 1.15-.15*min(1,(u-.085)/.11)
yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W/2)/(W*.72))**2+((yy-H/2)/(H*.62))**2); VG=(1-.16*np.clip(r-.45,0,1)**1.6)[:,:,None].astype('f4')
def frame(i):
    im=Image.fromarray(mb.mblur(D,i,0,NF-1,shutter=.30)[:,:,::-1]).resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,50,2)); a=(np.asarray(im,'f4')/255)**.92; l=(a@np.array([.2126,.7152,.0722],'f4'))[...,None]; a=(l+(a-l)*1.30).clip(0,1); a=(a*.74+a*a*(3-2*a)*.26)*np.array([1.015,1,.975],'f4')*VG; im=Image.fromarray((a.clip(0,1)*255+.5).astype('u1')); t=i/FPS
    put(im,TITLE,(1+.008*math.sin(t*2.2))*(.9+.1*min(1,t/.2)),0,W/2,292)
    for a_,b_,c,z,k in CD:
        if a_-.02<=t<b_: u=t-a_+.02; loud=z>=140; j=math.exp(-u*4)*(1 if loud else 0); put(im,c,pop(u)+.03*loud*math.sin(u*40)*math.exp(-u*3),(-2.5,1.5,-3,2,-3,1.5,3)[k]+3*j*math.sin(u*55),W/2+14*j*math.sin(u*70),1500+10*j*math.cos(u*63))
    return im
if __name__=='__main__':
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',B+'audio/mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:a','aac','-b:a','256k','-movflags','+faststart','-t',str(NF/FPS),OUT],stdin=subprocess.PIPE)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as ex:
        for i in range(0,NF,48):
            for im in ex.map(frame,range(i,min(NF,i+48))): p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); print('ok',OUT,os.path.getsize(OUT)//1024,'KB')
