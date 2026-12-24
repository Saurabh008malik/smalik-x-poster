import json, sys, os
sys.path.insert(0,'/home/claude/lamp15/tools')
import anim, maps15 as maps
B='/home/claude/lamp15'
ch={int(k):v for k,v in json.load(open(B+'/ch_imgs.json')).items()}
titles={n:open(f'{B}/draft/ch{n:02d}.txt').readline().split(':',1)[1].strip() for n in range(1,13)}
TITLE='john1_se_000.jpg'
from quotes15 import QUOTES
I=lambda f: B+'/img/'+f
os.makedirs(B+'/anim',exist_ok=True)
anim.title_card(B+'/anim/title.mp4','LAMPLIGHT SCRIPTURE','The Gospel of John','The Word, a Wedding, and the Light of the World','Bible stories for sleep  ·  AI-generated narration',I(TITLE)); print('title',flush=True)
for n in range(2,13): anim.chapter_card(f'{B}/anim/ch{n:02d}.mp4',n,titles[n],I(ch[n][0])); print('card',n,flush=True)
W='(World English Bible)'
for name,(cn,lines,ref,img) in QUOTES.items(): anim.quote_card(f'{B}/anim/{name}.mp4',lines,ref+' '+W,I(ch[cn][img])); print(name,flush=True)
maps.m1(B+'/anim/map1.mp4',secs=20.0); print('map1',flush=True)
maps.m2(B+'/anim/map2.mp4',secs=20.0); print('all done',flush=True)
