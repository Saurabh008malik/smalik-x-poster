import json, os, sys
sys.path.insert(0,'/home/claude/lamp11/tools')
from PIL import Image, PngImagePlugin
PngImagePlugin.MAX_TEXT_CHUNK = 100*1024*1024
Image.MAX_IMAGE_PIXELS = None
B='/home/claude/lamp11'
src={}
for d in ('isa1','isa2','isa3','isa4','isa5','isa6','isa7','isa8'):
    for s in json.load(open(f'{B}/raw/{d}/sources.json')): src[s['file'][:-4]]=(d,s)
SH=json.load(open(B+'/shorts_titles.json')) if os.path.exists(B+'/shorts_titles.json') else []
MODE={}
for k in 'ps_054 ps_058 ps_060 ps_061 gs_065 ht_019 ht_021 ot_009 mo_052'.split(): MODE[k]='S'
for k in 'ht_017'.split(): MODE[k]='SR'
for k in [x for x in src if x.startswith(('mo_','qu_03','br_','sh_01','ot_','ce_','si_010','ps_056','gs_064'))]: MODE.setdefault(k,'P')
C={
1:"dr_000 dr_001 dr_002 dr_003 dr_019 jm_030 jm_032 jm_035 jm_038 jb_027 jb_028 jb_029 mo_047 mo_053 gd_035 mi_028 ip_003 sh_016 ot_000 jb_030 dm_036 dm_038 as_000 as_003 lr_002 ce_025",
2:"ip_002 ip_011 ip_012 ip_014 ip_019 ip_020 ip_021 ip_022 mi_024 mi_026 mi_027 mi_028 mi_023 ip_009 sg_039 hz_020 ip_004 ip_005 gd_033 ip_003 hz_021 jm_039 ti_000",
3:"jb_028 jb_031 sh_017 ot_002 ot_005 ot_009 rc_068 dr_012 ps_054 ps_061 gs_064 gs_065 dr_007 ti_000 gd_035 ip_013 am_009 am_013 am_015 dr_000 jm_033 mo_041 sh_018",
4:"st_052 dm_038 sh_012 sh_017 sh_015 jb_027 am_008 am_009 am_013 am_014 am_015 am_016 am_007 fd_032 fh_025 fh_026 fh_029 fh_030 hm_023 jm_030 rc_068 ip_019",
5:"pk_000 pk_001 pk_002 pk_003 pk_004 pk_006 pk_007 pk_008 pk_009 pk_010 pk_011 pk_012 pk_013 pk_014 pk_015 pk_017 pk_018 pk_019 ot_000 ot_004 ot_007 jb_036 sl_034",
6:"hz_023 hz_021 sp_007 sp_013 sp_014 sp_015 sp_016 as_011 lr_000 lr_001 lr_002 lr_007 lr_008 lr_003 lr_004 as_000 as_003 as_004 as_008 as_012 hz_022 ds_039 dr_004 jm_031",
7:"gs_064 gs_065 ht_004 ht_006 ht_019 ht_021 ht_017 ps_056 ps_058 ps_060 si_009 si_010 ht_022 dr_012 dr_007 hz_019 hz_020 hz_024 ip_009 ps_063 bg_014 dr_014",
8:"br_057 br_059 br_061 br_063 br_065 bg_013 bg_015 bg_016 bg_017 bg_018 bg_020 jbp_017 jbp_019 jbp_022 jbp_023 jbp_026 jbp_028 sh_010 sh_016 sl_034 sl_035 sh_011 hm_023 dm_036 jb_027",
9:"st_052 st_054 bg_013 br_056 cy_041 cy_042 cy_044 cy_046 sh_014 sh_018 dm_037 dsp_047 dsp_050 sh_015 jm_036 ce_025 ce_026 ce_032 jb_027 as_010 gd_031 dm_038",
10:"jm_030 jm_031 jm_033 jm_035 mo_039 mo_043 mo_052 dr_001 dr_003 ph_006 sc_035 sc_003 rc_067 rc_068 ce_026 ot_004 ot_007 jb_036 an_033 sh_016 jbp_020 gd_033 ip_020",
11:"dr_018 dr_009 dr_015 dr_017 jm_035 jm_039 jm_038 am_008 am_011 am_012 am_016 gs_066 gs_071 ip_013 jb_026 jb_034 jb_035 ip_022 mi_024 mo_051 dm_038",
12:"qu_026 qu_027 qu_028 qu_029 qu_031 qu_032 qu_033 qu_035 qu_037 qu_038 qu_039 qu_040 sc_003 sc_031 sc_035 dsp_047 dsp_050 dm_037 an_033 sh_022 jm_030 st_052",
}
os.makedirs(B+'/img',exist_ok=True); used=set(); ch={}; small=[]; titles={}
for n,s in C.items():
    lst=[]
    for k in s.split():
        d,meta=src[k]
        if meta['title'] in SH: print('skip (short)',k); continue
        tt=meta['title'].rsplit('.',1)[0]
        if tt in titles and titles[tt]!=k: print('dup title',k,titles[tt]); continue
        titles[tt]=k
        m=MODE.get(k,''); fn=k+'.jpg'; p=f'{B}/raw/{d}/img/{meta["file"]}'; o=B+'/img/'+fn
        if not os.path.exists(o):
            im=Image.open(p).convert('RGB'); w,h=im.size
            if w/h>3.2 or h/w>3.2: print('extreme aspect',k,w,h)
            if m=='S': im=im.crop((int(.03*w),int(.06*h),int(.49*w),int(.94*h)))
            elif m=='SR': im=im.crop((int(.51*w),int(.06*h),int(.97*w),int(.94*h)))
            elif m=='F': im=im.crop((int(.06*w),int(.06*h),int(.94*w),int(.94*h)))
            elif m=='P': im=im.crop((int(.04*w),int(.04*h),int(.96*w),int(.96*h)))
            elif m=='B': im=im.crop((int(.12*w),int(.08*h),int(.88*w),int(.88*h)))
            im.save(o,quality=92)
        sz=Image.open(o).size
        if min(sz)<1300: small.append((k,sz))
        if fn in lst: print('dup in chapter',n,k); continue
        lst.append(fn); used.add(k)
    ch[str(n)]=lst; print(n,len(lst),flush=True)
json.dump(ch,open(B+'/ch_imgs.json','w'),indent=1)
sources=[dict(src[k][1],file=k+'.jpg',asset_set=src[k][0]) for k in sorted(used)]
json.dump(sources,open(B+'/img/sources.json','w'),indent=1); json.dump(sources,open(B+'/image_sources.json','w'),indent=1)
print(len(used),'images; small:',small)
