# textures and the static font: python tex.py
import os,math,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..',''); T=B+'tex/'; os.makedirs(T,exist_ok=True)
for n,w in(('Black',900),('Medium',500)):
    f=TTFont(B+'fonts/Rubik.ttf'); instancer.instantiateVariableFont(f,{'wght':w},inplace=True); f.save(T+f'Rubik-{n}.ttf')
F=lambda s,w='Medium': ImageFont.truetype(T+f'Rubik-{w}.ttf',s)
r=random.Random(3)
# bricks
W=1024; im=Image.new('RGB',(W,W),'#2a1c2c'); bp=Image.new('L',(W,W),40); d=ImageDraw.Draw(im); e=ImageDraw.Draw(bp)
for j in range(16):
    for i in range(-1,8):
        x=i*146+(73 if j%2 else 0); k=r.uniform(.8,1.15); c=tuple(int(v*k) for v in(112,58,66)); 
        for q in(x,): d.rounded_rectangle((q+4,j*64+4,q+142,j*64+60),7,fill=c); e.rounded_rectangle((q+4,j*64+4,q+142,j*64+60),7,fill=int(200*k))
im.filter(ImageFilter.GaussianBlur(1)).save(T+'brick.png'); bp.filter(ImageFilter.GaussianBlur(3)).save(T+'brick_b.png')
# chat wallpaper with doodles
def wall(fn,c0,c1,ln,a=1.):
    W=1024; im=Image.new('RGB',(W,W),c0); d=ImageDraw.Draw(im)
    for j in range(6):
        for i in range(6):
            cx=i*170+85+(40 if j%2 else -40)+r.uniform(-10,10); cy=j*170+85; k=(i*5+j*3)%6; s=44; w=9
            for ox in(-W,0,W):
                x,y=cx+ox,cy
                if k==0: d.line([(x-s,y-6),(x+s,y-s),(x+10,y+s),(x-6,y+8),(x-s,y-6)],fill=ln,width=w,joint='curve'); d.line([(x-6,y+8),(x+s,y-s)],fill=ln,width=w)
                if k==1: d.ellipse((x-s,y-s,x+s,y+s),outline=ln,width=w); d.arc((x-22,y-16,x+22,y+24),20,160,fill=ln,width=w); d.ellipse((x-20,y-18,x-10,y-6),fill=ln); d.ellipse((x+10,y-18,x+20,y-6),fill=ln)
                if k==2: d.line([(x+s*math.sin(q*.8*math.pi),y-s*math.cos(q*.8*math.pi)) for q in range(6)],fill=ln,width=w,joint='curve')
                if k==3: d.rounded_rectangle((x-s,y-32,x+s,y+26),18,outline=ln,width=w); d.line([(x-20,y+26),(x-30,y+46),(x,y+26)],fill=ln,width=w)
                if k==4: d.line([(x+3*(16*math.sin(q/12*math.pi)**3)*.9,y-3*(13*math.cos(q/12*math.pi)-5*math.cos(q/6*math.pi)-2*math.cos(q/4*math.pi)-math.cos(q/3*math.pi))*.9) for q in range(25)],fill=ln,width=w,joint='curve')
                if k==5: d.ellipse((x-30,y+10,x-4,y+36),fill=ln); d.line([(x-8,y+22),(x-8,y-36),(x+28,y-46)],fill=ln,width=w)
    im.save(T+fn)
