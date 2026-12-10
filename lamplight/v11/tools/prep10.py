import json, os, sys
sys.path.insert(0,'/home/claude/lamp11/tools')
from PIL import Image, PngImagePlugin
PngImagePlugin.MAX_TEXT_CHUNK = 100*1024*1024
Image.MAX_IMAGE_PIXELS = None
B='/home/claude/lamp11'
src={}
for d in ('par1','par2','par3','par4','par5','par6','par7'):
    for s in json.load(open(f'{B}/raw/{d}/sources.json')): src[s['file'][:-4]]=(d,s)
SH=json.load(open(B+'/shorts_titles.json')) if os.path.exists(B+'/shorts_titles.json') else []
MODE={}
for k in 'mg_006 mg_013 mg_015 je_053 je_055 je_057 je_059 je_061 jm_064 jm_065'.split(): MODE[k]='S'
for k in 'mg_010 mg_012 mg_016 mg_017 mg_018 mg_020 mg_024 mg_025 fl_026 fl_027 fl_028 fl_029 gl_000 gl_001 sgm_045 sgm_046 sgm_048 sgm_050 sg_013 sg_014 tb_016 tb_017 tb_020 bo_032'.split(): MODE[k]='F'
for k in [x for x in src if x.startswith(('sp_','tl_','vv_','ls_','lc_','ms_','pe_','uj_','ph_','rg_','so_'))]: MODE.setdefault(k,'P')
for k in 'tl_089 tl_090 jm_063'.split(): MODE[k]='B'
C={
1:"gl_000 gl_004 gl_001 mg_016 mg_020 mg_024 tb_016 tb_018 tb_020 ca_029 ca_030 ca_028 bo_034 bo_035 mg_012 sg_013 sg_014 ts_094 ts_096 sg_011 fl_031 mg_006 sg_008",
2:"so_015 so_016 so_022 wf_044 wf_046 wf_047 mi_042 mi_043 sp_011 fl_033 sp_003 sp_013 wf_054 wf_057 wf_051 tf_022 tf_024 gl_002 tf_029 wf_045 mg_017",
3:"wf_048 wf_049 wf_050 wf_055 wf_052 ms_007 ms_008 ms_009 ms_010 ol_067 ol_059 pe_011 pe_012 pe_013 dn_068 dn_070 sg_015 tb_023 wf_058 wf_056 gl_004",
4:"jm_068 jm_069 jm_067 sgm_045 je_053 gd_033 gd_034 je_055 gd_036 gd_037 sgm_046 gd_040 gd_043 je_059 gd_045 gd_046 gd_047 sgm_048 gd_051 gd_052 gd_057 rg_060 rg_061 sgm_050",
5:"fl_032 fl_026 fl_027 sp_004 sp_005 sp_008 ls_001 ls_005 sp_014 sp_016 ls_009 ls_010 ls_007 sh_007 sp_017 sp_018 lc_000 lc_002 lc_005 lc_006 ol_061 ol_069 sp_019",
6:"pd_002 pd_006 pd_008 pd_009 pd_010 cb_063 cb_065 cb_066 pd_016 pd_018 pd_019 pd_020 pd_022 pd_012 pd_024 rp_025 rp_029 pd_023 pd_000 tp_002 tp_003 pd_011",
7:"mb_042 sg_004 an_061 an_062 lf_078 lf_081 lf_083 wf_053 ts_095 sg_005 ol_062 ol_063 lp_049 lp_053 lp_059 fl_035 fl_036 fl_037 sg_006 jm_070 tb_027 sg_011",
8:"wf_045 wf_051 wf_057 wf_054 tf_022 tf_024 tf_029 pd_017 vy_041 wd_071 fl_030 uj_014 wf_044 wf_046 gh_032 lp_054 lp_056 ol_067 ts_094 jm_063 sp_012 pd_003",
9:"ol_059 ol_060 ol_065 ol_066 ol_068 lp_050 lp_057 lp_058 uj_016 ph_097 ph_098 ph_099 ph_100 ph_101 jm_067 jm_064 jm_065 fl_034 fl_037 wd_071 jm_072 jm_068",
10:"vy_039 vy_040 vy_042 vy_047 vy_048 gh_032 dn_068 dn_069 dn_070 tl_084 tl_085 tl_093 wf_051 sp_009 fl_039 je_057 mg_018 tb_017 vy_043 vy_041 wf_057 je_061",
11:"vv_064 vv_065 vv_066 vv_067 vv_068 vv_069 vv_070 vv_071 vv_074 vv_078 vv_079 vv_080 vv_081 vv_082 vv_083 lp_060 ol_070 tl_084 tl_086 tl_089 tl_090 tl_091 tl_092 ol_063",
12:"sh_005 sh_007 ls_009 fl_029 fl_028 sp_006 sp_007 sp_010 sp_015 sp_002 fl_038 fl_039 fl_040 gl_000 gl_002 mg_013 sg_006 sg_014 tb_016 ol_061 mb_042 wf_048 mg_025",
}
os.makedirs(B+'/img',exist_ok=True); used=set(); ch={}; small=[]; titles={}
for n,s in C.items():
    lst=[]
    for k in s.split():
        d,meta=src[k]
        if meta['title'] in SH: print('skip (short)',k); continue
        if meta['title'] in titles and titles[meta['title']]!=k: print('dup title',k,titles[meta['title']]); continue
        titles[meta['title']]=k
        m=MODE.get(k,''); fn=k+'.jpg'; p=f'{B}/raw/{d}/img/{meta["file"]}'; o=B+'/img/'+fn
        if not os.path.exists(o):
            im=Image.open(p).convert('RGB'); w,h=im.size
            if m=='S': im=im.crop((int(.03*w),int(.06*h),int(.49*w),int(.94*h)))
            elif m=='F': im=im.crop((int(.06*w),int(.06*h),int(.94*w),int(.94*h)))
            elif m=='P': im=im.crop((int(.04*w),int(.04*h),int(.96*w),int(.96*h)))
            elif m=='B': im=im.crop((int(.12*w),int(.08*h),int(.88*w),int(.88*h)))
            im.save(o,quality=92)
        sz=Image.open(o).size
        if min(sz)<1300: small.append((k,sz))
        assert fn not in lst, ('dup in chapter',n,k)
        lst.append(fn); used.add(k)
    ch[str(n)]=lst; print(n,len(lst),flush=True)
json.dump(ch,open(B+'/ch_imgs.json','w'),indent=1)
sources=[dict(src[k][1],file=k+'.jpg',asset_set=src[k][0]) for k in sorted(used)]
json.dump(sources,open(B+'/img/sources.json','w'),indent=1); json.dump(sources,open(B+'/image_sources.json','w'),indent=1)
print(len(used),'images; small:',small)
