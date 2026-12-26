import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
Image.MAX_IMAGE_PIXELS=None
G='/home/claude/fonts/Gloock-Regular.ttf'; C='/home/claude/fonts/CrimsonPro.ttf'
W,H=1280,720
def cover(p,fy=0.5,fx=0.5):
    im=Image.open(p); im.draft('RGB',(3000,3000)); im=im.convert('RGB'); m=int(im.width*0.065); im=im.crop((m,int(im.height*0.05),im.width-m,int(im.height*0.95)))
    r=max(W/im.width,H/im.height); im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    l=int((im.width-W)*fx); t=int((im.height-H)*fy); return im.crop((l,t,l+W,t+H))
def grade(im,cool=True):
    im=ImageEnhance.Contrast(im).enhance(1.12)
    a=np.asarray(im).astype(np.float32)
    if cool: a=a*np.array([0.9,0.98,1.06])
    yy=np.linspace(0,1,H)[:,None,None]
    a=a*(1-0.72*np.clip((yy-0.52)/0.48,0,1)**1.4)   # dark band at bottom for the name
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def text(im,s,font,size,y,fill,track=0,shadow=True):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(font,size)
    if track:
        ws=[d.textlength(ch,font=f) for ch in s]; tw=sum(ws)+track*(len(s)-1); x=(W-tw)/2
        for ch,w in zip(s,ws):
            if shadow: d.text((x+3,y+4),ch,font=f,fill=(0,0,0))
            d.text((x,y),ch,font=f,fill=fill); x+=w+track
    else:
        tw=d.textlength(s,font=f); x=(W-tw)/2
        if shadow:
            sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).text((x+4,y+5),s,font=f,fill=(0,0,0,220)); sh=sh.filter(ImageFilter.GaussianBlur(5)); im.paste(sh,(0,0),sh)
            d=ImageDraw.Draw(im)
        d.text((x,y),s,font=f,fill=fill)
def chip(im):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(C,26); s='THE SLEEPY BIOGRAPHER'
    tw=d.textlength(s,font=f); d.rounded_rectangle((30,26,30+tw+36,72),12,fill=(10,18,28)); d.text((48,32),s,font=f,fill=(214,230,244))
def A(src,out):
    im=grade(cover(src,0.55,0.5)); chip(im)
    text(im,'SHACKLETON',G,150,500,(240,246,252),track=6)
    text(im,'THE LONG WAY HOME',C,44,452,(232,196,128),track=4)
    im.save(out,quality=92)
def B(src,out):
    im=grade(cover(src,0.82,0.5)); chip(im)
    text(im,'TRAPPED IN THE ICE',G,104,520,(240,246,252))
    text(im,'SHACKLETON  ·  1915',C,40,470,(232,196,128),track=3)
    im.save(out,quality=92)
if __name__=='__main__':
    import sys
    A('raw/shk1/img/k1e_000.jpg','thumbnail.jpg'); B('raw/shk1/img/k1h_024.jpg','thumbnail_b.jpg'); print('ok')
