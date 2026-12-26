# caption overlay + overview sheet of the preview pictures
from PIL import Image,ImageDraw,ImageFont
import os; H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..',''); F=H+'fonts/Montserrat-Black.ttf'
Y='#ffd21f'; W='#ffffff'; Q='#ff4a3d'
C=dict(G=[('КӨЛЕҢКЕЛЕР',Y),('ЖЫЛДАМ',W)],E=[('ТАУДЫ',W),('ҚАҚ БӨЛДІ',Y)],B=[('ЕНДІ КЕЗЕК',W),('МЕНІКІ',Y)],A=[('МЫҢ',Y),('ҚАРУ',W)],C=[('АЛЫП',W),('БАЛҒА',Y)],D=[('ТОҒЫЗ',Q),('ҰРПАҚ!',W)],F=[('БІР...',W),('ЕКІ...',Y)])
def cap(im,ws,y=.735):
    im=im.convert('RGB'); w,h=im.size; d=ImageDraw.Draw(im); s=int(w*.074)
    while True:
        f=ImageFont.truetype(F,s); L=[d.textlength(t,font=f) for t,_ in ws]; g=s*.28; T=sum(L)+g*(len(ws)-1)
        if T<w*.86: break
        s-=2
    x=(w-T)/2
    for (t,c),l in zip(ws,L): d.text((x,h*y),t,font=f,fill=c,stroke_width=int(s*.13),stroke_fill='#12101a',anchor='lm'); x+=l+g
    return im
ims={k:cap(Image.open(H+f'test/s_{k}.png').resize((1080,1920),Image.LANCZOS),C[k]) for k in C}
os.makedirs(H+'test/out',exist_ok=True)
for i,k in enumerate('GEBACDF'): ims[k].save(H+f'test/out/{i+1}_{k}.jpg',quality=92)
S=Image.new('RGB',(4*540+50,2*960+30),'#0d0b16'); K=list('GEBACDF')
for i,k in enumerate(K[:4]): S.paste(ims[k].resize((540,960),Image.LANCZOS),(10+i*550-0,10))
for i,k in enumerate(K[4:]): S.paste(ims[k].resize((540,960),Image.LANCZOS),(285+i*550,980))
S.save(H+'test/out/sheet.jpg',quality=92)
