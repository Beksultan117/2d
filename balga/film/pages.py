# pages of the weapon book: paper with drawings, and the big words as separate see-through layers
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import os,math,random; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..',''); F=lambda s:ImageFont.truetype(D+'fonts/Montserrat-Black.ttf',s); W,H=1100,1560; INK=(58,34,20)
def paper(seed):
    R=random.Random(seed); n=Image.effect_noise((W//6,H//6),60).resize((W,H),3).filter(ImageFilter.GaussianBlur(5)); im=Image.composite(Image.new('RGB',(W,H),'#e9d3a2'),Image.new('RGB',(W,H),'#d3b47a'),n); v=Image.new('L',(W,H),0); ImageDraw.Draw(v).rounded_rectangle([50,50,W-50,H-50],60,fill=255); return Image.composite(im,Image.new('RGB',(W,H),'#b98f55'),v.filter(ImageFilter.GaussianBlur(45)))
def frame(d):
    d.rectangle([64,64,W-64,H-64],outline=INK,width=7); d.rectangle([84,84,W-84,H-84],outline=INK,width=3)
    for x,y in((64,64),(W-64,64),(64,H-64),(W-64,H-64)): d.regular_polygon((x,y,34),4,45,fill='#9a2f1e',outline=INK)
def lines(d,y,n,seed):
    R=random.Random(seed)
    for i in range(n):
        x=150
        while x<W-200: w=R.randint(40,150); d.rounded_rectangle([x,y+i*44,min(x+w,W-150),y+i*44+13],6,fill=(110,78,48)); x+=w+24
def ham(d,cx,cy,s,a=0,f=(150,84,44),g=None):
    def P(x,y): c,k=math.cos(a),math.sin(a); return (cx+(x*c-y*k)*s,cy+(x*k+y*c)*s)
    d.polygon([P(-16,-20),P(16,-20),P(16,430),P(-16,430)],fill=(96,62,36),outline=INK,width=6)
    for i in range(9): d.line([P(-18,240+i*20),P(18,232+i*20)],fill=INK,width=5)
    d.polygon([P(-190,-120),P(190,-120),P(200,90),P(-200,90)],fill=f,outline=INK,width=9); [d.polygon([P(x-22,-134),P(x+22,-134),P(x+22,104),P(x-22,104)],fill=(120,60,30),outline=INK,width=6) for x in(-130,130)]; d.polygon([P(0,-66),P(46,-14),P(0,38),P(-46,-14)],fill=g or (238,140,50),outline=INK,width=5)
def ctr(d,y,t,s,c): f=F(s); d.text((W/2-d.textlength(t,font=f)/2,y),t,font=f,fill=c)
def word(fn,L,c,y0,s,st='#fff0c0'):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i,t in enumerate(L): f=F(s); x=W/2-d.textlength(t,font=f)/2; d.text((x,y0+i*s*1.08),t,font=f,fill=c,stroke_width=9,stroke_fill=INK)
    im.save(D+'tex/'+fn)
def make():
    im=paper(1); d=ImageDraw.Draw(im); frame(d); ctr(d,130,'АЛЫП БАЛҒА',112,INK); ham(d,W/2,480,1.0,.16); lines(d,960,3,1); ctr(d,1420,'1',56,INK); im.save(D+'tex/p1.png')
    im=paper(2); d=ImageDraw.Draw(im); frame(d); ctr(d,130,'СОҢҒЫ БЕТ',104,INK)
    for i in range(3): a=math.radians(205+i*65); x,y=W/2+300*math.cos(a),700+300*math.sin(a); d.line([(W/2,700),(x,y)],fill=(150,110,70),width=8)
    d.arc([W/2-300,400,W/2+300,1000],180,360,fill=(154,47,30),width=20); ham(d,W/2,520,.72,0); [ctr2(d,W/2+390*math.cos(math.radians(a)),705+390*math.sin(math.radians(a)),t) for a,t in((192,'1'),(230,'2'),(-14,'3'))]; ctr(d,1420,'999',56,INK); im.save(D+'tex/p2.png')
    im=paper(3); d=ImageDraw.Draw(im); frame(d); lines(d,170,9,5); ham(d,W/2,760,.6,-.5); lines(d,1130,6,6); im.save(D+'tex/p3.png')
    word('w1.png',['«ТЫМ','БАЯУ»'],'#c0301c',1095,168); word('w2a.png',['БАЛҒАШЫ'],'#e8780c',935,158); word('w2b.png',['БАЯУ','ЕМЕС'],'#e8780c',1090,150)
def ctr2(d,x,y,t): f=F(96); d.text((x-d.textlength(t,font=f)/2,y-60),t,font=f,fill='#9a2f1e')
if __name__=='__main__': make(); ims=[Image.open(D+'tex/'+n).convert('RGB') for n in('p1.png','p2.png','p3.png')]; S=Image.new('RGB',(1200,560)); [S.paste(i.resize((390,553)),(k*400,0)) for k,i in enumerate(ims)]; S.save(D+'test/pages.jpg')
