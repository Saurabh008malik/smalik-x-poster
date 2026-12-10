import json, os, sys
from PIL import Image, PngImagePlugin
PngImagePlugin.MAX_TEXT_CHUNK=100*1024*1024; Image.MAX_IMAGE_PIXELS=None
R='/home/claude/smalik-x-poster'; RAW='/home/claude/lamp11/raw/remake_1210'; O='/home/claude/lamp11/simg'
src={s['file'][:-4]:s for s in json.load(open(RAW+'/sources.json'))}
def used_titles(paths):
    t=set()
    for p in paths:
        for s in json.load(open(p)): t.add(s.get('title'))
    return t
PLAN={
 'sleepy-39':('sleepy/video08/shorts/s2.json',['sleepy/video08/image_sources.json'],'md_001 md_000 md_002 md_003'),
 'sleepy-41':('sleepy/video08/shorts/s4.json',['sleepy/video08/image_sources.json'],'cr_021 jm_030 cr_020 dn_016 jm_028 cr_022'),
 'lamplight-41':('lamplight/v7/shorts/s1.json',['lamplight/v7/sources.json'],'as_043 as_033 as_038 as_039 as_040 as_042 sf_045:S sf_053:S'),
}
for sid,(spec,srcs,ks) in PLAN.items():
    d=json.load(open(f'{R}/{spec}')); bad=used_titles([f'{R}/{p}' for p in srcs])
    for old in d.get('image_sources',[]): bad.add(old.get('title'))
    imgs=[]; meta=[]
    for kk in ks.split():
        k,_,m=kk.partition(':'); s=src[k]
        if s['title'] in bad: print(sid,'skip used',k); continue
        im=Image.open(f'{RAW}/img/{k}.jpg').convert('RGB'); w,h=im.size
        if m=='S': im=im.crop((int(.04*w),int(.08*h),int(.49*w),int(.92*h)))
        if s['title'].startswith('File:Le "collier'): pass
        out=f'{O}/{sid}_{k}.jpg'; im.save(out,quality=93); imgs.append(out); meta.append(dict(s,file=os.path.basename(out),asset_set='remake_1210'))
        print(sid,k,im.size)
    d['images']=imgs; d['image_sources']=meta
    json.dump(d,open(f'/home/claude/lamp11/remake_specs/{sid}.json','w'),indent=1,ensure_ascii=False)
