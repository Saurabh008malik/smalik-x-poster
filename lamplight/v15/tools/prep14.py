"""picks pictures per chapter. key = alias:file ; suffix ! = autocrop print margins, % = trim 5%, %% = trim 11% (framed), / = left stereo half"""
import json, os, sys
sys.path.insert(0, '/home/claude/lamp15/tools')
from PIL import Image, PngImagePlugin
from autocrop import crop as acrop
PngImagePlugin.MAX_TEXT_CHUNK = 100*1024*1024
Image.MAX_IMAGE_PIXELS = None
A = '/home/claude/assets'; B = '/home/claude/lamp15'
AL = {f'a{i}': f'acts{i}' for i in range(1, 17)}; AL.update(s2='psalms2', s3='psalms3', s4='psalms4', i5='isa5', i8='isa8', p7='par7', p5='par5', l7='lamplight7', o9='sol9')
src = {}
for al, d in AL.items():
    p = f'{A}/{d}/sources.json'
    if os.path.exists(p):
        for s in json.load(open(p)): src[f'{al}:{s["file"][:-4]}'] = (d, s)
SHORT = set()
C = {
1: "a7:mo_040 a8:rp_005 s3:cf_009% a7:mo_034% a7:mo_035% i8:jm_033% a1:as_042% a1:as_044 a1:as_050% a1:as_046% i8:jm_036% i8:jm_038 i8:jm_035 s2:dr_001% s2:dr_009 i8:ot_003% i8:ot_000% s2:dr_012 i8:sh_024% p7:lp_059 s3:ak_020 s4:gb_050 a7:mo_038",
2: "s2:dr_002% i8:sh_017% a7:jb_010% a1:pe_030 a1:pe_031 a1:pe_033 a1:pe_034 a1:pe_037 a1:pe_038 a1:pe_036 a1:pe_029% a8:sp_015 a1:rc_003% a1:rc_009% s2:dj_021 s4:vp_048 a1:pe_035 a7:jb_008% s4:gb_054 p7:vy_041 p7:lp_053 s3:cf_012",
3: "s2:dr_013% p5:ph_100 s2:dr_011 a15:hl_000! a15:hl_002% a15:hl_006 a15:hr_013! a15:hr_015% a15:hl_008% a10:rf_004 a7:jb_013% a8:sp_010 a7:jb_018 a11:an_005 a11:an_007 a15:sh_020! a11:pj_019! a11:pj_012% a3:lp_028% p5:ph_097 a7:jb_014% a7:jb_004% s4:gb_055 s2:dr_007 s2:jm_071 s4:gb_056%",
4: "s2:dr_012 i8:sh_024% s2:dr_001% a2:st_002 a2:st_010 a2:st_005 a2:st_012% a2:st_001 s2:dj_017% i8:sh_018% o9:cc_002 a2:ph_022 a2:ph_023% a15:mr_022% a15:mr_024 a15:mr_025% a2:ph_021 a2:ph_015! a2:ph_020%% i8:sh_015% a15:nl_026 l7:caravan_032 o9:cc_000 i8:sh_014%",
5: "s4:vp_047 a14:ds_000% o9:cc_001 a2:cv_024 a2:cv_028 a2:cv_041 a2:cv_033% a2:cv_043 a2:cv_026 a2:bk_047% a2:cv_036%% a7:dm_020% a7:dm_029% a7:dm_024% a2:an_054% a2:an_055! a14:ds_008% a14:ds_004% a7:dm_027% a2:bk_045% a2:bk_046% a2:bk_048%% a2:bk_049% s2:dr_002% a15:wv_027",
6: "a3:jf_043%% a3:jf_037% a3:jf_042%% a3:tb_003! a3:tb_008! a3:tb_005% a3:jf_041%% a3:jf_039%% a3:vs_016% a3:jf_038%% a3:vs_014% a3:jf_040%% a15:ks_035% a3:jf_045 a3:cs_052 a3:cs_054 a15:ks_042% a15:ks_036! a3:cs_050 a3:cs_048%% a3:cs_056 s2:ms_038% a3:jf_035%% s4:lh_038",
7: "s2:dr_006 a3:lp_032 a3:lp_021 a3:lp_030 a3:lp_031 a11:pj_017! a11:pj_016! a3:lp_018% a3:lp_025% a3:lp_026% a11:pj_018! a3:lp_029 i8:sh_024% s3:cf_006 a7:jb_004% a4:ao_045%% a4:ao_050%% a4:ao_053%% a4:ao_051%% a4:ao_054 a15:wv_028 s3:tc_060 a10:rf_003 s3:vg_014",
8: "a12:rh_015% a8:cy_045% a7:mp_044 a4:el_015% a4:el_014! a1:rc_010 a4:el_016! a4:el_017% s4:rw_010 s3:tc_058 s4:rw_014 a13:sc_016 a13:sc_021 a4:ly_000% a4:ly_002! a4:ly_005% a4:ly_008 a4:ly_010 a1:rc_012% a11:br_028 a11:br_025% a11:br_023 i8:rc_068 s3:ab_057 s4:ht_006 a12:rh_017",
9: "s4:ht_005% a7:mp_052 a12:rh_016% s3:ai_003 a4:pr_041% a4:pr_039 a4:ld_033! a4:ld_031%% s4:wr_068 s4:rw_013 a4:ld_030! a4:pr_043% a15:ph_044! a3:lp_028% a4:pp_024! a11:pj_016! s3:ak_018 a4:pr_044 p7:lp_060 s3:il_063 a13:pw_000 s2:sg_048 s4:rw_009",
10: "a5:ac_020%% a5:ac_016% a5:ac_018% a5:ac_024 a5:ac_027!  a5:ac_026% a5:ar_014 a5:ar_015 a5:at_010 a5:at_003% a5:at_011% a5:at_007% a5:ac_021%% a5:cr_030 a5:cr_028 a15:wv_027 a8:rp_006 a5:cr_032 a9:art_003 a5:bb_035% s4:hr_064 a13:eu_009% a13:eu_011% a12:rh_015% s3:ai_000 a13:fw_007% s3:cf_010%% a5:ac_025%",
11: "a12:ty_030%% a12:ty_031%% a3:cs_054 s2:dr_013% a13:rs_015! a7:jb_004% s4:gb_050 a3:lp_028% s3:ab_056 a3:cs_048%% a6:fx_012%% a6:fx_017% a8:rp_004 a3:cs_050 a8:rp_006 a3:cs_052 i5:dm_038 a13:pw_000 a3:cs_056 a6:ag_003% a6:ag_005% a6:ag_008% s2:ms_037% s4:lh_037 s3:ai_002 a8:rp_001",
12: "a8:ms_020 a7:mp_043%% s4:as_031 a8:ms_025 a8:ms_028 a8:ms_026 a8:ms_029 a8:ms_023 s3:ai_004 s4:as_028 a12:ai_023 s2:sg_051 a6:sw_031% a12:ai_029 a12:ai_026 a6:sw_019! a6:sw_027% a6:sw_023% a6:sw_025! a6:sw_028! a6:sb_032 a12:mt_003 a12:mt_010 a12:mt_012 a10:vs_021 a10:po_020 a10:tv_026% a10:tv_031 a6:ap_040 a10:tv_030 a10:ro_009 a10:ro_011 a10:rf_001 a10:rf_000 a8:rp_005 p7:lp_053 a10:vs_023",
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
sht = json.load(open(A+'/acts_shorts/sources.json')); T = {x['title'].rsplit('.',1)[0] for x in S}
print('shared with shorts set:', [x['file'] for x in sht if x['title'].rsplit('.',1)[0] in T])
