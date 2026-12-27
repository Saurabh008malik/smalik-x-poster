import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
W,H=1280,720
I='/mnt/project-files/india-channel/'
FONT='/home/user/tw/fonts/Baloo2.ttf'
YEL=(255,214,0); RED=(220,30,40)

def font(sz):
    f=ImageFont.truetype(FONT,sz,layout_engine=ImageFont.Layout.RAQM)
    try: f.set_variation_by_name('ExtraBold')
    except Exception as e: print('var',e)
    return f

def place(path,cx,cy,cw,flip,tx=0.70,ty=0.42):
    im=Image.open(path).convert('RGB')
    if flip: im=ImageOps.mirror(im); cx=im.width-cx
    ch=cw*9/16
    l=cx-tx*cw; t=cy-ty*ch
    l=max(0,min(l,im.width-cw)); t=max(0,min(t,im.height-ch))
    im=im.crop((int(l),int(t),int(l+cw),int(t+ch))).resize((W,H),Image.LANCZOS)
    im=ImageEnhance.Color(im).enhance(1.28); im=ImageEnhance.Contrast(im).enhance(1.12)
    im=im.filter(ImageFilter.UnsharpMask(radius=2,percent=70,threshold=2))
    return im

def shade(im):
    m=Image.new('L',(W,H)); px=m.load()
    for x in range(W):
        a=0 if x>820 else int(215*((820-x)/820)**0.8)
        for y in range(H):
            v=a
            dy=abs(y-H/2)/(H/2); dx=abs(x-W/2)/(W/2)
            v=max(v,int(90*max(0,(dx*dx+dy*dy)**0.5-0.75)/0.6*1.0))
            px[x,y]=min(255,v)
    return Image.composite(Image.new('RGB',(W,H),(10,6,2)),im,m)

def fit(d,t,maxw,start):
    s=start
    while s>40:
        f=font(s); b=d.textbbox((0,0),t,font=f,language='hi',stroke_width=10)
        if b[2]-b[0]<=maxw: return f,b
        s-=4
    return f,b

def text(d,x,y,t,f,fill,sw):
    # shadow
    d.text((x+6,y+7),t,font=f,fill=(0,0,0),stroke_width=sw,stroke_fill=(0,0,0),language='hi')
    d.text((x,y),t,font=f,fill=fill,stroke_width=sw,stroke_fill=(0,0,0),language='hi')

def inset(im,path,cx,cy,r,box,shape='circle'):
    src=Image.open(path).convert('RGB')
    if shape=='circle':
        c=src.crop((cx-r,cy-r,cx+r,cy+r)).resize((box,box),Image.LANCZOS)
        bw,bh=box,box
    else:
        rw,rh=r; c=src.crop((cx-rw,cy-rh,cx+rw,cy+rh)); bw=box; bh=int(box*rh/rw); c=c.resize((bw,bh),Image.LANCZOS)
    c=ImageEnhance.Color(c).enhance(1.25); c=ImageEnhance.Contrast(c).enhance(1.1)
    c=c.filter(ImageFilter.UnsharpMask(radius=2,percent=60,threshold=2))
    m=Image.new('L',(bw,bh),0); md=ImageDraw.Draw(m)
    if shape=='circle': md.ellipse((0,0,bw-1,bh-1),fill=255)
    else: md.rounded_rectangle((0,0,bw-1,bh-1),radius=28,fill=255)
    return c,m,bw,bh

def make(cfg,out):
    im=place(*cfg['main'])
    im=shade(im)
    d=ImageDraw.Draw(im)
    x0=44; y=24
    for t in cfg['lines']:
        f,b=fit(d,t,640,150)
        text(d,x0-b[0],y-b[1]+0,t,f,YEL,10)
        y+= (b[3]-b[1])-6
    # band
    f,b=fit(d,cfg['band'],600,54)
    bw=b[2]-b[0]+44; bh=b[3]-b[1]+26; by=y+8
    d.rounded_rectangle((x0-6,by,x0-6+bw,by+bh),radius=14,fill=RED,outline=(255,255,255),width=4)
    d.text((x0-6+22-b[0],by+13-b[1]),cfg['band'],font=f,fill=(255,255,255),language='hi',stroke_width=2,stroke_fill=(120,0,0))
    if cfg.get('inset'):
        p,cx,cy,r,box,shape,ix,iy=cfg['inset']
        iy=by+bh+22
        if shape=='circle': box=min(box,H-18-iy)
        else: box=min(box,int((H-18-iy)*r[0]/r[1]))
        c,m,iw,ih=inset(im,p,cx,cy,r,box,shape)
        ring=Image.new('L',(iw+28,ih+28),0); rd=ImageDraw.Draw(ring)
        if shape=='circle':
            rd.ellipse((0,0,iw+27,ih+27),fill=255)
        else:
            rd.rounded_rectangle((0,0,iw+27,ih+27),radius=40,fill=255)
        # shadow
        sh=ring.filter(ImageFilter.GaussianBlur(10))
        im.paste((0,0,0),(ix-14+8,iy-14+10),sh)
        im.paste(RED,(ix-14,iy-14),ring)
        ring2=Image.new('L',(iw+12,ih+12),0); r2=ImageDraw.Draw(ring2)
        if shape=='circle': r2.ellipse((0,0,iw+11,ih+11),fill=255)
        else: r2.rounded_rectangle((0,0,iw+11,ih+11),radius=32,fill=255)
        im.paste((255,255,255),(ix-6,iy-6),ring2)
        im.paste(c,(ix,iy),m)
    # logo chip bottom-left
    lg=Image.open(I+'laltain-logo-800.png').convert('RGB').resize((96,96),Image.LANCZOS)
    lm=Image.new('L',(96,96),0); ImageDraw.Draw(lm).rounded_rectangle((0,0,95,95),radius=18,fill=255)
    ImageDraw.Draw(im).rounded_rectangle((21,H-123,21+101,H-123+101),radius=20,fill=(255,200,60))
    im.paste(lg,(24,H-120),lm)
    im.save(out,quality=95,subsampling=0)
    print(out)

C={
'ep002':dict(main=(I+'ep1/source/img/19.jpeg',870,330,1400,True,0.70,0.42),
  lines=['छतरी में','छिपा राज़!'],band='माँ की आख़िरी चिट्ठी',
  inset=(I+'ep1/source/img/22.jpeg',800,540,340,224,'circle',156,478)),
'ep003':dict(main=(I+'ep2/img/b30.jpg',900,400,1500,True,0.70,0.42),
  lines=['नया स्कूटर','ठुकरा दिया!'],band='साइकिल का राज़',
  inset=(I+'ep2/img/b28.jpg',1060,525,(830,467),390,'rect',156,484)),
'ep004':dict(main=(I+'ep3/img/b16.jpg',900,460,1500,True,0.68,0.40),
  lines=['बेटे ने','मना कर दिया!'],band='माँ का अधूरा स्वेटर',
  inset=(I+'ep3/img/b35.jpg',1490,700,340,224,'circle',156,478)),
'ep005':dict(main=(I+'ep4/img/b23.jpg',960,300,1400,True,0.70,0.36),
  lines=['काँच का','माँझा!'],band='दादाजी की लाल परी',
  inset=None),
}
for k in (sys.argv[1:] or C):
    make(C[k],f'/home/user/tw/out/{k}.jpg')
