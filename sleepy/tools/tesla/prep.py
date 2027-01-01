import json,os,glob,sys,cv2
from PIL import Image, PngImagePlugin, ImageOps
PngImagePlugin.MAX_TEXT_CHUNK=100*1024*1024; Image.MAX_IMAGE_PIXELS=None
B='/home/claude/tes'; os.chdir(B)
C=json.load(open(B+'/chmap.json'))
src={}
for sj in glob.glob('raw/*/sources.json'):
    st=sj.split('/')[1]
    for x in json.load(open(sj)): x['asset_set']=st; src[x['file']]=x
sr=cv2.dnn_superres.DnnSuperResImpl_create(); sr.readModel('/home/claude/tts/FSRCNN_x2.pb'); sr.setModel('fsrcnn',2)
os.makedirs('imgt',exist_ok=True); out={}; used=[]
for n,l in C.items():
    l=[f if f.endswith('.jpg') else f+'.jpg' for f in l]; assert len(set(l))==len(l),(n,[f for f in l if l.count(f)>1])
    for f in l: assert f in src,(n,f)
    out[n]=l
for f in sorted({f for v in out.values() for f in v}):
    x=src[f]; dst='imgt/'+f
    if not os.path.exists(dst):
        im=Image.open(f"raw/{x['asset_set']}/img/{f}"); im=ImageOps.exif_transpose(im).convert('RGB')
        if f.startswith('8d_') or f=='8f_011.jpg':
            W0,H0=im.size; im=im.crop((int(W0*0.10),int(H0*0.14),int(W0*0.485),int(H0*0.86))); x['note']='left half of a stereo card'
        if min(im.size)<1500:
            a=cv2.cvtColor(__import__('numpy').asarray(im),cv2.COLOR_RGB2BGR); a=sr.upsample(a)
            im=Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB)); x['upscaled']='FSRCNN x2'
        im.thumbnail((3200,3200),Image.LANCZOS); im.save(dst,quality=92)
    w,h=Image.open(dst).size; x['w2'],x['h2']=w,h; used.append(x)
json.dump(out,open('ch_imgs.json','w'),indent=1); json.dump(used,open('image_sources.json','w'),indent=1)
print({n:len(v) for n,v in out.items()}, len(used))
