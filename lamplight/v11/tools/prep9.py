import json, os, sys
sys.path.insert(0,'/home/claude/lamp11/tools')
from autocrop import crop
from PIL import Image, PngImagePlugin
PngImagePlugin.MAX_TEXT_CHUNK = 100*1024*1024
Image.MAX_IMAGE_PIXELS = None
B='/home/claude/lamp11'
src={}
for d in ('psalms1','psalms2','psalms3','psalms4'):
    for s in json.load(open(f'{B}/raw/{d}/sources.json')): src[s['file'][:-4]]=(d,s)
MODE={}
for k in 'bp_009 pm_005 pm_006 pm_007 jb_016 jb_019 td_021 ut_000 bj_023 bj_025 bj_024'.split(): MODE[k]='F'
for k in 'dd_025 dd_022 cj_038'.split(): MODE[k]='E'
for k in [x for x in src if x[:3] in ('ms_','jh_','dr_','dj_')]: MODE[k]='P'
for k in 'ut_001 ut_002 ut_003 vp_045 vp_047 ai_002 ai_003 ai_004'.split(): MODE[k]='U'
MODE['cl_069']='H'; MODE['bp_008']='P'
C={
1:"ut_000 pm_005 bp_009 bp_008 jh_058 hd_013 jb_016 bj_025 td_021 ht_005 ht_001 ht_003 wr_065 ms_032 dj_021 ms_034 tc_060 ut_002 pm_006 il_062",
2:"ag_067 cf_009 ak_018 jf_032 ms_041 cj_042 ms_036 gb_050 ms_039 dr_012 jm_071 cf_012 ai_003 hc_000 bj_023 ut_001 ak_019 pm_007 jf_036 il_062",
3:"ms_040 ms_022 ms_023 ms_024 ms_025 ms_027 ms_033 jh_054 am_025 am_026 am_027 jf_033 cj_039 cj_041 jf_034 am_029 dj_021 ms_036 cj_038 ut_002",
4:"cf_007 vg_014 cf_008 ak_021 ai_002 cf_005 ms_029 ms_030 ms_028 ab_056 fc_017 tc_058 fc_020 ak_020 cf_010 td_021 hd_012 ag_067 cf_012 ak_019 lh_036",
5:"jh_062 jh_057 dj_017 ms_037 jh_060 ms_029 ms_030 ak_018 cf_012 dr_012 gb_053 dr_001 hd_015 ut_000 ms_031 lh_036 cf_009 dr_003 jf_031",
6:"dj_017 ms_031 jm_071 jm_072 gb_053 dr_000 dr_001 dr_002 dr_003 dr_011 dr_012 dr_013 gb_050 ms_039 gb_055 gb_056 vp_047 ms_034 jh_054 ht_006",
7:"vp_047 co_023 rw_007 rw_008 rw_010 rw_011 rw_013 rw_014 fc_016 fc_022 fc_021 ms_032 dj_021 vp_045 wr_065 ht_005 as_031 as_027 td_021 jb_017 rw_009 ht_001",
8:"as_027 as_030 as_031 ms_038 dr_006 dr_009 dr_011 dr_002 fc_015 fc_018 il_062 wr_065 ak_019 cf_010 ab_054 hr_064 jm_072 ut_003 bj_023",
9:"sh_044 sh_046 sh_047 sh_048 sh_052 cl_069 ht_001 ht_002 ht_003 ht_004 ht_006 tc_060 tc_058 ab_054 fc_020 as_031 ms_034 am_025 cj_040 ai_004 sh_053 rw_011",
10:"hc_000 jf_034 jh_057 dj_017 ms_024 ms_025 lh_036 lh_037 lh_038 cf_005 ai_003 ak_018 rw_009 hd_015 td_021 dr_012 jh_062 ms_037 ht_006 ms_022 cf_010",
11:"cf_012 ak_019 ai_002 as_030 lh_036 dr_012 dr_003 gb_053 ab_056 tc_060 ms_022 ht_004 am_024 jf_036 ms_027 dd_025 bj_024 cf_009 ms_029 ak_018",
12:"vg_014 cf_007 ai_002 ak_021 cf_005 fc_018 hd_013 hd_012 ut_003 pm_006 jb_017 ms_028 ms_029 cj_042 dr_001 ag_067 il_062 cf_009 ab_054 jb_016 ak_018 lh_036 ms_030 td_021 cf_012",
}
def up(src_,dst):
    import cv2, numpy as np
    sr=cv2.dnn_superres.DnnSuperResImpl_create(); sr.readModel('/home/claude/models/EDSR_x4.pb'); sr.setModel('edsr',4)
    im=cv2.imread(src_); H,W=im.shape[:2]
    s=900/min(H,W)
    if s<1: im=cv2.resize(im,(int(W*s),int(H*s)),interpolation=cv2.INTER_AREA); H,W=im.shape[:2]
    T=200; O=10; out=np.zeros((H*4,W*4,3),np.uint8)
    for y in range(0,H,T):
        for x in range(0,W,T):
            y0,x0=max(0,y-O),max(0,x-O); y1,x1=min(H,y+T+O),min(W,x+T+O)
            u=sr.upsample(im[y0:y1,x0:x1]); ty,tx=(y-y0)*4,(x-x0)*4; hh,ww=min(T,H-y)*4,min(T,W-x)*4
            out[y*4:y*4+hh,x*4:x*4+ww]=u[ty:ty+hh,tx:tx+ww]
    h,w=out.shape[:2]; s=2600/min(h,w)
    if s<1: out=cv2.resize(out,(int(w*s),int(h*s)),interpolation=cv2.INTER_AREA)
    cv2.imwrite(dst,out,[cv2.IMWRITE_JPEG_QUALITY,93])
