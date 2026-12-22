# contact sheet of numbered PNG frames: python sheet.py FRAMEDIR OUT.jpg COLUMNS CELL_WIDTH [12,40,96]
import sys,glob,os
from PIL import Image,ImageDraw
d,out,n,w=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); sel=sys.argv[5].split(',') if len(sys.argv)>5 else None
f=sorted(glob.glob(d+'/*.png')); f=[x for x in f if not sel or str(int(os.path.basename(x)[:-4])) in sel]; h=w*16//9; r=(len(f)+n-1)//n; S=Image.new('RGB',(n*w,r*h))
for i,x in enumerate(f): im=Image.open(x).convert('RGB').resize((w,h),Image.LANCZOS); ImageDraw.Draw(im).text((5,4),os.path.basename(x)[:-4],fill=(255,255,0)); S.paste(im,((i%n)*w,(i//n)*h))
S.save(out,quality=90)
