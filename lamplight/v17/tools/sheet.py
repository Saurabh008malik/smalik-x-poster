import sys, json, os
from PIL import Image, ImageDraw, ImageFont
def sheet(paths, out, cols=6, tw=320, th=240):
    rows=(len(paths)+cols-1)//cols
    S=Image.new('RGB',(cols*tw,rows*(th+22)),(30,30,30)); d=ImageDraw.Draw(S)
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
    for i,p in enumerate(paths):
        try:
            im=Image.open(p); im.draft('RGB',(tw*2,th*2)); im=im.convert('RGB'); im.thumbnail((tw-6,th-6))
            x=(i%cols)*tw; y=(i//cols)*(th+22)
            S.paste(im,(x+(tw-im.width)//2,y+(th-im.height)//2)); d.text((x+4,y+th+2),os.path.basename(p)[:30],font=f,fill=(255,255,0))
        except Exception as e: print('ERR',p,e)
    S.save(out,quality=80)
if __name__=='__main__':
    out=sys.argv[1]; sheet(sys.argv[2:],out)
