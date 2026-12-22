# python post.py FRAMEDIR OUT.mp4 [step] [crf] : upscale, grade, captions, mux
import sys,os,json,subprocess,numpy as np
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; sys.path.insert(0,B+'film')
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D,OUT=sys.argv[1],sys.argv[2]; STEP=int(sys.argv[3]) if len(sys.argv)>3 else 1; CRF=sys.argv[4] if len(sys.argv)>4 else '16'
T=json.load(open(B+'film/timing.json')); C=T['cut']; FPS=24; NF=int(round(C['end']*FPS)); W,H=1080,1920
FN=B+'fonts/LilitaOne-Regular.ttf'
WH=(255,255,255);YE=(255,214,64);RE=(255,92,82);OR=(255,154,46);BL=(150,226,255);GR=(140,235,150)
L=T['L'];S=T['S']
# (start,end,[(word,colour)...],size,y)
cap=[
(L[0]+0,L[0]+.34,[('NEVER',RE)],150),(L[0]+.34,L[0]+.66,[('bring a',WH)],128),(L[0]+.66,L[0]+1.22,[('SNOWMAN',BL)],150),(L[0]+1.22,L[0]+1.98,[('INSIDE!',YE)],158),
(L[1]+.0,L[1]+.42,[('But every',WH)],124),(L[1]+.42,L[1]+1.06,[('Christmas,',GR)],132),(L[1]+1.06,L[1]+1.38,[('he just',WH)],128),(L[1]+1.38,L[1]+2.06,[('stood there.',WH)],124),(L[1]+2.10,L[1]+2.95,[('Watching.',BL)],138),
(L[2]+.0,L[2]+.72,[('So this year,',WH)],120),(L[2]+.74,L[2]+1.14,[('LILY',OR)],150),(L[2]+1.14,L[2]+1.55,[('opened',WH)],130),(L[2]+1.55,L[2]+2.15,[('the ',WH),('DOOR.',YE)],138),
(L[3]+.0,L[3]+.42,[('He loved',WH)],128),(L[3]+.42,L[3]+1.34,[('the ',WH),('LIGHTS!',YE)],140),
(L[4]+.0,L[4]+.46,[('He loved',WH)],128),(L[4]+.46,L[4]+1.40,[('the ',WH),('COOKIES!',OR)],134),
(L[5]+.0,L[5]+.86,[('And the ',WH),('FIRE?',OR)],126),(L[5]+.88,L[5]+1.30,[('He ',WH),('REALLY',RE)],138),(L[5]+1.30,L[5]+1.54,[('loved',WH)],132),(L[5]+1.54,L[5]+2.40,[('the ',WH),('FIRE.',OR)],140),
(L[6]+.0,L[6]+.72,[('UH-OH!',YE)],170,205),
(L[7]+.0,L[7]+.40,[('She had',WH)],128),(L[7]+.40,L[7]+1.10,[('TEN',RE),(' seconds,',WH)],126),(L[7]+1.12,L[7]+1.50,[('and one',WH)],128),(L[7]+1.50,L[7]+2.00,[('CRAZY',OR)],152),(L[7]+2.00,L[7]+2.66,[('IDEA!',YE)],160),
(L[8]+.0,L[8]+.56,[('So now,',WH)],128),(L[8]+.56,L[8]+.96,[('he has',WH)],128),(L[8]+.96,L[8]+1.44,[('his very',WH)],128),(L[8]+1.44,L[8]+1.70,[('OWN',YE)],150),(L[8]+1.70,L[8]+2.45,[('ROOM.',BL)],156),
(C['s9']+.02,C['s9']+.62,[('SLAM!',RE)],190,238),(C['s12']+.19,C['s12']+.66,[('SLAM!',RE)],190,238),(C['s12']+.72,C['s12']+.95,[('KNOCK',WH)],150,238),(C['s12']+.99,C['end']+.1,[('KNOCK!',YE)],160,238),
(S[0]+.0,S[0]+.47,[('HEY!',RE)],180),(S[0]+.49,S[0]+1.12,[('Close the',BL)],128),(S[0]+1.12,S[0]+1.52,[('DOOR!',BL)],158),(S[1]+.0,S[1]+.56,[("You're letting",BL)],116),(S[1]+.56,S[1]+1.12,[('the ',BL),('HEAT',OR)],142),(S[1]+1.12,S[1]+1.54,[('IN!',BL)],170)]
SS=2
def card(ws,size):
    f=ImageFont.truetype(FN,size*SS); o=int(size*.105*SS); txt=''.join(w for w,_ in ws); bb=f.getbbox(txt,stroke_width=o); pad=int(26*SS); w=bb[2]-bb[0]+2*pad; h=bb[3]-bb[1]+2*pad+int(10*SS); x0=pad-bb[0]; y0=pad-bb[1]
    im=Image.new('RGBA',(w,h),(22,12,44,0)); sh=Image.new('L',(w,h),0); ImageDraw.Draw(sh).text((x0,y0+int(9*SS)),txt,font=f,fill=255,stroke_width=o); sh=sh.filter(ImageFilter.GaussianBlur(7*SS)); im.putalpha(sh.point(lambda v:int(v*.55)))
    d=ImageDraw.Draw(im); d.text((x0,y0+int(5*SS)),txt,font=f,fill=(22,12,44,255),stroke_width=o,stroke_fill=(22,12,44,255)); d.text((x0,y0),txt,font=f,fill=(34,20,64,255),stroke_width=o,stroke_fill=(34,20,64,255))
    # face with a soft vertical gradient
    x=x0
    for wd,c in ws:
        m=Image.new('L',(w,h),0); ImageDraw.Draw(m).text((x,y0),wd,font=f,fill=255); b=m.getbbox()
        if b:
            g=np.linspace(0,1,b[3]-b[1])[:,None,None]; top=np.array(c)*.0+np.minimum(255,np.array(c)*1.0+18); bot=np.array(c)*.86; a=(top*(1-g)+bot*g).clip(0,255); q=np.zeros((h,w,3),'u1'); q[b[1]:b[3]]=np.broadcast_to(a,(b[3]-b[1],w,3)).astype('u1'); im.paste(Image.fromarray(q),(0,0),m)
        x+=f.getlength(wd)
    return im
