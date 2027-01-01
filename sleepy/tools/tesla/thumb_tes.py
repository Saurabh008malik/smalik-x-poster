import numpy as np, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
W,H=1280,720; FD='/home/claude/fonts/'
def F(n,s): return ImageFont.truetype(FD+n,s)
def find(f): return glob.glob('/home/claude/tes/raw/*/img/'+f)[0]
def tint(im, dark=(14,8,34), light=(236,232,255), gamma=1.0):
    g=np.asarray(ImageOps.grayscale(im)).astype(np.float32)/255.0
    g=np.clip((g-0.04)/0.92,0,1)**gamma
    d=np.array(dark,np.float32); l=np.array(light,np.float32)
    return Image.fromarray((d+(l-d)*g[...,None]).astype(np.uint8))
def shadow_text(im,xy,s,f,fill,blur=10,off=0,glow=(120,110,255)):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).text(xy,s,font=f,fill=glow+(200,))
    sh=sh.filter(ImageFilter.GaussianBlur(blur)); im.paste(sh,(0,0),sh)
    ImageDraw.Draw(im).text(xy,s,font=f,fill=fill)
def vign(im,strength=0.55):
    a=np.asarray(im).astype(np.float32); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    d=np.sqrt(((xx-W/2)/(W/2))**2+((yy-H*0.42)/(H/2))**2); a*=np.clip(1.15-strength*d**2,0.25,1)[...,None]
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def A(out):
    im=Image.open(find('t1c_005.jpg')).convert('RGB')
    # close-up crop on face
    w,h=im.size; cw=int(w*0.96); ch=int(cw*H/W); l=int(w*0.035); t=int(h*0.13)
    im=im.filter(ImageFilter.MedianFilter(5))
    im=im.crop((l,t,l+cw,t+ch)).resize((W,H),Image.LANCZOS)
    import cv2
    g=np.asarray(ImageOps.grayscale(im)); m=np.zeros_like(g); sub=g[180:360,420:700]; ys,xs=np.where(sub>sub.mean()+45)
    if len(ys): m[180+ys,420+xs]=255
    m=cv2.dilate(m,np.ones((9,9),np.uint8)); a=cv2.inpaint(np.asarray(im),m,7,cv2.INPAINT_TELEA); im=Image.fromarray(a)
    im=ImageEnhance.Contrast(im).enhance(1.15); im=tint(im,gamma=0.95); im=vign(im)
    # bottom band gradient
    a=np.asarray(im).astype(np.float32); ramp=np.clip((np.arange(H)-380)/260,0,1)[:,None,None]
    a=a*(1-0.85*ramp)+np.array([10,6,28],np.float32)*0.85*ramp; im=Image.fromarray(a.astype(np.uint8))
    d=ImageDraw.Draw(im)
    f=F('CormorantGaramond-SemiBold.ttf',150); s='NIKOLA TESLA'; tw=d.textlength(s,font=f)
    shadow_text(im,((W-tw)/2,520),s,f,(244,242,255),blur=14)
    f2=F('CrimsonPro-Italic.ttf',40); s2='twelve places, one calm night'; tw2=d.textlength(s2,font=f2)
    d.text(((W-tw2)/2,470),s2,font=f2,fill=(196,206,255))
    d.text((34,26),'THE SLEEPY BIOGRAPHER',font=F('CrimsonPro.ttf',26),fill=(200,200,240))
    im.save(out,quality=92)
def Bv(out):
    im=Image.open(find('2c_005.jpg')).convert('RGB')
    w,h=im.size; cw=w; ch=int(cw*H/W); t=max(0,int((h-ch)*0.25))
    im=im.crop((0,t,cw,t+ch)).resize((W,H),Image.LANCZOS)
    im=ImageEnhance.Contrast(im).enhance(1.25); im=tint(im,dark=(10,6,30),light=(226,222,255),gamma=1.1); im=vign(im,0.6)
    d=ImageDraw.Draw(im)
    f=F('CormorantGaramond-SemiBold.ttf',128); s='TESLA'; tw=d.textlength(s,font=f)
    shadow_text(im,(60,60),s,f,(244,242,255),blur=14)
    shadow_text(im,(66,206),'the tower by the sea',F('CrimsonPro-Italic.ttf',54),(230,234,255),blur=8,glow=(10,6,30))
    d.text((34,H-52),'THE SLEEPY BIOGRAPHER',font=F('CrimsonPro.ttf',26),fill=(200,200,240))
    im.save(out,quality=92)
A('/home/claude/tes/thumbnail.jpg'); Bv('/home/claude/tes/thumbnail_b.jpg'); print('ok')
