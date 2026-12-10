import json, os, sys
sys.path.insert(0,'/home/claude/lamp11/tools')
from autocrop import crop
from PIL import Image
B='/home/claude/lamp11'
src={}
for d in ('elijah1','elijah2','elijah3','elijah_shorts'):
    for s in json.load(open(f'{B}/raw/{d}/sources.json')): src[s['file'][:-4]]=(d,s)
shorts_titles=set()
for i in range(1,5):
    for p in json.load(open(f'{B}/shorts/s{i}.json'))['images']:
        k=os.path.basename(p)[:-4]; shorts_titles.add(src[k][1]['title'])
C={
1:"ah_087:E s1eli_008:E sm_047:P sm_044:S sm_046:S sm_048:S sm_049:P sm_051:P sm_053:P dr_107 dr_106 ah_089:E nb_018 sd_126 jv_055:P dr_085 dr_100 dr_096 ea_066:E ep_057 ah_097 jv_057:S dr_097",
2:"rv_145 rv_146:E rv_147:E rv_148:E rv_149:E rv_150:E rv_151:E rv_152:E rv_144 ep_026 ep_034 ep_049 ea_063:E ep_059 ep_053 ep_028 dr_089 ks_132 ks_133 jr_023:P dr_093",
3:"ep_035 ep_037 ep_031 wz_154 wz_155 wz_158:E wz_160:E wz_161:E wz_162 wz_163:E wz_164:E wz_165:E ed_011 ep_049 dr_085 dr_100 dr_101 dr_096 mc_000:P mc_008:S",
4:"ee_023 ob_044:E ah_087:E dr_089 sm_050:S sm_044:S sm_047:P jv_056:S jv_058:P ks_129 ks_130 ks_134 dr_093 dr_106 dr_107 ah_089:E ah_096 ob_043:E ea_066:E ep_057 dr_095",
5:"cb_001:E cb_000:E cb_003:E ca_015 mc_002:S mc_004:S mc_006:S mc_008:S mc_010:P mc_012:P ca_016 ks_129 ks_130 jv_056:S jv_057:S jv_058:P dr_097 mc_000:P ah_087:E ob_043:E ep_057 ks_132 ks_133 ks_134",
6:"ep_030 mc_012:P mc_006:S mc_000:P mc_010:P mc_008:S ca_015 jv_055:P jv_056:S jv_057:S jv_058:P dr_097 ks_129 ks_130 ca_016 dr_100 dr_085 mc_002:S",
7:"ed_010 ed_000:F ep_032 ep_047 ep_051:F ep_028 ep_053 bs_112:S bs_113:S bs_115:S bs_118:S sd_120 sd_122 sd_127 si_034:S dr_105 hc_041:E sd_123 sd_125",
8:"hc_039:E ea_069:E si_032:S si_036:P si_043:P fr_048 fr_053:E fr_049 sd_125 sd_123 sd_120 dr_105 ep_053 ea_066:E ob_043:E hc_041:E sd_122 si_034:S dr_095 bs_113:S",
9:"nb_018 nb_013:E nb_011:E ah_096 ah_097 el_079:E jv_055:P jv_058:P su_027:P su_029:P sm_050:S ks_134 ah_089:E jr_017:P dr_107 sm_047:P ks_133 jv_056:S dr_106",
10:"ed_013 cf_134:E cf_136:E cf_139:E cf_140:E cf_141:E cf_133:E ep_045 ea_069:E jr_017:P jr_019:P jr_022:S jr_024:P jr_025:S jr_028:S jr_029:P jr_030:P dr_087 dr_093 ob_043:E jr_023:P dr_089",
11:"jf_076:F jf_077:P jf_080:S jf_082:S dr_087 wo_019:E wo_022:E wo_023:E wo_024:E el_074 sh_127:E sh_128 sh_129:E sh_130:F sh_131 su_027:P su_029:P su_031:S ca_016 el_079:E jr_017:P mc_006:S jr_019:P dr_093 ks_129",
12:"na_035 el_077 nm_112:E nm_113 dm_072:P jr_019:P jr_022:S jr_024:P jr_029:P jr_030:P el_080 ep_033 cf_140:E ed_013 ea_069:E rv_145 ep_037 mc_012:P si_036:P ep_026 sh_128 ep_047 wz_154 ks_133 dr_093 ks_132",
}
MAN={'ep_030':(.15,.2,.85,.76),'mc_000':(.05,.22,.95,.87),'mc_010':(.05,.2,.95,.94),'jf_077':(.04,.05,.96,.88),'su_027':(.04,.05,.96,.88)}
os.makedirs(B+'/img',exist_ok=True); used=set(); ch={}; small=[]
for n,s in C.items():
    lst=[]
    for tok in s.split():
        k,_,m=tok.partition(':'); d,meta=src[k]
        assert meta['title'] not in shorts_titles, ('in shorts',k)
        fn=k+'.jpg'; p=f'{B}/raw/{d}/img/{meta["file"]}'; o=B+'/img/'+fn
        if not os.path.exists(o):
            im=Image.open(p).convert('RGB'); w,h=im.size
            if k in MAN: a,b_,c,e=MAN[k]; im.crop((int(a*w),int(b_*h),int(c*w),int(e*h))).save(o,quality=92)
            elif m=='E': crop(p,o)
            elif m=='S': im.crop((int(.05*w),int(.08*h),int(.47*w),int(.94*h))).save(o,quality=92)
            elif m=='P': im.crop((int(.05*w),int(.06*h),int(.95*w),int(.94*h))).save(o,quality=92)
            elif m=='F': im.crop((int(.07*w),int(.07*h),int(.93*w),int(.93*h))).save(o,quality=92)
            else: im.save(o,quality=92)
        sz=Image.open(o).size
        if min(sz)<1300: small.append((k,sz))
        assert fn not in lst, ('dup in chapter',n,k)
        lst.append(fn); used.add(k)
    ch[str(n)]=lst; print(n,len(lst),flush=True)
json.dump(ch,open(B+'/ch_imgs.json','w'),indent=1)
sources=[dict(src[k][1],file=k+'.jpg') for k in sorted(used)]
json.dump(sources,open(B+'/img/sources.json','w'),indent=1); json.dump(sources,open(B+'/image_sources.json','w'),indent=1)
print(len(used),'images; small:',small)
