import json,os,glob
from PIL import Image, PngImagePlugin
PngImagePlugin.MAX_TEXT_CHUNK=100*1024*1024; Image.MAX_IMAGE_PIXELS=None
C={
1:"h3g_000 h3g_001 h5g_008 h2e_009 h7q_035 h2e_006 h5f_003 h5e_016 h2a_011 h3e_043 h3e_044 h3r_026 h5e_015 h2e_002 h2s_019 h2s_021 h7a_053 h5s_041 h5s_043 h5l_018 h5l_021 h3g_002",
2:"h2e_007 h7h_104 h2e_005 h6t_022 h6t_025 h4m_025 h4m_024 h5l_022 h2a_010 h7a_055 h5g_013 h3r_023 h3r_024 h6r_015 h5l_023 h2m_012 h2m_013 h2s_020 h6t_026 h5g_010 h2m_016",
3:"h7a_056 h1a_001 h7a_059 h1a_002 h4j_039 h7p_014 h7q_043 h6x_019 h7q_031 h4d_006 h4d_009 h4d_007 h7b_101 h7q_027 h4d_013 h4d_002 h3r_024 h6r_015 h4b_015 h1a_000",
4:"h3d_029 h3d_027 h3d_031 h3d_028 h3a_035 h3a_036 h3a_037 h3a_032 h5d_002 h3d_030 h4s_019 h4s_021 h4s_020 h4f_022 h7a_058 h7b_098 h7o_080 h7o_078 h3a_033 h3a_034",
5:"h7o_079 h3h_003 h3h_004 h3h_006 h3h_014 h3h_016 h3h_010 h7i_092 h7f_096 h2f_029 h2f_028 h7g_111 h2v_033 h7g_113 h5d_001 h6s_033 h6s_034 h2v_032 h7q_044 h3h_012",
6:"h1b_007 h1b_005 h1b_010 h1b_003 h1b_006 h7p_019 h6a_032 h6h_008 h6h_009 h7p_007 h7p_009 h1a_000 h2v_031 h2v_034 h2v_035 h1b_009 h7p_020 h5s_042 h6x_021 h1a_002",
7:"h7o_078 h6l_014 h6m_002 h2m_015 h6u_007 h6u_006 h7q_033 h7m_085 h7m_083 h7n_086 h7n_087 h1b_004 h6t_024 h6x_020 h3r_025 h5g_009 h5g_012 h7e_094 h7p_016 h7p_008",
8:"h7p_002 h7q_044 h2m_014 h2m_013 h4d_001 h4d_000 h6t_022 h6t_025 h2s_023 h6k_010 h6k_011 h1a_001 h7m_084 h7p_005 h7p_006 h7p_011 h7q_028 h6t_026 h7s_062 h1b_008",
9:"h7s_063 h7s_061 h7s_064 h7i_089 h5r_032 h3h_008 h3h_009 h3h_013 h7x_106 h7x_108 h7x_107 h4d_004 h3h_007 h4g_034 h4g_036 h4g_037 h7w_045 h5f_006 h7p_018 h5r_034",
10:"h6g_027 h6g_029 h4r_016 h5f2_029 h5f2_031 h5r_033 h5r_036 h5r_035 h5f2_028 h4b_014 h4d_003 h4d_011 h4d_012 h4d_010 h7c_066 h7c_068 h7c_069 h5f2_027 h3r_023 h6h_009 h5r_037",
11:"h7m_081 h7p_010 h1h_011 h1h_014 h1h_012 h1h_016 h7n_087 h7r_073 h7r_075 h7r_074 h7r_077 h7e_095 h2f_027 h7x_109 h7q_025 h7p_024 h6b_000 h7p_022 h7q_042 h1h_015",
12:"h3d_030 h3a_033 h7q_040 h7p_001 h7p_015 h7p_017 h7p_021 h6x_019 h7q_029 h7q_032 h7n_086 h7x_110 h7q_041 h7q_026 h4g_036 h4g_034 h7p_023 h4g_037 h3g_002 h5g_011 h3g_001"}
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
