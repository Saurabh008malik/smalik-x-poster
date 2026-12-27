import cv2, sys, time, numpy as np
sr=cv2.dnn_superres.DnnSuperResImpl_create(); sr.readModel('/home/claude/fonts/EDSR_x4.pb'); sr.setModel('edsr',4)
T=320; O=24
for p in sys.argv[1:]:
    t=time.time(); im=cv2.imread(p); h,w=im.shape[:2]
    if min(h,w)>=1100: continue
    out=np.zeros((h*4,w*4,3),np.uint8)
    for y in range(0,h,T):
        for x in range(0,w,T):
            y0,x0=max(0,y-O),max(0,x-O); y1,x1=min(h,y+T+O),min(w,x+T+O)
            u=sr.upsample(im[y0:y1,x0:x1])
            yy,xx=(y-y0)*4,(x-x0)*4; hh,ww=(min(h,y+T)-y)*4,(min(w,x+T)-x)*4
            out[y*4:y*4+hh,x*4:x*4+ww]=u[yy:yy+hh,xx:xx+ww]
    s=2800/max(out.shape[:2]); out=cv2.resize(out,(int(out.shape[1]*s),int(out.shape[0]*s)),interpolation=cv2.INTER_AREA)
    cv2.imwrite(p,out,[cv2.IMWRITE_JPEG_QUALITY,93]); print(p,(w,h),'->',out.shape[1::-1],round(time.time()-t),flush=True)
