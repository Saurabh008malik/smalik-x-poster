import json,os
C={
1:"w1m_053 x4a_004 x1m_011 x1l_003 x2r_010 x4g_002 w2v_016 w2v_019 x4l_000 w3b_011 w1p_001 w1p_003 w1p_008 w1p_012 w1p_017 w1p_018 w1p_042 w7g_013 w1p_035",
2:"w3b_012 x4g_002 x1l_003 w2v_019 x4l_000 w1m_053 w3f_024 w1p_019 w1p_020 w1p_021 w1p_022 w1p_023 w1p_024 w1p_026 w7g_014 w1p_005 w1p_009 x2r_010 w3n_020",
3:"x1a_000 w3f_023 w3n_020 w3b_000 w3f_025 w3f_024 x2r_010 w3b_011 w3b_012 w1p_025 w1p_029 w1p_030 w1p_032 w1p_033 w1p_034 w1p_036 x4g_002 w1p_037",
4:"w3b_003 w3b_005 w3b_007 w3b_011 w3b_012 w3b_000 w3f_024 w3f_025 w3n_020 x2r_010 w1p_038 w1p_039 w1p_040 w1p_041 w1p_043 w1p_044 w1p_002 w1p_004",
5:"w7m_009 w7m_011 x2j_008 w2v_018 w5g_056 w3s_048 w3s_050 w3s_052 w3s_054 w2v_016 w2v_019 x4l_000 w7m_002 w7m_004 w1m_045 w1m_050 w3f_024 w1m_053 w7m_006",
6:"w8t_000 w8t_001 w8l_002 w8l_003 w8l_004 w8l_005 w8l_006 w8l_009 w8c_010 w8c_011 w4c_027 w4c_031 w4c_033 w4c_034 w4c_030 w4b_039 w4b_040 w1p_015 w7m_001",
7:"w8r_018 w4r_043 w4r_044 w1p_025 w1p_029 w1p_034 w6b_020 w6b_021 w1p_007 w1p_010 w1p_013 w1p_014 w7g_015 w7g_017 w1p_036 w1p_015 w4c_031 w6d_009",
8:"w6l_000 w6l_001 w6l_003 w6d_011 w6d_013 w6d_014 w6d_015 w6d_016 w6s_008 w6d_009 w4t_000 w4t_001 w4t_002 w4t_003 w4p_005 w4p_006 w4p_007 w4p_008 w4p_010 w4p_011",
9:"w6b_017 w6b_018 w6f_032 w6g_025 w4v_012 w4v_014 w4v_016 w4v_019 w4v_020 w4v_021 w4v_023 w4v_024 w1p_026 w4v_026 w6m_028 w1m_045 w1p_022 w7g_018",
10:"w6f_033 w5y_016 w5y_017 w5y_018 w5y_019 w5y_022 w5c_000 w5c_004 w3s_048 w9n_008 w9n_013 w5f_052 w5f_053 w1p_015 w1p_004 w1p_042 w7g_013 x4l_000",
11:"w2v_015 w5s_034 w9j_015 w5i_037 w5i_038 w5i_040 w5i_041 w5i_042 w5i_046 w5i_047 w5i_049 w5g_060 w9p_003 w9p_004 w7g_015 w7g_017 w9f_000 w5g_054 w7m_006 w3s_054",
12:"x4l_000 w2v_016 w2v_018 w7g_018 w3s_050 w5g_056 x3d_003 x3d_005 x3d_007 x3l_020 w9t_005 w3m_046 x3t_012 x3t_014 x3t_016 x3d_009 x3a_021 w7m_011 w9t_006 x4g_002"}
have=set(os.listdir('/home/claude/gw/imgt'))
out={}
for n,s in C.items():
    l=[f+'.jpg' for f in s.split()]
    miss=[f for f in l if f not in have]; assert not miss,(n,miss)
    assert len(set(l))==len(l),n
    out[str(n)]=l
json.dump(out,open('/home/claude/gw/ch_imgs.json','w'),indent=1)
print({n:len(v) for n,v in out.items()}, len({f for v in out.values() for f in v}))
