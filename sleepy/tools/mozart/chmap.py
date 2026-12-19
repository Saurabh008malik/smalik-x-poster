import json,os,glob
from PIL import Image, PngImagePlugin
PngImagePlugin.MAX_TEXT_CHUNK=100*1024*1024; Image.MAX_IMAGE_PIXELS=None
C={
1:"m3c_012 m2s_003 m1l_013 m1l_017 m3c_010 m2d_015 m1n_018 m2s_000 m1l_016 m4c_053 m1f_027 m2s_002 m3c_011 m4c_052 m1y_031 m3x_029 m1f_024 m1p_009",
2:"m4c_052 m1n_018 m4c_051 m3x_024 m1l_017 m1k_029 m4c_054 m1l_013 m1l_014 m3x_026 m2s_003 m4f_055 m1k_028 m1l_015 m3c_010 m2d_015 m1y_031 m1f_027",
3:"m2w_032 m2v_018 m2w_033 m2v_026 m6f_033 m6u_049 m2v_019 m6f_032 m4p_029 m2w_034 m6f_035 m1n_019 m2v_029 m4w_031 m2v_027 m2d_014 m2v_030 m2v_028",
4:"m1k_028 m6u_045 m1l_016 m4p_023 m6a_036 m4p_024 m4w_032 m4h_044 m4w_035 m4w_034 m4h_046 m4p_025 m1k_029 m6a_037 m1p_002 m3x_030 m3x_027",
5:"m6t_001 m6t_004 m6g_018 m6q_012 m6b_010 m3b_015 m6t_007 m6r_020 m6r_021 m6t_002 m6r_022 m6t_006 m6g_016 m6t_000 m3b_014 m6t_003 m6r_023 m6t_005 m6g_017",
6:"m4r_003 m4r_006 m4n_019 m3m_020 m4r_000 m4r_004 m4r_012 m6p_030 m4r_001 m4n_021 m4r_008 m4r_013 m4r_005 m4r_007 m6p_029 m4r_009 m4r_010 m4r_002",
7:"m2s_005 m3c_013 m2s_003 m3x_028 m1n_020 m2d_015 m3x_025 m1l_013 m3c_011 m2s_000 m3x_031 m1f_027 m3x_032 m4c_053 m2s_002 m1p_005 m3c_010 m2s_001",
8:"m6u_045 m4f_056 m3a_017 m1l_014 m4p_024 m6a_040 m4p_023 m6a_037 m1y_031 m1l_015 m6e_041 m4p_025 m3a_018 m4c_053 m1p_000 m1p_003 m1p_001 m4f_055",
9:"m2v_018 m2s_001 m2v_019 m4w_031 m2v_027 m1c_022 m3a_018 m2v_029 m1p_002 m2d_014 m2v_026 m1p_007 m2v_028 m3a_017 m1p_006 m2v_030 m1p_008 m4f_056",
10:"m1f_026 m1c_022 m2v_027 m1p_009 m3h_006 m3h_000 m1p_010 m3h_001 m4f_055 m3h_004 m1p_012 m3h_008 m3h_002 m1p_002 m3h_007 m1p_011 m2v_019 m1f_025",
11:"m5c_006 m2p_042 m2p_041 m1l_016 m5c_005 m1l_013 m5d_004 m2v_030 m4w_031 m3h_006 m1p_007 m5l_018 m5q_022 m5q_023 m1p_008 m3h_008 m2v_018 m1p_004",
12:"m5z_000 m1p_006 m5z_003 m3l_023 m5z_002 m3l_021 m1c_022 m1p_000 m3l_022 m1p_011 m2d_014 m1p_003 m3x_033 m1p_001 m2v_018 m1n_020 m1f_025 m3c_012 m2d_015"}
src={}
for sj in glob.glob('raw/*/sources.json'):
    st=sj.split('/')[1]
    for x in json.load(open(sj)): x['asset_set']=st; src[x['file']]=x
os.makedirs('img',exist_ok=True); out={}; used=[]
for n,s in C.items():
    l=[f+'.jpg' for f in s.split()]; assert len(set(l))==len(l),n
    for f in l: assert f in src,(n,f)
    out[str(n)]=l
for f in sorted({f for v in out.values() for f in v}):
    x=src[f]; p=f"raw/{x['asset_set']}/img/{f}"
    if not os.path.exists('img/'+f):
        im=Image.open(p).convert('RGB'); im.thumbnail((3000,3000),Image.LANCZOS); im.save('img/'+f,quality=92)
        x['w2'],x['h2']=im.size
    used.append(x)
json.dump(out,open('ch_imgs.json','w'),indent=1); json.dump(used,open('image_sources.json','w'),indent=1)
print({n:len(v) for n,v in out.items()}, len(used))
small=[(x['file'],x['width'],x['height']) for x in used if min(x['width'],x['height'])<1300]
print('short side <1300:',small)
