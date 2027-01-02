"""picks pictures per chapter. key = alias:file ; suffix ! = autocrop print margins, % = trim 5%, %% = trim 11% (framed), / = left stereo half"""
import json, os, sys
sys.path.insert(0, '/home/claude/lamp17/tools')
from PIL import Image, PngImagePlugin
from autocrop import crop as acrop
PngImagePlugin.MAX_TEXT_CHUNK = 100*1024*1024
Image.MAX_IMAGE_PIXELS = None
A = '/home/claude/assets'; B = '/home/claude/lamp17'
AL = {f'a{i}': f'sam{i}' for i in range(1, 20)}; AL.update(L5='lamplight5', p2='psalms2', p3='psalms3')
src = {}
for al, d in AL.items():
    p = f'{A}/{d}/sources.json'
    if os.path.exists(p):
        for s in json.load(open(p)): src[f'{al}:{s["file"][:-4]}'] = (d, s)
SHORT = set()
C = {
1: "a1:sl_002 p3:ak_018 a15:ms_020 a16:mh_005 a14:mo_022 a8:tf_002% a3:ad_023 a16:pp_007% a3:bs_007! a15:ms_022/ a14:mt_018% a4:bt_018/ p2:ms_022 a16:mh_006 p3:cf_006 a16:pp_009% p2:jh_058%",
2: "a1:hn_000 a2:cp_023 a1:hn_001 a11:th_012%% a1:rh_009 a1:rh_010! a9:hi_014! a2:se_004! a2:se_010 a17:rs_003! a15:ms_021 a14:mo_024 p2:ms_033% a15:me_014% a14:mt_019% a8:pv_014 p2:dr_000 a15:me_018/ p3:cf_008 a16:mh_002 a2:se_009",
3: "a1:rh_008% a9:pp_008 p3:jf_031 a14:mo_025 p2:ms_034% p3:jf_036 a14:mb_008/ p2:dj_017 a15:me_016/ p3:jf_034 a8:pv_015 p2:ms_027% a16:mh_003 a15:ms_023/ p3:ak_020 p3:cf_012 a2:is_000 p3:jf_030 a8:pv_013",
4: "a2:se_008! a15:ms_025% a1:sl_004/ a14:mt_016% a6:sx_011 a14:mo_026/ a1:sl_006/ p3:cf_007 a14:mt_020% p2:dr_008 p3:ak_019 a8:tf_004% a6:sx_009! a1:sl_002",
5: "a11:ti_005%% a2:is_000 a17:rs_001 a17:co_017 a2:se_009 a3:pa_004 p3:cf_011 a8:ml_022 a8:ml_020 a15:ms_023/ a14:mo_027/ p2:ms_029% p2:ms_030% a16:mh_002 a6:sx_009! a5:as_008 a9:pp_013 p3:cf_005 p3:cf_010 a16:mh_001 p2:jh_062%",
6: "a3:de_019 a11:ti_006%% a17:de_015! a17:de_016! a17:ze_012! a16:pp_008% a16:pp_010% a3:ad_024 a3:ad_025 p2:jh_061% a1:sl_004/ p3:cf_009 a16:mh_006 a15:mj_002% a15:ms_021 a9:lc_001%",
7: "a3:dg_012! a3:dg_013! a3:dg_016! a3:pa_001%% a3:bs_009 a3:bs_008 a3:bs_010 a13:de_000 a8:cc_027 a3:ad_023 a14:mt_021% a15:mj_003% a16:pp_012% a16:pp_011 a14:mt_017% a3:bs_007! a3:dg_014! a18:af_007! a18:af_009! a18:af_008! a18:ta_000!",
8: "a4:ns_000 a4:ns_003/ a5:as_002 a4:ns_004/ p3:ai_004 a5:as_009 a4:bt_019 a6:gl_003 a6:gl_004 a15:mj_000/ a15:mx_008% p2:ms_032% p2:dj_021 a4:ns_007/ a14:mn_004/ a8:pv_016 a14:mo_023 a15:me_014% a8:pv_010 p2:jh_059% a14:mo_024",
9: "a11:ti_008%% a6:sx_011 p2:dr_001 a8:tf_003/ a9:lc_002% a14:mt_017% p2:dr_002 a14:mo_022 p2:jh_057% p2:dr_003 p2:ms_026/ p2:ms_028% a14:mb_010/ a5:as_009 p2:dr_005 a14:mo_025 p2:ms_024% p2:ms_036 a8:pv_012 a14:mb_011/ p2:ms_025% p3:cj_040",
10: "a5:as_000 a11:tn_013%% a5:as_001 a5:sd_012 a5:as_003 a12:hb_003 a5:sd_013 a5:as_005 a7:bl_019 a5:as_006 a9:pp_006%% L5:anoint_125 L5:saul_258 a5:sd_014 a4:ns_002 p2:jh_054/ a8:pv_012 a15:me_019/ a15:mz_028 p2:dr_009 p2:dr_010 a18:se_010! a18:ss_015! a15:ms_020",
11: "a13:ho_011 a9:pp_009 a11:ti_009%% a15:mj_001/ a15:mx_009% p3:am_025 p3:cj_039 p3:am_026 a14:mt_018% a6:sx_008! a5:as_009 a9:pp_013 p3:ai_002 p2:dj_019 p2:dj_020 p2:ms_031% a15:mj_002% a18:sm_019! a18:sm_020! a18:sm_021! a18:sm_022 p2:ms_023% p3:ab_056",
12: "a7:av_000 a11:ti_011%% L5:tissot_034%% a7:av_001 a7:av_002 a7:av_004 a7:av_006 a7:av_007 a7:av_009 a7:av_010 a7:av_011 a7:av_013 L5:anoint_115 a9:pp_007 a7:bl_017 L5:bethlehem_227 a7:bl_021 a14:mb_009/ a14:mn_001 a9:lc_000% a9:lc_003% a9:nt_015 p3:cf_006 p3:ak_018 a7:bl_016 L5:bethlehem_234",
}
os.makedirs(B+'/img', exist_ok=True); used = {}; ch = {}; small = []; titles = {}
DROP = set(json.load(open(B+'/drop.json'))) if os.path.exists(B+'/drop.json') else set()
for n, s in C.items():
    lst = []
    for tok in s.split():
        k = tok.rstrip('!%/'); op = tok[len(k):]
        if k in DROP: continue
        if k not in src: print('missing', k); continue
        d, meta = src[k]; key = f'{d}_{meta["file"][:-4]}'
        tt = meta['title'].rsplit('.', 1)[0]
        if tt in titles and titles[tt] != key: print('dup title', k, titles[tt]); continue
        titles[tt] = key; fn = key+'.jpg'; p = f'{A}/{d}/img/{meta["file"]}'; o = B+'/img/'+fn
        if not os.path.exists(o):
            im = Image.open(p).convert('RGB'); ow, oh = im.size
            if op == '!':
                acrop(p, o); im2 = Image.open(o).convert('RGB'); os.remove(o)
                im = im2 if im2.width*im2.height >= .30*ow*oh else im.crop((int(.05*ow), int(.05*oh), int(.95*ow), int(.95*oh)))
            elif op.startswith('%'):
                t = .05 if op == '%' else .11
                im = im.crop((int(t*ow), int(t*oh), int((1-t)*ow), int((1-t)*oh)))
            elif op == '/': im = im.crop((int(.06*ow), int(.05*oh), int(.49*ow), int(.95*oh)))
            if max(im.size) > 4200: im.thumbnail((4200, 4200), Image.LANCZOS)
            im.save(o, quality=92)
        sz = Image.open(o).size
        if min(sz) < 1100: small.append((k, sz))
        if fn in lst: print('dup in chapter', n, k); continue
        lst.append(fn); used[key] = (d, meta)
    ch[str(n)] = lst; print(n, len(lst), flush=True)
json.dump(ch, open(B+'/ch_imgs.json', 'w'), indent=1)
S = [dict(m, file=k+'.jpg', asset_set=d) for k, (d, m) in sorted(used.items())]
json.dump(S, open(B+'/img/sources.json', 'w'), indent=1); json.dump(S, open(B+'/image_sources.json', 'w'), indent=1)
print(len(used), 'images; small:', small)
sht = sum([json.load(open(A+f'/sam_short_{i}/sources.json')) for i in (1,2,3,4) if os.path.exists(A+f'/sam_short_{i}/sources.json')],[]); T = {x['title'].rsplit('.',1)[0] for x in S}
print('shared with shorts set:', [x['file'] for x in sht if x['title'].rsplit('.',1)[0] in T])
