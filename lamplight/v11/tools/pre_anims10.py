import json, sys, os
sys.path.insert(0,'/home/claude/lamp11/tools')
import anim, maps10 as maps
B='/home/claude/lamp11'
ch={int(k):v for k,v in json.load(open(B+'/ch_imgs.json')).items()}
titles={n:open(f'{B}/draft/ch{n:02d}.txt').readline().split(':',1)[1].strip() for n in range(1,13)}
I=lambda f: B+'/img/'+f
os.makedirs(B+'/anim',exist_ok=True)
anim.title_card(B+'/anim/title.mp4','LAMPLIGHT SCRIPTURE','The Parables of Jesus','Stories told by the lake','Bible stories for sleep  ·  AI-generated narration',I('gl_004.jpg')); print('title',flush=True)
for n in range(2,13): anim.chapter_card(f'{B}/anim/ch{n:02d}.mp4',n,titles[n],I(ch[n][0])); print('card',n,flush=True)
Q=[('q2',['“Others fell on good soil, and yielded fruit:','some one hundred times as much,','some sixty, and some thirty.”'],'Matthew 13:8 (World English Bible)','wf_044.jpg'),
('q3',['“…and should sleep and rise night and day,','and the seed should spring up and grow,','though he doesn’t know how.”'],'Mark 4:27 (World English Bible)','wf_048.jpg'),
('q4',['“But a certain Samaritan, as he traveled,','came where he was. When he saw him,','he was moved with compassion.”'],'Luke 10:33 (World English Bible)','gd_037.jpg'),
('q5',['“Rejoice with me,','for I have found my sheep which was lost!”'],'Luke 15:6 (World English Bible)','sp_016.jpg'),
('q6',['“But while he was still far off, his father saw him,','and was moved with compassion, and ran,','and fell on his neck, and kissed him.”'],'Luke 15:20 (World English Bible)','pd_023.jpg'),
('q7',['“Consider the lilies of the field,','how they grow.”'],'Matthew 6:28 (World English Bible)','an_061.jpg'),
('q11',['“Behold! The bridegroom is coming!','Come out to meet him!”'],'Matthew 25:6 (World English Bible)','lp_060.jpg'),
('q12',['“Come to me, all you who labor and are heavily burdened,','and I will give you rest.”'],'Matthew 11:28 (World English Bible)','sg_006.jpg')]
for name,lines,attr,img in Q: anim.quote_card(f'{B}/anim/{name}.mp4',lines,attr,I(img)); print(name,flush=True)
maps.m1(B+'/anim/map1.mp4',secs=20.0); print('map1',flush=True)
maps.m2(B+'/anim/map2.mp4',secs=20.0); print('all done',flush=True)
