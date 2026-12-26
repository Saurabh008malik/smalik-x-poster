import json,os,glob
from PIL import Image, PngImagePlugin
PngImagePlugin.MAX_TEXT_CHUNK=100*1024*1024; Image.MAX_IMAGE_PIXELS=None
C={
1:"g6p_029 g9d_001 g10t_087 g4f_000 g1k_035 g10t_088 g9d_005 g10t_090 g4t_018 g10t_089 g9t_000 g4f_003 g10t_091 g7z_000 g4f_005 g4f_001 g1p_000",
2:"g7z_000 g4f_002 g4f_006 g9f_013 g4u_013 g3c_000 g6p_026 g6p_027 g9d_004 g9d_002 g10r_081 g4u_014 g10l_086 g5h_000 g9d_006 g1a_029 g7z_010 g4u_015",
3:"g10l_082 g10l_083 g7z_011 g7z_003 g1p_002 g9d_001 g9t_000 g6p_029 g1a_016 g1a_024 g10l_084 g6d_044 g9d_003 g4f_000 g10r_079 g4t_018 g3d_001 g1p_006",
4:"g3d_001 g6d_041 g6d_042 g9s_010 g6d_043 g6d_045 g9s_008 g3v_002 g3r_024 g3v_003 g7b_033 g2s_017 g3v_005 g1a_030 g3m_022 g3v_006 g7v_012 g6d_046 g10t_092",
5:"g6d_046 g1a_017 g10r_078 g8n_058 g8n_056 g2n_008 g8c_015 g2k_001 g2k_002 g5h_000 g8x_055 g2n_012 g10r_081 g6d_041 g2s_017 g1p_005 g8k_004 g2k_000",
6:"g6e_051 g3m_014 g1k_036 g3m_016 g7v_015 g3m_021 g7v_016 g7b_034 g7g_023 g2v_013 g3m_023 g7g_024 g10f_019 g1s_009 g10f_018 g8c_011 g10m_002 g10f_017 g6e_049",
7:"g10w_057 g10p_069 g5u_014 g10w_060 g5u_017 g10p_067 g10c_031 g1s_009 g10e_037 g10i_043 g10j_022 g10j_029 g10c_030 g2k_000 g1a_020 g10w_059 g10j_026 g5u_015",
8:"g8m_026 g7z_000 g8m_027 g4f_002 g10s_052 g10s_051 g10v_053 g8v_052 g4d_024 g4d_026 g4d_025 g4m_022 g4d_029 g1a_026 g4m_023 g8f_033 g2v_013 g4f_006",
9:"g8r_050 g8r_048 g10u_071 g8r_049 g10u_073 g5m_006 g8r_051 g10u_072 g2l_021 g2l_022 g2l_023 g4u_014 g8b_035 g8b_036 g4d_024 g8b_037 g4m_022 g1t_034",
10:"g8x_054 g8u_019 g4f_000 g5h_000 g8u_016 g5d_001 g6d_046 g4u_014 g5d_002 g8u_020 g8f_028 g7z_009 g6m_015 g5d_004 g4f_003 g10r_079 g8u_021 g8m_027",
11:"g4d_026 g4t_018 g4d_024 g6r_010 g4d_029 g4m_022 g6t_008 g8u_019 g1a_011 g4m_023 g9f_013 g4f_000 g4u_015 g1t_033 g10f_019 g4d_025 g6t_009 g6a_021",
12:"g1t_034 g6m_014 g5n_005 g6m_012 g6m_013 g2v_014 g8t_046 g8t_047 g6e_050 g6s_002 g8t_044 g6c_039 g6v_034 g6c_037 g6v_035 g1t_032 g10g_096 g10e_037 g10i_043 g10w_059"}
EXCL={'s1v_000','s1v_001','s1v_002','s1v_003','g10c_032','g10j_023','g10j_025','s2b_007','s2b_008','g6b_000','g6b_001','g3m_018','s2d_004','g3r_025','g3r_026','g3v_009','s3m_001','s3m_002','s3m_004','g10p_066','s3o_005','s3o_006','s4f_007'}
src={}
for sj in glob.glob('raw/*/sources.json'):
    st=sj.split('/')[1]
    for x in json.load(open(sj)): x['asset_set']=st; src[x['file']]=x
os.makedirs('imgt',exist_ok=True); out={}; used=[]
for n,s in C.items():
    l=[f+'.jpg' for f in s.split()]; assert len(set(l))==len(l),n
    for f in l: assert f in src,(n,f); assert f[:-4] not in EXCL,f
    out[str(n)]=l
for f in sorted({f for v in out.values() for f in v}):
    x=src[f]; p=f"raw/{x['asset_set']}/img/{f}"
    if not os.path.exists('imgt/'+f):
        im=Image.open(p).convert('RGB'); im.thumbnail((3000,3000),Image.LANCZOS); im.save('imgt/'+f,quality=92)
    im=Image.open('imgt/'+f); x['w2'],x['h2']=im.size
    used.append(x)
json.dump(out,open('ch_imgs.json','w'),indent=1); json.dump(used,open('image_sources.json','w'),indent=1)
print({n:len(v) for n,v in out.items()}, len(used))
small=[(x['file'],x['w2'],x['h2']) for x in used if min(x['w2'],x['h2'])<1200]
print('short side <1200:',small)
