import json, sys
from PIL import Image, PngImagePlugin, ImageEnhance
PngImagePlugin.MAX_TEXT_CHUNK=100*1024*1024; Image.MAX_IMAGE_PIXELS=None
A='/home/claude/assets'; B='/home/claude/lamp17'
used={x['title'].rsplit('.',1)[0] for x in json.load(open(B+'/image_sources.json'))}
S=json.loads(sys.argv[1])   # {"s3": "sam_short_3b:e_001 sam18:ta_001@0,0,.5,1 ..."}
for s,ks in S.items():
    sp=json.load(open(f'{B}/shorts/{s}.json')); imgs=[]; isrc=[]
    for i,tok in enumerate(ks.split()):
        st,k=tok.split(':'); box=None
        if '@' in k: k,b=k.split('@'); box=[float(v) for v in b.split(',')]
        x={y['file'][:-4]:y for y in json.load(open(f'{A}/{st}/sources.json'))}[k]
        assert x['title'].rsplit('.',1)[0] not in used,(s,k,'in long video')
        im=Image.open(f'{A}/{st}/img/{k}.jpg').convert('RGB'); w,h=im.size
        if box: im=im.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h)))
        if im.height>2.2*im.width: im=im.crop((0,0,im.width,int(2.2*im.width)))
        if max(im.size)>3000: im.thumbnail((3000,3000),Image.LANCZOS)
        if min(im.size)<1100:
            r=1100/min(im.size); im=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
        dst=f'{B}/simg/{s}_{i}_{k}.jpg'; im.save(dst,quality=93); print(s,k,im.size,x['title'][5:70]); imgs.append(dst); isrc.append(dict(x,file=f'{s}_{i}_{k}.jpg',asset_set=st))
    sp['images']=imgs; sp['image_sources']=isrc; json.dump(sp,open(f'{B}/shorts/{s}.json','w'),indent=1)
