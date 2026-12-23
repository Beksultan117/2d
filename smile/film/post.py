# python post.py FRAMEDIR OUT.mp4 [step] [crf] : motion blur, upscale, grade, captions, sound
import sys,os,subprocess,numpy as np,re
HERE=os.path.dirname(os.path.abspath(__file__)); B=HERE+'/../'; sys.path.insert(0,HERE+'/../../snow/film')
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D,OUT=sys.argv[1],sys.argv[2]; STEP=int(sys.argv[3]) if len(sys.argv)>3 else 1; CRF=sys.argv[4] if len(sys.argv)>4 else '17'
C=eval(re.search(r'^C=(dict\(.*\))$',open(HERE+'/shots.py').read(),re.M)[1]); FPS=24; NF=int(round(C['end']*FPS)); W,H=1080,1920; FN=B+'tex/Rubik-Black.ttf'
WH=(255,255,255);YE=(255,214,64);RE=(255,96,84);BL=(150,226,255);GR=(150,240,150);OR=(255,164,60)
# start, text ( *word* = accent ), colour of the accent, size ; a card stays until the next one or its own end
cap=[(.92,'Жалпы',WH,112),(1.28,'*Телеграм*',BL,124),(1.80,'өте *удобный*, да?',BL,100,2.75),(3.26,'*Файл* мен',BL,116),(3.96,'*фото* жібересің',YE,108),(4.74,'Бірақ маған',WH,108),(5.80,'бір нәрсе',WH,112),(6.26,'*ұнамайды!*',RE,124,7.2),
(7.54,'*Смайликтері* бар ғой',YE,96,8.95),(10.22,'Слишком',WH,112),(10.94,'*преувеличенный*',RE,96),(12.0,'*смайликтер* ғой',YE,104,12.9),
(12.95,'Бір *достарың* бар',BL,100),(14.24,'настроение',GR,112),(15.16,'ұстап жүретін',WH,108),(15.60,'*достарың* бар ғой',BL,100,17.3),
(18.04,'Сондай бір *досым*',BL,98),(18.96,'маған Телеграмнан',WH,92),(20.06,'*шутка* жіберіпті',YE,102,21.1),(21.22,'Өте',WH,116),(22.16,'*онша емес* шутка',RE,100,23.3),(23.45,'*Талғат*',YE,128),(23.86,'*балғат!*',YE,128,24.6),(24.66,'Примерно',WH,108),(25.08,'сондай *шутка*',YE,108,26.6),
(27.08,'Сосын мен',WH,112),(28.28,'*ұят* болмасын',OR,108),(29.04,'дедім де,',WH,108),(29.40,'бір *жымиған*',YE,108),(30.52,'*күлкі* жібердім',YE,102,31.9),(32.22,'Жай *жымиған*',YE,108,33.5),
(35.5,'Анау *күлкі*',YE,112),(36.10,'тұрды да,',WH,112),(36.76,'*былай* барды ғой',OR,100,38.2),
(43.06,'*Аунап,*',OR,128),(44.36,'*жасы ағып* кетті',BL,102),(45.10,'Ондай адам бар ғой',WH,90,46.35),(46.86,'Мен *күлген жоқпын*',RE,92),(47.80,'ғой негізі',WH,108,49.2),
(49.36,'Содан кейін анау',WH,96),(50.50,'*«Қатырдым»* деп',YE,100),(51.36,'ойлап қалып,',WH,108),(51.94,'*қайта-қайта*',OR,116),(52.58,'*шутка* жібереді',YE,104,54.2),
(54.58,'Сосын',WH,112),(55.38,'Телеграмнан бір күні',WH,86),(56.34,'*тәтем* жазды',OR,112),(57.0,'*Онша емес* жаңалық',RE,92,58.35),(58.45,'*«Ағаң*',WH,116),(59.74,'*больницада.*',RE,116),(60.76,'Соған *тамағын*',YE,104),(61.36,'апарып берші»',WH,108),(61.90,'деп жазыпты',WH,108,62.6),
(63.12,'Аа, жарайды,',WH,108),(63.96,'*«ок»*',GR,150),(64.28,'дей салғанмын ғой',WH,92,65.5),(66.04,'Анау *«ок»*',GR,120),(66.66,'тұрды да, *бүйтіп*',OR,100,68.2),(71.14,'*Өте көңілді*',YE,112),(72.12,'барды да,',WH,112,73.2),(74.30,'*күліп* барды!',YE,116,75.4),
(75.72,'Сосын *тәтем* айтты:',OR,90),(76.62,'*«Сен...»*',RE,136,77.4),(80.06,'*«Мен саған*',WH,108),(80.48,'*серьёзно* айттым!',RE,100),(81.12,'Мен ойнап',WH,112),(81.56,'тұрған *жоқпын!»*',RE,100,82.5),
(82.74,'*Жоқ-жоқ, тәте!*',YE,104),(83.46,'Мен де ойнап',WH,108),(83.88,'тұрған *жоқпын!*',YE,104),(84.40,'Мен *серьёзно!*',YE,108,85.4),(85.54,'Мынандай *қол* бар ғой',YE,86,87.6),(88.40,'Сондай жіберіп едім,',WH,92),(89.28,'анау *қол*',YE,116),(89.80,'тұрды да...',WH,112,90.8)]
def card(txt,col,size,SS=2):
    ws=[(p,col if i%2 else WH) for i,p in enumerate(txt.split('*')) if p]; ws=ws if '*' in txt else [(txt,col)]; f=ImageFont.truetype(FN,size*SS); o=int(size*.11*SS); tx=''.join(w for w,_ in ws); bb=f.getbbox(tx,stroke_width=o); pad=26*SS; w=bb[2]-bb[0]+2*pad; h=bb[3]-bb[1]+2*pad+10*SS; x0=pad-bb[0]; y0=pad-bb[1]
    im=Image.new('RGBA',(w,h),(18,12,40,0)); sh=Image.new('L',(w,h),0); ImageDraw.Draw(sh).text((x0,y0+9*SS),tx,font=f,fill=255,stroke_width=o); im.putalpha(sh.filter(ImageFilter.GaussianBlur(7*SS)).point(lambda v:int(v*.55))); d=ImageDraw.Draw(im); d.text((x0,y0+5*SS),tx,font=f,fill=(18,12,40,255),stroke_width=o,stroke_fill=(18,12,40,255)); d.text((x0,y0),tx,font=f,fill=(30,20,60,255),stroke_width=o,stroke_fill=(30,20,60,255)); x=x0
    for wd,c in ws:
        m=Image.new('L',(w,h),0); ImageDraw.Draw(m).text((x,y0),wd,font=f,fill=255); im.paste(Image.new('RGBA',(w,h),c+(255,)),(0,0),m); x+=f.getlength(wd)
    return im