os.makedirs(B+'/img',exist_ok=True); used=set(); ch={}; small=[]
only_up = len(sys.argv)>1 and sys.argv[1]=='up'
for n,s in C.items():
    lst=[]
    for k in s.split():
        d,meta=src[k]; m=MODE.get(k,'')
        if only_up and m!='U': continue
        if not only_up and m=='U' and not os.path.exists(B+'/img/'+k+'.jpg'): m='L'
        fn=k+'.jpg'; p=f'{B}/raw/{d}/img/{meta["file"]}'; o=B+'/img/'+fn
        if not os.path.exists(o):
            im=Image.open(p).convert('RGB'); w,h=im.size
            if m=='E': im.save('/tmp/_e.jpg',quality=95); crop('/tmp/_e.jpg',o)
            elif m=='P': im.crop((int(.05*w),int(.06*h),int(.95*w),int(.94*h))).save(o,quality=92)
            elif m=='F': im.crop((int(.07*w),int(.07*h),int(.93*w),int(.93*h))).save(o,quality=92)
            elif m=='H': im.crop((int(.03*w),int(.05*h),int(.49*w),int(.95*h))).save(o,quality=92)
            elif m=='U': im.save('/tmp/_u.jpg',quality=95); up('/tmp/_u.jpg',o); print('up',k,flush=True)
            elif m=='L': continue
            else: im.save(o,quality=92)
        if only_up: continue
        sz=Image.open(o).size
        if min(sz)<1300: small.append((k,sz))
        assert fn not in lst, ('dup in chapter',n,k)
        lst.append(fn); used.add(k)
    ch[str(n)]=lst; print(n,len(lst),flush=True)
if not only_up:
    json.dump(ch,open(B+'/ch_imgs.json','w'),indent=1)
    sources=[dict(src[k][1],file=k+'.jpg') for k in sorted(used)]
    json.dump(sources,open(B+'/img/sources.json','w'),indent=1); json.dump(sources,open(B+'/image_sources.json','w'),indent=1)
    print(len(used),'images; small:',small)
