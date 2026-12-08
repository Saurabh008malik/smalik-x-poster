import sys, json, os, cv2
sys.path.insert(0,'/home/claude/lamp10/tools')
from autocrop import crop
from PIL import Image
R='/home/claude/lamp10/raw'
def up(src,dst):
    sr=cv2.dnn_superres.DnnSuperResImpl_create(); sr.readModel('/home/claude/models/EDSR_x4.pb'); sr.setModel('edsr',4)
    import numpy as np
    im=cv2.imread(src); H,W=im.shape[:2]; T=256; O=12
    out=np.zeros((H*4,W*4,3),np.uint8)
    for y in range(0,H,T):
        for x in range(0,W,T):
            y0,x0=max(0,y-O),max(0,x-O); y1,x1=min(H,y+T+O),min(W,x+T+O)
            u=sr.upsample(im[y0:y1,x0:x1])
            ty,tx=(y-y0)*4,(x-x0)*4; hh,ww=min(T,H-y)*4,min(T,W-x)*4
            out[y*4:y*4+hh,x*4:x*4+ww]=u[ty:ty+hh,tx:tx+ww]
    h,w=out.shape[:2]; s=2600/min(h,w)
    if s<1: out=cv2.resize(out,(int(w*s),int(h*s)),interpolation=cv2.INTER_AREA)
    cv2.imwrite(dst,out,[cv2.IMWRITE_JPEG_QUALITY,93])
def prep(k,dst,mode='n'):
    d='elijah_shorts' if k[0]=='s' else 'remake_1201'
    src=f'{R}/{d}/img/{k}.jpg'
    if os.path.exists(dst): return dst
    if mode=='e': crop(src,dst)
    elif mode=='s':
        im=Image.open(src).convert('RGB'); w,h=im.size; im.crop((int(.05*w),int(.07*h),int(.47*w),int(.95*h))).save(dst,quality=93)
    elif mode=='r': # right panel of daguerreotype case
        im=Image.open(src).convert('RGB'); w,h=im.size; im.crop((int(.52*w),int(.05*h),int(.97*w),int(.95*h))).save(dst,quality=93)
    elif mode=='u': up(src,dst)
    else: Image.open(src).convert('RGB').save(dst,quality=93)
    return dst