CARDS=[]
for i,c in enumerate(cap): im=card(c[2],c[3]); mw=960*SS; k=min(1,mw/im.width); CARDS.append((c[0],c[1],im,k,c[4] if len(c)>4 else 1330,(-1.6,1.4,-.8,1.8)[i%4]))
def pop(u):
    if u<0: return 0
    if u<.085: return .62+.50*(u/.085)
    if u<.19: v=(u-.085)/.105; return 1.12-.12*(v*v*(3-2*v))
    return 1.0+.012*min(1,u)
def overlay(im,t):
    on=[q for q in CARDS if q[0]-.02<=t<q[1]]
    for a,b,c,k,y,rot in on:
        if not any((o[4]>900)==(y>900) and o[0]>a for o in on):      # never two captions on top of each other: the newer one wins
            s=pop(t-a+.02)*k/SS; q=c.resize((max(1,int(c.width*s)),max(1,int(c.height*s))),Image.LANCZOS); 
            if abs(rot)>.01: q=q.rotate(rot,Image.BICUBIC,expand=True)
            im.paste(q,(W//2-q.width//2,y-q.height//2),q)
    return im
yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W/2)/(W*.72))**2+((yy-H/2)/(H*.62))**2); VG=(1-.20*np.clip(r-.45,0,1)**1.6)[:,:,None].astype('f4')
SAT,CON,GAM=1.15,.26,.935
ORD=[k for k in C if k!='end']; BND=[(int(np.ceil(C[k]*FPS-1e-6)),int(np.ceil(C[(ORD+['end'])[i+1]]*FPS-1e-6))-1) for i,k in enumerate(ORD)]
def shot_range(f):
    for a,b in BND:
        if a<=f<=b: return a,b
    return f,f
def grade(im,f):
    t=f/FPS; a=np.asarray(im,'f4')/255
    if BND[ORD.index('s7')][0]<=f<=BND[ORD.index('s7')][1]: a=(a*np.array([.95,1.02,1.16],'f4')).clip(0,1)   # calm the orange fire light on her face
    a=a**GAM; l=(a@np.array([.2126,.7152,.0722],'f4'))[...,None]; a=(l+(a-l)*SAT).clip(0,1); a=(a*(1-CON)+a*a*(3-2*a)*CON)*VG
    n=int(round(C['s9']*FPS))-f            # the door shuts: light goes out in the last frames of the fridge view
    if 1<=n<=3: a=a*(0.,.16,.55)[n-1]
    return Image.fromarray((a.clip(0,1)*255+.5).astype('u1'))
def frame(f):
    g=f
    while g>=0 and not os.path.exists(f'{D}/{g:04d}.png'): g-=1
    if g<0: g=min(int(x[:4]) for x in os.listdir(D) if x.endswith('.png'))
    if g==f and STEP==1:
        import mb; a,b=shot_range(f); q=mb.mblur(D,f,a,b); im=Image.fromarray(q[:,:,::-1])
    else: im=Image.open(f'{D}/{g:04d}.png').convert('RGB')
    if im.size!=(W,H): im=im.resize((W,H),Image.LANCZOS)
    im=im.filter(ImageFilter.UnsharpMask(1.6,55,2)); return overlay(grade(im,f),f/FPS)
if __name__=='__main__':
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',B+'audio/mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','slow' if STEP==1 else 'veryfast','-crf',CRF,'-pix_fmt','yuv420p','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:a','aac','-b:a','256k','-movflags','+faststart','-t',str(NF/FPS),OUT],stdin=subprocess.PIPE)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as ex:
        for im in ex.map(frame,range(NF)): p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); print('ok',NF,'frames',OUT,os.path.getsize(OUT)//1024,'KB')
