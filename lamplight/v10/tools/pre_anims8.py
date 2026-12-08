import json, sys
sys.path.insert(0,'/home/claude/lamp10/tools')
import anim, maps8 as maps
B='/home/claude/lamp10'
ch={int(k):v for k,v in json.load(open(B+'/ch_imgs.json')).items()}
titles={n:open(f'{B}/script/ch{n:02d}.txt').readline().split(':',1)[1].strip() for n in range(1,13)}
I=lambda f: B+'/img/'+f
import os; os.makedirs(B+'/anim',exist_ok=True)
anim.title_card(B+'/anim/title.mp4','LAMPLIGHT SCRIPTURE','Elijah and Elisha','Fire on the mountain and a still small voice','Bible stories for sleep  ·  AI-generated narration',I('ep_045.jpg')); print('title',flush=True)
for n in range(2,13): anim.chapter_card(f'{B}/anim/ch{n:02d}.mp4',n,titles[n],I(ch[n][0])); print('card',n,flush=True)
Q=[('q5',['“The Lord, he is God!','The Lord, he is God!”'],'1 Kings 18:39 (World English Bible)','cb_001.jpg'),
('q6',['“Behold, a small cloud, like a man’s hand,','is rising out of the sea.”'],'1 Kings 18:44 (World English Bible)','mc_012.jpg'),
('q7',['“Arise and eat,','because the journey is too great for you.”'],'1 Kings 19:7 (World English Bible)','ed_010.jpg'),
('q8',['“After the fire,','there was a still small voice.”'],'1 Kings 19:12 (World English Bible)','hc_039.jpg'),
('q10',['“My father, my father,','the chariots of Israel and its horsemen!”'],'2 Kings 2:12 (World English Bible)','ed_013.jpg'),
('q11',['“A bed, a table, a chair,','and a lamp stand.”'],'2 Kings 4:10 (World English Bible)','sh_128.jpg')]
for name,lines,attr,img in Q: anim.quote_card(f'{B}/anim/{name}.mp4',lines,attr,I(img)); print(name,flush=True)
maps.m1(B+'/anim/map1.mp4',secs=22.0); print('map1',flush=True)
maps.m2(B+'/anim/map2.mp4',secs=20.0); print('all done',flush=True)
