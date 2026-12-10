import sys
sys.path.insert(0,'/home/claude/lamp11/tools'); from prep_shorts import prep
M={'r28bul_047':'u','r26carn_017':'u'}
for k in "r26carn_017 r27for_026 r27cup_027 r27cup_029 r27cup_028 r27cup_032 r28bul_042 r28bul_045 r28pd_051 r28pd_053 r28bul_047 r28pd_050".split():
    prep(k,f'/home/claude/remake/img/{k}.jpg',M.get(k,'n')); print(k,flush=True)
