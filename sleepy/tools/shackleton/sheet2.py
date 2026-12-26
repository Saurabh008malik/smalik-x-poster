import sys,os
from PIL import Image,ImageDraw,ImageFont
out=sys.argv[1]; files=sys.argv[2:]
cols=8; tw,th=240,180
rows=(len(files)+cols-1)//cols
S=Image.new('RGB',(cols*tw,rows*th),(30,30,30)); d=ImageDraw.Draw(S)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15)
for i,p in enumerate(files):
    try:
        im=Image.open(p); im.draft('RGB',(tw*2,th*2)); im=im.convert('RGB'); im.thumbnail((tw-4,th-22))
    except Exception: continue
    x,y=(i%cols)*tw,(i//cols)*th; S.paste(im,(x+2,y+2)); d.text((x+3,y+th-19),os.path.basename(p)[:-4],font=f,fill=(255,255,0))
S.save(out,quality=75)
