import numpy as np
from PIL import Image
def crop_plate(im):
    """Crop a book-page plate to the photograph: rows/cols where enough pixels are not page-white."""
    g=np.asarray(im.convert('L')).astype(np.float32)
    h,w=g.shape
    def span(frac):
        idx=np.where(frac>0.06)[0]
        if len(idx)==0: return None
        # largest contiguous run
        runs=[];s=idx[0];p=idx[0]
        for i in idx[1:]:
            if i>p+3: runs.append((s,p)); s=i
            p=i
        runs.append((s,p)); return max(runs,key=lambda r:r[1]-r[0])
    b=np.concatenate([g[:max(3,h//40)].ravel(),g[-max(3,h//40):].ravel(),g[:,:max(3,w//40)].ravel(),g[:,-max(3,w//40):].ravel()])
    paper=np.median(b)
    if paper<180 or b.std()>18: return im      # no page margin: leave alone
    dark=np.abs(g-paper)>12
    r=span(dark.mean(1)); 
    if r is None: return im
    sub=dark[r[0]:r[1]+1]
    c=span(sub.mean(0))
    if c is None: return im
    y0,y1=r; x0,x1=c
    if (y1-y0)<h*0.3 or (x1-x0)<w*0.3: return im
    m=6
    return im.crop((x0+m,y0+m,x1-m,y1-m))
if __name__=='__main__':
    import sys
    for p in sys.argv[1:]:
        im=Image.open(p).convert('RGB'); c=crop_plate(im); print(p,im.size,'->',c.size)