CARDS=[]
for i,c in enumerate(cap): im=card(*c[1:4]); CARDS.append((c[0],c[4] if len(c)>4 else cap[i+1][0],im,min(1,960*2/im.width),(-1.4,1.2,-.7,1.6)[i%4]))
def pop(u):
    if u<.085: return .62+.50*(u/.085)
    if u<.19: v=(u-.085)/.105; return 1.12-.12*(v*v*(3-2*v))
    return 1.+.012*min(1,u)
def overlay(im,t):
    for a,b,c,k,rot in CARDS:
        if a-.02<=t<b-.02: s=pop(t-a+.02)*k/2; q=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS).rotate(rot,Image.BICUBIC,expand=True); im.paste(q,(W//2-q.width//2,1440-q.height//2),q)
    return im
yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W/2)/(W*.72))**2+((yy-H/2)/(H*.62))**2); VG=(1-.18*np.clip(r-.45,0,1)**1.6)[:,:,None].astype('f4'); ORD=[k for k in C if k!='end']; BND=[(int(np.ceil(C[k]*FPS-1e-3)),int(np.ceil(C[(ORD+['end'])[i+1]]*FPS-1e-3))-1) for i,k in enumerate(ORD)]
def frame(f):
    g=f
    while not os.path.exists(f'{D}/{g:04d}.png'): g-=1
    if STEP==1: import mb; a,b=next(q for q in BND if q[0]<=f<=q[1]); im=Image.fromarray(mb.mblur(D,g,a,b)[:,:,::-1])
    else: im=Image.open(f'{D}/{g:04d}.png').convert('RGB')
    im=im.resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,60,2)); a=(np.asarray(im,'f4')/255)**.92; l=(a@np.array([.2126,.7152,.0722],'f4'))[...,None]; a=(l+(a-l)*1.20).clip(0,1); a=(a*.76+a*a*(3-2*a)*.24)*VG
    return overlay(Image.fromarray((a.clip(0,1)*255+.5).astype('u1')),f/FPS)
if __name__=='__main__':
    if OUT.endswith('.png'): frame(STEP).save(OUT) if 0 else None
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',B+'audio/mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium' if STEP==1 else 'veryfast','-crf',CRF,'-pix_fmt','yuv420p','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:a','aac','-b:a','224k','-movflags','+faststart','-t',str(NF/FPS),OUT],stdin=subprocess.PIPE)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as ex:
        for i in range(0,NF,48):
            for im in ex.map(frame,range(i,min(NF,i+48))): p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); print('ok',NF,OUT,os.path.getsize(OUT)//1024,'KB')
