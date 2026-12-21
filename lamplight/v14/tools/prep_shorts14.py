import json, sys
sys.path.insert(0,'/home/claude/lamp14/tools')
from autocrop import crop
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
A='/home/claude/assets'; B='/home/claude/lamp14'
used=set(x['title'] for x in json.load(open(B+'/image_sources.json')))
S={'s1':['jac_shorts:jt_000','jac_shorts:jt_004','jac_shorts:jt_008','jac_shorts:jd_019',],
   's2':['jac_shorts:jr_027','jac_shorts:jr_030','jac_shorts:re_034','jac_shorts:re_036','jac_shorts:jr_026'],
   's3':['jac_shorts:ja_052','jac_shorts:ja_054','jac_shorts:ja_055','jac_shorts:ja_058','jac_shorts:ja_059'],
   's4':['jac_shorts:me_071','jac_shorts:me_066','jac_shorts:me_067','jac_shorts:ve_061']}
ENG=('ja_','re_','me_','jd_','jr_026','ve_061')
srcs={}
for d in ('jac_shorts','psalms3'):
    for x in json.load(open(f'{A}/{d}/sources.json')): srcs[f'{d}:{x["file"][:-4]}']=(d,x)
for s,ks in S.items():
    sp=json.load(open(f'{B}/shorts/{s}.json')); imgs=[]; isrc=[]
    for k in ks:
        d,x=srcs[k]; assert x['title'] not in used,k
        base=x['file'][:-4]; src=f'{A}/{d}/img/{x["file"]}'; dst=f'{B}/simg/{s}_{base}.jpg'
        if base in ('re_034','ja_052','ja_059','me_066'):
            im=Image.open(src).convert('RGB'); w,h=im.size; im=im.crop((int(.04*w),int(.04*h),int(.96*w),int(.96*h)))
        elif base.startswith(ENG):
            crop(src,dst); im=Image.open(dst).convert('RGB')
            from PIL import ImageEnhance
            im=ImageEnhance.Contrast(im).enhance(0.85)
        else: im=Image.open(src).convert('RGB')
        if max(im.size)>4000: im.thumbnail((4000,4000))
        if im.height>2.2*im.width: im=im.crop((0,0,im.width,int(2.2*im.width)))
        im.save(dst,quality=93); print(s,base,im.size)
        imgs.append(dst); isrc.append(dict(x,file=f'{s}_{base}.jpg',asset_set=d))
    sp['images']=imgs; sp['image_sources']=isrc; json.dump(sp,open(f'{B}/shorts/{s}.json','w'),indent=1)
