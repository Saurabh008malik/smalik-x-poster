import json, sys, os
sys.path.insert(0,'/home/claude/lamp17/tools')
import anim, maps17
B='/home/claude/lamp17'
ch={int(k):v for k,v in json.load(open(B+'/ch_imgs.json')).items()}
titles={n:open(f'{B}/script/ch{n:02d}.txt').readline().split(':',1)[1].strip() for n in range(1,13)}
from quotes17 import QUOTES
I=lambda f: B+'/img/'+f
OP=json.load(open(B+'/opening.json'))   # {"title_bg": file, "quote_bg": file, "storm": file}
os.makedirs(B+'/anim',exist_ok=True)
anim.title_card(B+'/anim/title.mp4','LAMPLIGHT SCRIPTURE','Jonah','The Long Road to Nineveh','Bible stories for sleep  ·  AI-generated narration',I(OP['title_bg'])); print('title',flush=True)
anim.quote_card(B+'/anim/q1.mp4',['“…Jonah had gone down into the innermost','parts of the ship… and was fast asleep.”'],'Jonah 1:5 (World English Bible)',I(OP['quote_bg']),secs=12.0); print('q1',flush=True)
anim.storm_scene(B+'/anim/storm.mp4',I(OP['storm']),secs=16.0); print('storm',flush=True)
maps17.road_all(B+'/anim/map1.mp4'); maps17.road_joppa(B+'/anim/map2.mp4'); maps17.road_east(B+'/anim/map3.mp4'); print('maps',flush=True)
for n in range(2,13): anim.chapter_card(f'{B}/anim/ch{n:02d}.mp4',n,titles[n],I(ch[n][0])); print('card',n,flush=True)
W='(World English Bible)'
for name,(cn,lines,ref,img,needle) in QUOTES.items(): anim.quote_card(f'{B}/anim/{name}.mp4',lines,ref+' '+W,I(ch[cn][min(img,len(ch[cn])-1)])); print(name,flush=True)
print('all done',flush=True)
