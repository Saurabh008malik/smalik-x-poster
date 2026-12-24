import json
B='/home/claude/lamp15'; c=json.load(open(B+'/ch_imgs.json'))
def order(n,first):
    L=c[str(n)]; f=[x for x in first if x in L]; c[str(n)]=f+[x for x in L if x not in f]
order(12,['jac2_jl_007.jpg','sol9_ab_004.jpg','sol9_og_012.jpg','jac7_dr_008.jpg','jac4_rt_027.jpg','jac4_rt_028.jpg','jac4_rt_030.jpg','jac4_rt_031.jpg','jac4_rt_033.jpg','jac4_rt_035.jpg','jac5_hb_006.jpg','jac5_hb_008.jpg','jac1_tj_022.jpg','jac1_tj_010.jpg','jac7_bm_000.jpg','jac7_bm_002.jpg','jac7_bm_003.jpg','jac7_bm_006.jpg'])
L=c['10']; first=[x for x in L if 'ep_023' in x or 'jj_024' in x or 'cc_001' in x or 'zq_' in x]
c['10']=first+[x for x in L if x not in first]
L=c['9']; c['9']=[x for x in L if x not in ('jac7_rh_024.jpg','jac7_lc_019.jpg')]; i=c['9'].index('jac4_jb_006.jpg')+1
c['9'][i:i]=['jac7_rh_024.jpg']; c['9'].insert(i+3,'jac7_lc_019.jpg')
json.dump(c,open(B+'/ch_imgs.json','w'),indent=1); print(c['10'][:8],c['9'])
c['9']=['jac4_jj_024.jpg','jac6_ep_022.jpg','psalms3_tc_058.jpg','psalms3_tc_060.jpg','psalms3_sh_046.jpg','psalms3_ab_056.jpg','psalms3_cf_010.jpg','jac4_jb_000.jpg','jac4_jb_001.jpg','jac4_jb_004.jpg','jac4_jb_006.jpg','jac7_rh_024.jpg','jac4_jb_005.jpg','psalms3_am_024.jpg','psalms3_cj_042.jpg','jac7_lc_019.jpg','jac4_jb_010.jpg','jac4_jb_007.jpg','psalms3_tc_059.jpg','psalms3_tc_061.jpg','psalms3_ab_057.jpg','psalms3_cf_005.jpg','psalms3_ak_018.jpg','psalms3_cf_008.jpg','psalms3_vg_014.jpg']
import os
assert all(os.path.exists(B+'/img/'+f) for f in c['9'])
json.dump(c,open(B+'/ch_imgs.json','w'),indent=1); print('ok9')
