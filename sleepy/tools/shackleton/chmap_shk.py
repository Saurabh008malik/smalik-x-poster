import json,os,glob,sys
sys.path.insert(0,'/home/claude/shk/tools')
from autocrop import crop_plate
from PIL import Image, PngImagePlugin
PngImagePlugin.MAX_TEXT_CHUNK=100*1024*1024; Image.MAX_IMAGE_PIXELS=None
C={
1:"k1e_016 k1h_024 k1e_005 kb_015 k1h_023 k1e_000 k4f_009 k1e_018 k1e_009 kb_056 k1e_013 k4a_025 k8i_029 kc_061 k1e_015 kb_007",
2:"k5k_000 k9a_004 k9a_005 k5d_010 k9d_007 k9d_008 k5d_009 k9t_012 k5s_012 k5c_016 k5c_015 k2s_007 k4i_023 k9p_022 k5d_011",
3:"k9u_015 k2s_010 k8d_001 k2s_011 k8p_014 k8p_019 k2d_096 k5m_027 k5e_033 k5e_034 k5e_036 k5e_035 k8p_010 k5r_041 k5r_042 k8p_015 k8p_003",
4:"k2n_044 k2s_008 k2x_070 k2x_065 k2n_046 k2x_089 k2x_075 k2s_036 k2s_025 k2s_027 k2x_071 k2s_037 k2s_020 k2s_032 k2x_069 k2s_029 k2x_066 k2s_014 k2s_002 k2s_026 k2x_093 k2s_009",
5:"k2s_003 kd_093 k6p_020 k2s_034 kb_035 k1e_006 k6a_010 k6a_011 k4c_000 k4i_016 k4i_018 k2s_005 k1e_021",
6:"k1e_014 k5h_024 k5p_017 k5b_019 kd_077 k3f_046 k3f_047 k3c_049 k3f_045 k3g_013 k3g_018 k3w_033 k3s_035 k3s_036 kb_027",
7:"kb_003 k1e_004 kb_006 kb_009 k1e_008 kb_037 kc_062 k1e_007 k4i_013 k3f_043 k4p_035 kd_074 k4p_036 kb_048 k1e_020 kd_070",
8:"k1e_002 kb_053 kb_010 kb_012 kb_013 kb_011 kb_036 kb_045 kd_065 kd_068 kb_034 kb_008 k4a_024 kd_066 kb_049 kd_072 k1e_019",
9:"kb_014 kb_016 kb_017 k1e_003 k1e_017 kb_018 kb_019 kb_020 kb_021 kb_022 k7g_028 kb_052 kb_058 kb_059 kb_057 kb_044 kb_046 kb_054 k7c_016",
10:"kb_002 kb_023 k7c_017 kb_047 kb_051 k4i_012 kb_024 kb_025 kb_026 kb_029 ke_107 kb_033 k6p_018 k8h_049 ke_108",
11:"kb_001 k3e_001 ke_115 k4i_014 k4i_020 k6p_027 k3c_050 k3g_016 k3s_037 k3s_038 k3w_034 kb_041 k8m_043 k8m_044 k5r_040 k4i_021 k3g_018 k3f_046",
12:"kb_032 ke_106 ke_110 ke_111 ke_112 kb_030 kb_031 k9p_019 k9p_020 kb_028 k3y_039 k6q_000 k6q_001 k2s_000 k3w_033 k3s_035 k6s_014 k4a_025 k1e_014 k6p_020"}
EXCL=set('k2n_052 k2s_018 k1e_001 k1e_010 k1e_011 k1e_012 k7e_024 k3g_017 k3g_021 k3g_019'.split())
src={}
for sj in glob.glob('raw/*/sources.json'):
    st=sj.split('/')[1]
    for x in json.load(open(sj)): x['asset_set']=st; src[x['file']]=x
os.makedirs('imgt',exist_ok=True); out={}; used=[]
for n,s in C.items():
    l=[f+'.jpg' for f in s.split()]; assert len(set(l))==len(l),n
    for f in l: assert f in src,(n,f); assert f[:-4] not in EXCL,f; assert not f.startswith(('sa','sb','sd')),f
    out[str(n)]=l
for f in sorted({f for v in out.values() for f in v}):
    x=src[f]; p=f"raw/{x['asset_set']}/img/{f}"
    im=Image.open(p).convert('RGB'); im=crop_plate(im) if f!='kb_041.jpg' else im; im.thumbnail((3000,3000),Image.LANCZOS); im.save('imgt/'+f,quality=92)
    x['w2'],x['h2']=im.size; used.append(x)
json.dump(out,open('ch_imgs.json','w'),indent=1); json.dump(used,open('image_sources.json','w'),indent=1)
print({n:len(v) for n,v in out.items()}, len(used))
print('short side <1100:',[(x['file'],x['w2'],x['h2']) for x in used if min(x['w2'],x['h2'])<1100])
