import json, sys, os
sys.path.insert(0,'/home/claude/lamp11/tools')
import anim, maps11 as maps
B='/home/claude/lamp11'
ch={int(k):v for k,v in json.load(open(B+'/ch_imgs.json')).items()}
titles={n:open(f'{B}/draft/ch{n:02d}.txt').readline().split(':',1)[1].strip() for n in range(1,13)}
I=lambda f: B+'/img/'+f
os.makedirs(B+'/anim',exist_ok=True)
anim.title_card(B+'/anim/title.mp4','LAMPLIGHT SCRIPTURE','Isaiah','Comfort, my people','Bible stories for sleep  ·  AI-generated narration',I('gd_035.jpg')); print('title',flush=True)
for n in range(2,13): anim.chapter_card(f'{B}/anim/ch{n:02d}.mp4',n,titles[n],I(ch[n][0])); print('card',n,flush=True)
Q=[('q2',['“Holy, holy, holy, is the Lord of Armies!','The whole earth is full of his glory!”'],'Isaiah 6:3 (World English Bible)','mi_028.jpg'),
('q4',['“The people who walked in darkness','have seen a great light.”'],'Isaiah 9:2 (World English Bible)','dm_038.jpg'),
('q5',['“The wolf will live with the lamb,','and the leopard will lie down with the young goat.”'],'Isaiah 11:6 (World English Bible)','pk_008.jpg'),
('q8',['“Comfort, comfort my people,”','says your God.'],'Isaiah 40:1 (World English Bible)','sh_016.jpg'),
('q9',['“They will mount up with wings like eagles.','They will run, and not be weary.','They will walk, and not faint.”'],'Isaiah 40:31 (World English Bible)','jm_036.jpg'),
('q10',['“How beautiful on the mountains','are the feet of him who brings good news…”'],'Isaiah 52:7 (World English Bible)','jm_031.jpg'),
('q11',['“Arise, shine; for your light has come,','and the Lord’s glory has risen on you.”'],'Isaiah 60:1 (World English Bible)','jm_035.jpg'),
('q12',['“You will keep whoever’s mind is steadfast','in perfect peace, because he trusts in you.”'],'Isaiah 26:3 (World English Bible)','qu_028.jpg')]
for name,lines,attr,img in Q: anim.quote_card(f'{B}/anim/{name}.mp4',lines,attr,I(img)); print(name,flush=True)
maps.m1(B+'/anim/map1.mp4',secs=20.0); print('map1',flush=True)
maps.m2(B+'/anim/map2.mp4',secs=20.0); print('all done',flush=True)
