import json, sys
from PIL import Image, PngImagePlugin
PngImagePlugin.MAX_TEXT_CHUNK=100*1024*1024; Image.MAX_IMAGE_PIXELS=None
A='/home/claude/assets/acts_shorts'; B='/home/claude/lamp15'
used={x['title'].rsplit('.',1)[0] for x in json.load(open(B+'/image_sources.json'))}
src={x['file'][:-4]:x for x in json.load(open(A+'/sources.json'))}
S={'s1':'bp_001 bp_000 bp_008 bp_003 bp_002','s2':'be_012 be_014 be_025 be_021% be_018%','s3':'bp_010 jp_028% jp_029 bp_004','s4':'lb_031 vv_043 vv_048 vv_046 lb_037'}
for s,ks in S.items():
    sp=json.load(open(f'{B}/shorts/{s}.json')); imgs=[]; isrc=[]
    for tok in ks.split():
        k=tok.rstrip('%'); x=src[k]; assert x['title'].rsplit('.',1)[0] not in used,k
        im=Image.open(f'{A}/img/{k}.jpg').convert('RGB'); w,h=im.size
        t={'be_021':.12,'bp_011':.2}.get(k,.05)
        if '%' in tok: im=im.crop((int(t*w),int(t*h),int((1-t)*w),int((1-t)*h)))
        if max(im.size)>3600: im.thumbnail((3600,3600),Image.LANCZOS)
        if im.height>2.2*im.width: im=im.crop((0,0,im.width,int(2.2*im.width)))
        dst=f'{B}/simg/{s}_{k}.jpg'; im.save(dst,quality=93); print(s,k,im.size,x['title'][:80]); imgs.append(dst); isrc.append(dict(x,file=f'{s}_{k}.jpg',asset_set='acts_shorts'))
    sp['images']=imgs; sp['image_sources']=isrc; json.dump(sp,open(f'{B}/shorts/{s}.json','w'),indent=1)
