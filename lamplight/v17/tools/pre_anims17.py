import json, sys, os
sys.path.insert(0,'/home/claude/lamp17/tools')
import anim
B='/home/claude/lamp17'
ch={int(k):v for k,v in json.load(open(B+'/ch_imgs.json')).items()}
titles={n:open(f'{B}/script/ch{n:02d}.txt').readline().split(':',1)[1].strip() for n in range(1,13)}
from quotes16 import QUOTES
I=lambda f: B+'/img/'+f
os.makedirs(B+'/anim',exist_ok=True)
anim.title_card(B+'/anim/title.mp4','LAMPLIGHT SCRIPTURE','The Story of Samuel','A Lamp in the Temple and a Voice in the Night','Bible stories for sleep  ·  AI-generated narration',I('sam11_ti_005.jpg')); print('title',flush=True)
for n in range(2,13): anim.chapter_card(f'{B}/anim/ch{n:02d}.mp4',n,titles[n],I(ch[n][0])); print('card',n,flush=True)
W='(World English Bible)'
for name,(cn,lines,ref,img,needle) in QUOTES.items(): anim.quote_card(f'{B}/anim/{name}.mp4',lines,ref+' '+W,I(ch[cn][min(img,len(ch[cn])-1)])); print(name,flush=True)
print('all done',flush=True)
