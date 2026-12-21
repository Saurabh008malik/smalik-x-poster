import json, os, sys
sys.path.insert(0, '/home/claude/lamp14/tools')
from PIL import Image, PngImagePlugin
from autocrop import crop as acrop
PngImagePlugin.MAX_TEXT_CHUNK = 100*1024*1024
Image.MAX_IMAGE_PIXELS = None
A = '/home/claude/assets'; B = '/home/claude/lamp14'
SETS = ['jac1','jac2','jac3','jac4','jac5','jac6','jac7','sol9','psalms3']
src = {}
for d in SETS:
    p = f'{A}/{d}/sources.json'
    if not os.path.exists(p): continue
    for s in json.load(open(p)):
        k = s['file'][:-4]
        src.setdefault(k, (d, s)); src[f'{d}:{k}'] = (d, s)
AUTO = ('tj_000','tj_001','tj_002','tj_005','tj_006','tj_007','tj_008','tj_009','tj_010','te_','tr_027','tr_028','tc_','ti_','er_','eb_040','eb_042','eb_043','is_064','is_065','is_066','jr_055','jr_056','jr_058','jk_034','jk_037','jk_042','sj_','hr_005','rl_047','jac6:je_','bm_003')
PTRIM = ('rt_','hb_','hr_','jw_0','zq_','bm_007')
STEREO = ('rt_028','rt_031','rt_035','zq_011')
C = {
1: "rw_000 rw_003 rw_004 rw_005 rw_006 rw_007 rw_008 rw_009 rw_010 rw_014 er_015 er_016 er_017 er_018 er_019 er_020 er_022 er_024 tr_027 tr_028 tr_029 sol9:cc_000 sol9:cc_001 jj_026 hb_010 rw_001",
2: "hb_006 hb_008 jac6:je_019 eb_040 eb_042 eb_044 eb_046 eb_047 eb_049 te_025 tj_007 tj_018 jac6:ep_026 jac6:ep_031 jac6:ep_032 jac6:ep_033 bt_013 cj_038 am_025 am_029 cj_040 tc_060 ab_056",
3: "hb_008 jac4:jf_038 jf_045 jf_042 cj_038 cj_039 cj_041 am_028 psalms3:jf_030 jf_033 jj_024 rl_052 sol9:og_012 ak_018 cf_010 tc_058 ab_056 il_062 jac4:jf_037 jac6:je_019 bt_013 sol9:cc_002 am_027",
4: "ib_025 ib_027 ib_028 ib_030 ib_031 ib_032 ib_033 ib_034 ib_036 ib_037 ib_038 is_064 is_065 is_066 is_068 is_069 tj_000 tj_012 jac6:je_018 sj_001 cf_009 ak_021",
5: "jl_005 jl_006 jl_007 jl_008 jl_010 jl_012 jl_014 jl_016 jl_017 tj_008 jac6:je_017 sj_001 cf_005 cf_009 cf_012 vg_013 vg_014 ak_018 ak_019 ak_020 ak_021 cf_006 cf_008 sol9:ab_004 sol9:ab_007",
6: "hr_000 hr_001 hr_002 hr_003 hr_005 jr_050 jr_052 jr_053 jr_055 jr_056 jr_058 jr_059 jr_060 jr_061 tj_005 tj_006 tj_021 sj_004 rl_049 rl_050 rl_053 rl_056 jb_007 am_025 jf_031 jf_033 cj_041",
7: "jb_002 tc_030 rl_047 rl_048 rl_052 rl_055 tj_005 psalms3:jf_032 bt_013 cf_007 cf_011 sol9:ab_005 sol9:ab_006 sol9:ab_008 sol9:ab_009 sol9:ab_011 il_063 jf_034 jf_036 rl_053 am_026 sol9:af_014",
8: "jb_003 jb_008 jb_009 jb_011 jb_010 jb_005 jj_024 jj_025 jj_026 jac6:ep_022 jac6:ep_023 jac4:jf_037 jac4:jf_038 jf_042 jf_045 cj_038 cj_039 cj_040 cj_042 cj_043 am_024 am_026 am_027 am_029 sol9:cc_000",
9: "jb_000 jb_001 jb_004 jb_006 jb_005 jb_010 jb_007 tc_058 tc_059 tc_060 tc_061 ab_056 ab_057 sh_046 cf_010 cf_005 ak_018 cf_008 vg_014 jac6:ep_022 jj_024",
10: "jw_019 jw_020 jw_021 jw_022 jw_023 jw_025 jw_026 jw_027 jw_029 jw_031 jw_033 jk_034 jk_036 jk_037 jk_038 jk_040 jk_041 jk_042 jk_043 tj_009 jk_035 jac6:ep_023 jj_024 sol9:cc_001 ak_019 ab_056 ab_057",
11: "tj_001 tj_002 tj_013 tj_017 je_012 je_016 je_017 je_019 je_021 je_022 je_023 jac6:ep_020 jac6:ep_022 jac6:ep_030 sh_012 jj_024 hb_010 tc_060 am_025 jac6:ep_023",
12: "rt_027 rt_028 rt_030 rt_031 rt_033 rt_034 rt_035 hb_006 hb_008 hb_011 tj_022 jl_007 sol9:ab_004 sol9:og_012 cf_009 cf_012 vg_014 ak_020 il_062 tc_058 am_025 tj_010",
}
extra = json.load(open(B+'/extra_imgs.json')) if os.path.exists(B+'/extra_imgs.json') else {}
for n, ks in extra.items(): C[int(n)] += ' ' + ks
os.makedirs(B+'/img', exist_ok=True); used = {}; ch = {}; small = []; titles = {}
for n, s in C.items():
    lst = []
    for k in s.split():
        if k not in src: print('missing', k); continue
        d, meta = src[k]; key = f'{d}_{meta["file"][:-4]}'
        tt = meta['title'].rsplit('.', 1)[0]
        if tt in titles and titles[tt] != key: print('dup title', k, titles[tt]); continue
        titles[tt] = key
        fn = key + '.jpg'; p = f'{A}/{d}/img/{meta["file"]}'; o = B+'/img/'+fn
        if not os.path.exists(o):
            base = meta['file'][:-4]
            orig = Image.open(p); ow, oh = orig.size
            if base.startswith(AUTO) or k.startswith(AUTO):
                acrop(p, o)
                cw, chh = Image.open(o).size
                if cw * chh < 0.55 * ow * oh or cw < 0.6 * ow or chh < 0.6 * oh:
                    orig.convert('RGB').crop((int(.05*ow), int(.05*oh), int(.95*ow), int(.95*oh))).save(o, quality=92)
            im = Image.open(o if os.path.exists(o) else p).convert('RGB'); w, h = im.size
            if base.startswith(STEREO): im = im.crop((0, 0, w//2, h)); w, h = im.size
            if base.startswith(PTRIM): im = im.crop((int(.04*w), int(.04*h), int(.96*w), int(.96*h)))
            if max(im.size) > 4200: im.thumbnail((4200, 4200), Image.LANCZOS)
            im.save(o, quality=92)
        sz = Image.open(o).size
        if min(sz) < 1300: small.append((key, sz))
        if fn in lst: print('dup in chapter', n, k); continue
        lst.append(fn); used[key] = (d, meta)
    ch[str(n)] = lst; print(n, len(lst), flush=True)
DROP={'jac5_bt_013.jpg','jac2_jl_017.jpg','jac2_jk_043.jpg','jac4_je_019.jpg','jac4_je_023.jpg','jac6_je_017.jpg','jac6_je_018.jpg','jac6_je_019.jpg','psalms3_cj_043.jpg','psalms3_vg_013.jpg','jac7_bm_007.jpg'}
ch={k:[f for f in v if f not in DROP] for k,v in ch.items()}
used={k:v for k,v in used.items() if k+'.jpg' not in DROP}
json.dump(ch, open(B+'/ch_imgs.json', 'w'), indent=1)
sources = [dict(m, file=k+'.jpg', asset_set=d) for k, (d, m) in sorted(used.items())]
json.dump(sources, open(B+'/img/sources.json', 'w'), indent=1); json.dump(sources, open(B+'/image_sources.json', 'w'), indent=1)
print(len(used), 'images; small:', small)
