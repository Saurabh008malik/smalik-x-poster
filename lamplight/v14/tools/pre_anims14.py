import json, sys, os
sys.path.insert(0,'/home/claude/lamp14/tools')
import anim, maps14 as maps
B='/home/claude/lamp14'
ch={int(k):v for k,v in json.load(open(B+'/ch_imgs.json')).items()}
titles={n:open(f'{B}/draft/ch{n:02d}.txt').readline().split(':',1)[1].strip() for n in range(1,13)}
I=lambda f: B+'/img/'+f
os.makedirs(B+'/anim',exist_ok=True)
anim.title_card(B+'/anim/title.mp4','LAMPLIGHT SCRIPTURE','Jacob','The Ladder, the Wrestling, and the Road Home','Bible stories for sleep  ·  AI-generated narration',I('jac2_jl_005.jpg')); print('title',flush=True)
for n in range(2,13): anim.chapter_card(f'{B}/anim/ch{n:02d}.mp4',n,titles[n],I(ch[n][0])); print('card',n,flush=True)
W='(World English Bible)'
Q=[('q3',['“For now the Lord has made room for us,','and we will be fruitful in the land.”'],'Genesis 26:22 '+W,'psalms3_tc_058.jpg'),
('q5',['“Behold, I am with you,','and will keep you, wherever you go…”'],'Genesis 28:15 '+W,'psalms3_cf_009.jpg'),
('q5b',['“Surely the Lord is in this place,','and I didn’t know it.”'],'Genesis 28:16 '+W,'psalms3_vg_014.jpg'),
('q6',['“Jacob served seven years for Rachel.','They seemed to him but a few days,','for the love he had for her.”'],'Genesis 29:20 '+W,'psalms3_am_025.jpg'),
('q7',['“This time will I praise the Lord.”'],'Genesis 29:35 '+W,'sol9_ab_005.jpg'),
('q9',['“…in the day the drought consumed me,','and the frost by night;','and my sleep fled from my eyes.”'],'Genesis 31:40 '+W,'psalms3_am_024.jpg'),
('q9b',['“The Lord watch between me and you,','when we are absent one from another.”'],'Genesis 31:49 '+W,'psalms3_tc_060.jpg'),
('q10',['“I won’t let you go,','unless you bless me.”'],'Genesis 32:26 '+W,'jac2_jw_033.jpg'),
('q11',['“…I will lead on gently,','according to the pace of the children…”'],'Genesis 33:14 '+W,'psalms3_cj_041.jpg'),
('q12',['“…the God who has fed me','all my life long to this day…”'],'Genesis 48:15 '+W,'psalms3_cf_012.jpg')]
for name,lines,attr,img in Q: anim.quote_card(f'{B}/anim/{name}.mp4',lines,attr,I(img)); print(name,flush=True)
maps.m1(B+'/anim/map1.mp4',secs=20.0); print('map1',flush=True)
maps.m2(B+'/anim/map2.mp4',secs=20.0); print('all done',flush=True)