wall('wall.png','#3fa3cc','#3fa3cc','#5db8dc'); wall('wallp.png','#5b3aa8','#5b3aa8','#6b49bd')
# phone screens: 460x950
def emo(d,x,y,s,k):
    d.ellipse((x,y,x+s,y+s),fill='#ffcb2e')
    if k=='smile': d.arc((x+s*.25,y+s*.3,x+s*.75,y+s*.75),20,160,fill='#5a2c08',width=max(3,s//14)); [d.ellipse((x+s*a,y+s*.30,x+s*a+s*.11,y+s*.46),fill='#5a2c08') for a in(.28,.61)]
    if k=='lol': d.chord((x+s*.2,y+s*.3,x+s*.8,y+s*.88),0,180,fill='#5a1208'); [d.arc((x+s*a,y+s*.26,x+s*a+s*.24,y+s*.5),190,350,fill='#5a2c08',width=max(3,s//14)) for a in(.18,.58)]; [d.ellipse((x+s*a,y+s*.42,x+s*a+s*.2,y+s*.70),fill='#6cc7ff') for a in(-.02,.82)]
def scr(fn,name,col,msgs,fs=33):
    S=2; W,H=460*S,950*S; im=Image.open(T+'wall.png').resize((W,W)); bg=Image.new('RGB',(W,H)); bg.paste(im,(0,0)); bg.paste(im,(0,W)); bg.paste(im,(0,2*W)); d=ImageDraw.Draw(bg); d.rectangle((0,0,W,118*S),fill='#3f86c6'); d.ellipse((22*S,46*S,82*S,106*S),fill=col); f=F(34*S,'Black'); d.text((52*S,76*S),name[0],font=f,fill='white',anchor='mm'); d.text((98*S,60*S),name,font=F(30*S,'Black'),fill='white',anchor='lm'); d.text((98*S,92*S),'желіде',font=F(20*S),fill='#d4eaff',anchor='lm'); y=140*S
    for me,tx in msgs:
        f=F(fs*S,'Black' if fs>40 else 'Medium')
        if tx.startswith(':'):
            s=96*S; w=s+40*S; h=s+30*S; x=W-w-16*S if me else 16*S; d.rounded_rectangle((x,y,x+w,y+h),26*S,fill='#d9f7c0' if me else 'white'); emo(d,x+20*S,y+15*S,s,tx[1:])
        else:
            L=tx.split('\n'); w=max(d.textlength(l,font=f) for l in L)+44*S; h=len(L)*int(fs*1.27)*S+30*S; x=W-w-16*S if me else 16*S; d.rounded_rectangle((x,y,x+w,y+h),26*S,fill='#d9f7c0' if me else 'white')
            for i,l in enumerate(L): d.text((x+22*S,y+14*S+i*int(fs*1.27)*S),l,font=f,fill='#1a2430')
        y+=h+16*S
    d.rectangle((0,H-84*S,W,H),fill='white'); d.text((30*S,H-42*S),'Хабарлама',font=F(28*S),fill='#9aa7b3',anchor='lm'); d.polygon([(W-70*S,H-66*S),(W-22*S,H-42*S),(W-70*S,H-18*S),(W-60*S,H-42*S)],fill='#3f9be0'); bg.save(T+fn)
scr('joke.png','Досым','#7a3ff0',[(0,'Қалайсың, братан!'),(0,'Талғат —\nбалғат!'),(0,':lol'),(0,':lol')])
scr('aunt.png','Тәтем','#d8326b',[(0,'Ағаң\nбольницада'),(0,'Соған\nтамағын\nапарып\nберші')],58)
# window: night city / day
def win(fn,c0,c1,night):
    W,H=512,512; im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im); a=[int(c0[i:i+2],16) for i in(1,3,5)]; b=[int(c1[i:i+2],16) for i in(1,3,5)]
    for y in range(H): d.line((0,y,W,y),fill=tuple(int(p+(q-p)*y/H) for p,q in zip(a,b)))
    if night:
        d.ellipse((350,60,430,140),fill='#fff3c8')
        for _ in range(50): x,y=r.randrange(W),r.randrange(260); d.ellipse((x,y,x+3,y+3),fill='white')
    else: [d.ellipse((x+i*34,y-(i%2)*16,x+i*34+70,y+50),fill='white') for x,y in((40,90),(290,170)) for i in range(4)]
    x=0
    while x<W:
        w=r.randrange(50,95); h=r.randrange(110,250); d.rectangle((x,H-h,x+w,H),fill='#1b2350' if night else '#8fb7cf')
        for yy in range(H-h+14,H,28):
            for xx in range(x+8,x+w-12,22):
                if r.random()<.55: d.rectangle((xx,yy,xx+10,yy+14),fill='#ffd36b' if night else '#d8ecf6')
        x+=w+4
    im.save(T+fn)
win('night.png','#0b1440','#3b3f86',1); win('day.png','#6fbdf0','#d8f0fb',0)
