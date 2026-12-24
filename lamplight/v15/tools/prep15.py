"""picks pictures per chapter. key = alias:file ; suffix ! = autocrop print margins, % = trim 5%, %% = trim 11% (framed), / = left stereo half"""
import json, os, sys
sys.path.insert(0, '/home/claude/lamp15/tools')
from PIL import Image, PngImagePlugin
from autocrop import crop as acrop
PngImagePlugin.MAX_TEXT_CHUNK = 100*1024*1024
Image.MAX_IMAGE_PIXELS = None
A = '/home/claude/assets'; B = '/home/claude/lamp15'
AL = {f'j{i}': f'john{i}' for i in range(1, 16)}; AL.update(s2='psalms2', s3='psalms3', s4='psalms4', i8='isa8', p4='par4', p6='par6', p7='par7', a7='acts7')
src = {}
for al, d in AL.items():
    p = f'{A}/{d}/sources.json'
    if os.path.exists(p):
        for s in json.load(open(p)): src[f'{al}:{s["file"][:-4]}'] = (d, s)
SHORT = set()
C = {
1: "j1:se_000 j1:se_011 s3:cf_012 j1:se_009 p4:ol_063 j1:pt_016 j1:se_005 s3:ab_056 j1:se_003 p4:ol_067 j1:pt_019 s3:tc_060 j1:se_010 s4:hr_064 j1:pt_013 s4:fc_017 s3:sh_044 p7:lp_059 s3:vg_014 j1:pt_017% s3:ai_002 s4:lh_038 s3:cf_005",
2: "j2:jr_003 j14:jb_021 j2:jp_018 s2:dj_021 j1:se_004% j2:jp_023 s2:ms_032% j2:jp_022 j2:jr_008% j14:jb_031 j2:ag_012 j2:ag_013 s2:jh_060% i8:dsp_050 s2:dj_017 j2:jp_017 s2:ms_033% j7:tb_022% p6:sg_011 j14:jb_026 j3:gv_015 j3:nz_021 p4:mg_008% j14:jw_032 i8:sh_018%",
3: "j3:wc_000 j3:wc_008 p7:wd_071% j3:wc_002% j3:wc_001 j3:wc_003 j3:gv_014 j3:wc_004 j3:wc_009 j3:wc_012 j3:wc_013 j3:gv_016 j3:wc_005 p4:ol_060 j3:gv_017 j3:wc_010 s3:vg_013 s3:ak_020 s3:cf_010 p4:mg_017%",
4: "s2:dr_000 j4:ml_006 a7:jb_004% j4:jp_018 j4:ml_005 j4:nn_000% s2:ms_039% j4:wt_026 s3:cf_006 j4:ml_007 j4:jp_015 s3:ag_069 j4:ml_014 s2:dr_012 j4:wt_027 j4:ml_008 s3:ak_018 a7:jb_014% s4:gb_055 j4:ml_010 s3:cf_007 j4:jp_022 j6:jg_027",
5: "p6:sg_011 j5:nb_028 j5:ww_002 j5:jw_016% j5:mg_024% j5:ww_005 j5:ww_007 j5:jw_022% j5:ww_006 j5:nb_026 j5:ww_012 j5:jw_018/ j5:ww_008 j5:nb_035 j5:ww_009 p7:tf_023% j5:wh_036 s2:ms_034% p4:wf_045 j5:wh_041 j5:nb_034 p4:wf_046 j5:jw_023/",
6: "j3:gv_017 j6:cp_012% j6:cp_014% p6:bo_032% p4:mg_010% p6:ca_029 j6:cp_018/ j6:jg_024% j6:pb_002 j6:pb_009 j6:pb_000 j6:pb_001 j6:pb_003 j6:pb_007 j6:pb_004 j6:pb_010 j6:pb_006 j6:pb_008 s2:dr_013 j6:jg_030 a7:jb_013% a7:jb_008% s4:gb_050",
7: "p6:sg_012 j7:tb_025 p7:an_062 p4:mg_006% j7:ff_001 j7:ff_000 p7:dn_068 j7:tb_023 s4:vp_045 j7:tb_028 s2:sg_049 p4:mg_022% j7:ww_002 j7:st_017 j7:ww_012 j7:st_015 j7:ww_004% j7:ww_009 j7:ww_010 j7:st_019 j7:ww_005% p6:ca_029 s2:sg_051 j7:ww_007",
8: "j8:ft_001 j8:ft_003 j13:hh_009 j8:ft_002 s4:gb_053 s2:dr_006 s2:dr_009 p7:lp_060 j8:lw_004 p7:lp_049 s4:gb_055 s2:dr_011 a7:jb_009% s4:gb_056 s2:ms_039% s3:il_063 a7:jb_011% s3:tc_058 s4:fc_017 s3:ab_057",
9: "j9:gs_002 s2:ms_024% j9:sp_006% j9:sp_009% s3:cj_042 s2:ms_029% j9:sp_013% s3:am_025 j9:sp_008% j9:gs_000 j9:sp_010% s3:jf_031 j9:gs_001% j9:bt_031 j9:bt_030/ j9:rl_019 j9:rl_017 j9:rl_021 j9:rl_027 j9:rl_020 j9:rl_023 j9:rl_025 j9:rl_026 j9:bt_033 s3:il_062",
10: "j10:mo_037 s2:ms_031% j10:ma_003 j10:ma_002 j10:ma_004 j10:wf_028 j10:ej_005 j10:ej_006 j10:ej_008 j10:ej_010 j10:ej_011 j10:ej_012 j10:ej_007 j10:mo_033% j10:wf_020 j10:wf_024 j10:wf_022 j10:wf_027 j10:wf_025 j10:wf_021 j10:wf_023 j10:mo_038% p7:lp_059 s3:ak_022",
11: "j14:ls_001 j14:ls_007 a7:mo_041 j11:ge_000% j11:ge_004% p7:vy_039 p7:gh_032 p7:vy_042 p7:vy_041 j11:ge_006% j11:kv_010 s2:dr_011 a7:jb_002% j11:ge_008% p7:vy_047 j14:ls_011 j14:gp_013 s3:cf_010 p7:lp_049 s3:ak_019 s3:cf_009 j11:ge_002/ j14:gp_017 j14:gp_014 j14:ls_003 s3:ai_003",
12: "j15:dp_021 j15:dp_023 j15:dp_020 j15:dp_024 j12:gt_023% j12:gt_027% j12:gt_021% j15:hw_028 j15:hw_030 j15:hw_033 j12:nm_002 j12:nm_008 j12:nm_004 j12:nm_006 j12:nm_009 j12:it_015 j12:it_017 j12:it_019 j12:tt_020% p6:tb_016 j15:ct_013 j15:ct_017 j15:ct_014 j15:md_000 j15:ct_019 j15:lg_035 p4:mg_012% p4:mg_016% s3:ab_057 s3:cf_012 s3:ak_020 s3:ai_002",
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
sht = sum([json.load(open(A+f'/john_short_{i}/sources.json')) for i in (1,2,3,4) if os.path.exists(A+f'/john_short_{i}/sources.json')],[]); T = {x['title'].rsplit('.',1)[0] for x in S}
print('shared with shorts set:', [x['file'] for x in sht if x['title'].rsplit('.',1)[0] in T])
