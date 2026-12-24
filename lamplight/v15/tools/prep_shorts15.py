import json, sys, os
from PIL import Image, PngImagePlugin, ImageEnhance
PngImagePlugin.MAX_TEXT_CHUNK=100*1024*1024; Image.MAX_IMAGE_PIXELS=None
A='/home/claude/assets'; B='/home/claude/lamp15'
used={x['title'].rsplit('.',1)[0] for x in json.load(open(B+'/image_sources.json'))}
S=json.loads(sys.argv[1])   # {"s3": "john_short_3:gi_000 john13:tj_001% ..."}
for s,ks in S.items():
    sp=json.load(open(f'{B}/shorts/{s}.json')); imgs=[]; isrc=[]
    for tok in ks.split():
        st,k=tok.split(':'); op=k[len(k.rstrip('%^/')):]; k=k.rstrip('%^/')
        src={x['file'][:-4]:x for x in json.load(open(f'{A}/{st}/sources.json'))}; x=src[k]
        assert x['title'].rsplit('.',1)[0] not in used,(s,k,'in long video')
        im=Image.open(f'{A}/{st}/img/{k}.jpg').convert('RGB'); w,h=im.size
        if '%' in op: t=.05 if op.count('%')==1 else .09; im=im.crop((int(t*w),int(t*h),int((1-t)*w),int((1-t)*h)))
        if '/' in op: im=im.crop((int(.04*w),int(.06*h),int(.48*w),int(.94*h)))
        if '^' in op: im=ImageEnhance.Brightness(im).enhance(1.35)
        if im.height>2.2*im.width: im=im.crop((0,0,im.width,int(2.2*im.width)))
        if max(im.size)>3600: im.thumbnail((3600,3600),Image.LANCZOS)
        dst=f'{B}/simg/{s}_{k}.jpg'; im.save(dst,quality=93); print(s,k,im.size,x['title'][5:80]); imgs.append(dst); isrc.append(dict(x,file=f'{s}_{k}.jpg',asset_set=st))
    sp['images']=imgs; sp['image_sources']=isrc; json.dump(sp,open(f'{B}/shorts/{s}.json','w'),indent=1)
