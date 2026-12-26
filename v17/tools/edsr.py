import cv2,sys,time
sr=cv2.dnn_superres.DnnSuperResImpl_create(); sr.readModel('/home/claude/tts/EDSR_x4.pb'); sr.setModel('edsr',4)
for f in sys.argv[1:]:
    t=time.time(); im=cv2.imread('imgt/'+f); h,w=im.shape[:2]
    s=720/max(w,h)
    if s<1: im=cv2.resize(im,(int(w*s),int(h*s)),interpolation=cv2.INTER_AREA)
    out=sr.upsample(im); cv2.imwrite('imgt/'+f,out,[cv2.IMWRITE_JPEG_QUALITY,93]); print(f,out.shape,round(time.time()-t),flush=True)
