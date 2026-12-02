import sys,json,os
from PIL import Image,ImageDraw,ImageFont
files=sys.argv[2:]; out=sys.argv[1]
cols=6; tw,th=300,220
rows=(len(files)+cols-1)//cols
S=Image.new('RGB',(cols*tw,rows*th),(30,30,30)); d=ImageDraw.Draw(S)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,p in enumerate(files):
    try:
        im=Image.open(p); im.draft('RGB',(tw*2,th*2)); im=im.convert('RGB'); im.thumbnail((tw-6,th-26))
    except Exception as e: continue
    x,y=(i%cols)*tw,(i//cols)*th; S.paste(im,(x+3,y+3)); d.text((x+4,y+th-20),os.path.basename(p)[:36],font=f,fill=(255,255,0))
S.save(out,quality=80)
