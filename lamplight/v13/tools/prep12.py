import json, os, sys
sys.path.insert(0, '/home/claude/lamp13/tools')
from PIL import Image, PngImagePlugin
from autocrop import crop as acrop
PngImagePlugin.MAX_TEXT_CHUNK = 100*1024*1024
Image.MAX_IMAGE_PIXELS = None
A = '/home/claude/assets'; B = '/home/claude/lamp13'
SETS = ['sol1','sol3','sol4','sol5','sol6','sol7','sol8','sol9','sol10','lamplight5','isa5','isa8','psalms2','psalms3','psalms4','par7']
src = {}
for d in SETS:
    p = f'{A}/{d}/sources.json'
    if not os.path.exists(p): continue
    for s in json.load(open(p)):
        k = s['file'][:-4]
        src.setdefault(k, (d, s)); src[f'{d}:{k}'] = (d, s)
# A = autocrop paper margins (prints, engravings, mounted drawings); P = trim 4% (photo borders)
AUTO = ('dr_0', 'gd_', 'tr_', 'ts_', 'vq_002', 'vq_004', 'vq_009', 'ak_001', 'ec_', 'ch_012', 'aj_', 'ark_', 'ce_084', 'jerusalem_', 'dj_', 'solomon_236', 'sb_', 'bc_')
PTRIM = ('ce_02', 'ce_03', 'ms_', 'jh_', 'jr_', 'tf_')
C = {
1: "nathan_180 nathan_169 nathan_172 nathan_175 kingdavid_239 kingdavid_240 kingdavid_241 kingdavid_243 kingdavid_251 kingdavid_253 kingdavid_256 solomon_236 ts_007 ks_044 tr_033 psalms2:dr_000 psalms2:dr_001 psalms2:dr_002 psalms2:dr_006 psalms2:dr_009 jr_000 jr_002 jr_004 ks_051 jh_054",
2: "dr_000 dr_001 dr_002 gd_019 ks_055 ks_062 ks_068 cf_005 cf_009 cf_010 cf_012 ak_018 ak_020 jh_057 jh_062 ms_029 ms_028 tc_060 ab_056 kingdavid_244 psalms2:dr_003 psalms2:dr_002",
3: "jp_000 jp_001 jp_003 jp_004 jp_005 jp_006 jp_008 jp_009 jp_010 jp_011 jp_012 jp_015 jp_017 jp_018 jp_020 jp_021 jp_022 gd_020 ts_004 ks_049 vy_041 og_012 vy_042 jh_054",
4: "ce_022 ce_024 ce_025 ce_026 ce_029 ce_032 ce_084 tr_025 ks_061 ks_052 ks_063 ms_038 ms_031 ai_003 sh_044 sh_046 ms_034 tf_023 tf_025 ks_068 tr_029 psalms2:dr_001",
5: "tr_024 tr_027 tr_029 tr_032 tr_034 tr_036 tr_040 tr_041 tr_043 dt_069 dt_070 tr_039 gd_021 gd_022 ks_051 ms_035 psalms2:dr_003 jr_001 jr_003 ce_025 ak_011 ak_001 ce_032",
6: "tr_025 ks_061 tr_039 tr_040 tr_034 tr_036 dt_070 dt_069 dj_017 dj_021 ms_032 jh_060 dm_034 nm_034 nm_036 lp_049 lp_059 lp_060 tr_024 tr_027 gd_022 ce_026 jr_002",
7: "ak_000 ak_005 ak_007 ak_010 ak_011 ch_012 ark_159 ark_160 ark_161 ark_165 ark_167 tr_028 tr_030 tr_035 tr_037 tr_038 tr_042 ts_008 kingdavid_244 psalms2:dr_000 ms_022 jh_054 am_025",
8: "vq_000 vq_001 vq_003 vq_005 vq_006 qs_010 qs_011 qs_012 qs_013 qs_014 qs_017 qs_018 qs_021 ks_064 ts_005 ts_013 cc_000 cc_001 ms_031 vq_002 ks_049 vq_007 ts_009 tr_037",
9: "ec_000 ks_052 ks_068 ks_062 ks_055 gd_019 va_013 va_019 jf_032 jf_030 am_025 cj_041 ms_034 gh_032 vy_041 ms_041 lp_059 lp_060 tc_060 ab_056 ab_057 ms_037 dj_020 sh_044",
10: "ab_004 ab_005 ab_006 ab_008 ab_010 ab_011 af_014 af_015 og_012 td_021 vy_042 vy_027 vy_041 jf_033 am_026 am_029 jh_054 ms_023 ms_027 tc_060 ht_001 ht_004 wr_065 wr_066",
11: "ks_065 aj_000 ks_049 ms_039 jm_071 jr_005 jr_006 jr_009 jr_010 jr_012 jr_013 jr_014 ms_035 psalms2:dr_011 psalms2:dr_012 jerusalem_226 cf_006 cf_007 ks_063 ks_055 jr_011 gb_053 gb_056 gb_050",
12: "ec_001 va_013 va_019 tc_058 ai_002 ai_003 cf_005 cf_010 cf_012 ak_018 ak_020 vg_014 am_024 ms_022 ms_029 jh_062 ms_037 sh_053 il_063 rw_007 rw_011 fc_017 ht_002",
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
            if base.startswith(AUTO):
                acrop(p, o)
                cw, chh = Image.open(o).size
                if cw * chh < 0.55 * ow * oh or cw < 0.6 * ow or chh < 0.6 * oh:
                    orig.convert('RGB').crop((int(.05*ow), int(.05*oh), int(.95*ow), int(.95*oh))).save(o, quality=92)
            im = Image.open(o if os.path.exists(o) else p).convert('RGB'); w, h = im.size
            if base.startswith(PTRIM): im = im.crop((int(.04*w), int(.04*h), int(.96*w), int(.96*h)))
            if max(im.size) > 4200: im.thumbnail((4200, 4200), Image.LANCZOS)
            im.save(o, quality=92)
        sz = Image.open(o).size
        if min(sz) < 1300: small.append((key, sz))
        if fn in lst: print('dup in chapter', n, k); continue
        lst.append(fn); used[key] = (d, meta)
    ch[str(n)] = lst; print(n, len(lst), flush=True)
json.dump(ch, open(B+'/ch_imgs.json', 'w'), indent=1)
sources = [dict(m, file=k+'.jpg', asset_set=d) for k, (d, m) in sorted(used.items())]
json.dump(sources, open(B+'/img/sources.json', 'w'), indent=1); json.dump(sources, open(B+'/image_sources.json', 'w'), indent=1)
print(len(used), 'images; small:', small)
