import json, sys, os
sys.path.insert(0,'/home/claude/lamp11/tools')
import anim, maps9 as maps
B='/home/claude/lamp11'
ch={int(k):v for k,v in json.load(open(B+'/ch_imgs.json')).items()}
titles={n:open(f'{B}/script/ch{n:02d}.txt').readline().split(':',1)[1].strip() for n in range(1,13)}
I=lambda f: B+'/img/'+f
os.makedirs(B+'/anim',exist_ok=True)
anim.title_card(B+'/anim/title.mp4','LAMPLIGHT SCRIPTURE','The Psalms','Songs of rest and quiet trust','Bible stories for sleep  ·  AI-generated narration',I('hd_013.jpg')); print('title',flush=True)
for n in range(2,13): anim.chapter_card(f'{B}/anim/ch{n:02d}.mp4',n,titles[n],I(ch[n][0])); print('card',n,flush=True)
Q=[('q2',['“In peace I will both lay myself down and sleep,','for you, the Lord alone, make me live in safety.”'],'Psalm 4:8 (World English Bible)','cf_009.jpg'),
('q3',['“He makes me lie down in green pastures.','He leads me beside still waters.”'],'Psalm 23:2 (World English Bible)','ms_033.jpg'),
('q4',['“When I consider your heavens,','the work of your fingers,','the moon and the stars…”'],'Psalm 8:3 (World English Bible)','vg_014.jpg'),
('q6',['“He who keeps Israel','will neither slumber nor sleep.”'],'Psalm 121:4 (World English Bible)','dj_017.jpg'),
('q8',['“Be still,','and know that I am God.”'],'Psalm 46:10 (World English Bible)','il_062.jpg'),
('q11',['“My soul longs for the Lord','more than watchmen long for the morning.”'],'Psalm 130:6 (World English Bible)','gb_053.jpg'),
('q12',['“The night shines as the day.','The darkness is like light to you.”'],'Psalm 139:12 (World English Bible)','cf_007.jpg')]
for name,lines,attr,img in Q: anim.quote_card(f'{B}/anim/{name}.mp4',lines,attr,I(img)); print(name,flush=True)
maps.m1(B+'/anim/map1.mp4',secs=20.0); print('map1',flush=True)
maps.m2(B+'/anim/map2.mp4',secs=20.0); print('all done',flush=True)
