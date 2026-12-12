import sys,os,json,numpy as np
from PIL import Image, ImageFilter
Image.MAX_IMAGE_PIXELS=None
def block(prof, thr, gap):
    on=prof>thr; best=(0,0); s=None; last=None
    segs=[]
    i=0;n=len(on)
    while i<n:
        if on[i]:
            j=i
            while j<n and (on[j] or (j+gap<n and on[j:j+gap].any())): j+=1
            segs.append((i,j)); i=j
        else: i+=1
    return max(segs,key=lambda a:a[1]-a[0]) if segs else (0,n)
def box(im):
    sm=im.convert('L'); r=600/max(sm.size); sm=sm.resize((max(1,int(sm.width*r)),max(1,int(sm.height*r))))
    a=np.asarray(sm).astype(np.float32)
    m=np.asarray(Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.BoxBlur(6))).astype(np.float32)
    sq=np.asarray(Image.fromarray(np.clip((a-m)**2,0,255).astype(np.uint8)).filter(ImageFilter.BoxBlur(6))).astype(np.float32)
    mask=sq>6
    rows=mask.mean(1); y0,y1=block(rows,0.35,8)
    cols=mask[y0:y1].mean(0); x0,x1=block(cols,0.35,8)
    rows=mask[:,x0:x1].mean(1); y0,y1=block(rows,0.35,8)
    W,H=im.size; f=1/r
    return int(x0*f),int(y0*f),int(x1*f),int(y1*f)
if __name__=='__main__':
    out=sys.argv[1]; os.makedirs(out,exist_ok=True)
    for p in sys.argv[2:]:
        im=Image.open(p).convert('RGB'); b=box(im)
        W,H=im.size
        if (b[2]-b[0])*(b[3]-b[1]) < 0.97*W*H and (b[2]-b[0])>W*0.15 and (b[3]-b[1])>H*0.15:
            im=im.crop(b)
        w,h=im.size; im=im.crop((int(w*.03),int(h*.03),int(w*.97),int(h*.97)))
        im.save(os.path.join(out,os.path.basename(p)),quality=92)
        print(os.path.basename(p),W,H,'->',im.size,flush=True)
