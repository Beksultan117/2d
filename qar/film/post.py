# python post.py FRAMEDIR OUT.mp4 ru|kz [mix.wav] : motion blur, upscale, grade, text, sound
import sys,os,subprocess,numpy as np,math
H_=os.path.dirname(os.path.abspath(__file__)); B=H_+'/../'; sys.path.insert(0,H_+'/../../snow/film')
import mb; from PIL import Image,ImageDraw,ImageFont,ImageFilter
D,OUT,LG=sys.argv[1:4]; MIX=sys.argv[4] if len(sys.argv)>4 else 'mix.wav'; FPS=24; NF=171; HF=100; W,H=1080,1920
TXT=dict(ru=['Не могу кинуть','в тебя *снежок,*','поэтому *лови так)))*'],kz=['Саған *қар* лақтыра','алмаймын, сондықтан','*былай ұстап ал)))*'])[LG]; SZ=dict(ru=84,kz=80)[LG]
f=ImageFont.truetype(B+'../smile/tex/Rubik-Black.ttf',SZ*2); o=int(SZ*.22); LH=int(SZ*1.22*2)
card=Image.new('RGBA',(W*2,LH*3+160),(18,12,40,0)); d=ImageDraw.Draw(card)
def flake(d,x,y,r,c,w):
    for a in range(6):
        u=a*math.pi/3; q=lambda k,v:(x+r*k*math.cos(v),y+r*k*math.sin(v)); d.line([(x,y),q(1,u)],fill=c,width=w); e=q(1,u); d.ellipse([e[0]-w/2,e[1]-w/2,e[0]+w/2,e[1]+w/2],fill=c)
        for s in(-1,1): p=q(.58,u); z=(p[0]+r*.36*math.cos(u+s*.9),p[1]+r*.36*math.sin(u+s*.9)); d.line([p,z],fill=c,width=w); d.ellipse([z[0]-w/2,z[1]-w/2,z[0]+w/2,z[1]+w/2],fill=c)
rows=[]
for i,l in enumerate(TXT): ps=[(p,(150,226,255) if k%2 else (255,255,255)) for k,p in enumerate(l.split('*')) if p]; w=f.getlength(''.join(p for p,_ in ps)); ex=LH*.80 if i==2 else 0; rows.append((W-(w+ex)/2,60+i*LH,ps,w))
for ps_ in(0,1):
    for x,y,ps,w in rows:
        if ps_==0: d.text((x,y+10),''.join(p for p,_ in ps),font=f,fill=(18,12,40),stroke_width=o,stroke_fill=(18,12,40))
        else:
            for p,c in ps: d.text((x,y),p,font=f,fill=c); x+=f.getlength(p)
x,y,_,w=rows[2]; fx,fy,fr=x+w+LH*.47,y+LH*.45,LH*.30; flake(d,fx,fy+6,fr,(18,12,40,255),44); flake(d,fx,fy,fr,(150,226,255,255),14)
yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W/2)/(W*.72))**2+((yy-H/2)/(H*.62))**2); VG=(1-.18*np.clip(r-.45,0,1)**1.6)[:,:,None].astype('f4')
def frame(i):
    a,b=(0,HF) if i<=HF else (HF+1,NF-1); im=Image.fromarray(mb.mblur(D,i,a,b,shutter=.28)[:,:,::-1]).resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,50,2)); a=(np.asarray(im,'f4')/255)**.94; l=(a@np.array([.2126,.7152,.0722],'f4'))[...,None]; a=(l+(a-l)*1.18).clip(0,1); a=(a*.78+a*a*(3-2*a)*.22)*VG; im=Image.fromarray((a.clip(0,1)*255+.5).astype('u1'))
    t=i/FPS; u=t-4.17; s=1.+.012*math.sin(t*2.2); dx=dy=rot=0
    if t<.25: s*=.90+.10*(1-(1-t/.25)**3)
    if u>=0: q=math.exp(-u*7); s*=1-.10*q; dx=20*q*math.sin(u*70); dy=20*q*math.cos(u*61); rot=2.5*q*math.sin(u*48)
    c=card.resize((int(W*s),int(card.height/2*s)),Image.LANCZOS).rotate(rot,Image.BICUBIC,expand=True); im.paste(c,(int(W//2-c.width//2+dx),int(362-c.height//2+dy)),c); return im
if __name__=='__main__':
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',B+'audio/'+MIX,'-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:a','aac','-b:a','256k','-movflags','+faststart','-t',str(NF/FPS),OUT],stdin=subprocess.PIPE)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as ex:
        for im in ex.map(frame,range(NF)): p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); print('ok',OUT,os.path.getsize(OUT)//1024,'KB')
