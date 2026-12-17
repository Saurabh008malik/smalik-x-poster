import json, sys, os
sys.path.insert(0,'/home/claude/lamp13/tools')
import anim, maps12 as maps
B='/home/claude/lamp13'
ch={int(k):v for k,v in json.load(open(B+'/ch_imgs.json')).items()}
titles={n:open(f'{B}/draft/ch{n:02d}.txt').readline().split(':',1)[1].strip() for n in range(1,13)}
I=lambda f: B+'/img/'+f
os.makedirs(B+'/anim',exist_ok=True)
anim.title_card(B+'/anim/title.mp4','LAMPLIGHT SCRIPTURE','Solomon','Wisdom, the Temple, and a Time for Everything','Bible stories for sleep  ·  AI-generated narration',I('sol8_vq_000.jpg')); print('title',flush=True)
for n in range(2,13): anim.chapter_card(f'{B}/anim/ch{n:02d}.mp4',n,titles[n],I(ch[n][0])); print('card',n,flush=True)
Q=[('q2',['“Give your servant therefore','an understanding heart…”'],'1 Kings 3:9 (World English Bible)','sol1_dr_001.jpg'),
('q3',['“…every man under his vine','and under his fig tree…”'],'1 Kings 4:25 (World English Bible)','sol9_og_012.jpg'),
('q5',['“…no hammer or ax or any tool of iron','was heard in the house','while it was under construction.”'],'1 Kings 6:7 (World English Bible)','sol8_tr_027.jpg'),
('q7',['“For he is good;','for his loving kindness endures forever!”'],'2 Chronicles 5:13 (World English Bible)','sol3_ak_007.jpg'),
('q8',['“Behold, not even half was told me!”'],'1 Kings 10:7 (World English Bible)','sol8_vq_001.jpg'),
('q9',['“When you lie down, you will not be afraid.','Yes, you will lie down,','and your sleep will be sweet.”'],'Proverbs 3:24 (World English Bible)','psalms3_cf_010.jpg'),
('q10',['“For, behold, the winter is past.','The rain is over and gone.','The flowers appear on the earth.”'],'Song of Songs 2:11-12 (World English Bible)','sol9_ab_004.jpg'),
('q12',['“For everything there is a season,','and a time for every purpose under heaven.”'],'Ecclesiastes 3:1 (World English Bible)','psalms3_tc_058.jpg'),
('q12b',['“…for he gives sleep','to his loved ones.”'],'Psalm 127:2 (World English Bible)','psalms3_cf_012.jpg')]
for name,lines,attr,img in Q: anim.quote_card(f'{B}/anim/{name}.mp4',lines,attr,I(img)); print(name,flush=True)
maps.m1(B+'/anim/map1.mp4',secs=20.0); print('map1',flush=True)
maps.m2(B+'/anim/map2.mp4',secs=20.0); print('all done',flush=True)
