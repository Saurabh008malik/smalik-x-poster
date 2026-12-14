import json, sys
sys.path.insert(0,'/home/claude/gw')
import anim
B='/home/claude/gw'
ch={int(k):v for k,v in json.load(open(B+'/ch_imgs.json')).items()}
titles={n:open(f'{B}/script/ch{n:02d}.txt').readline().split(':',1)[1].strip() for n in range(1,13)}
I=lambda f: B+'/imgt/'+f
anim.title_card(B+'/anim/title.mp4','THE SLEEPY BIOGRAPHER','George Washington','The Quiet Farmer Who Crossed the Delaware','A calm biography for sleep  ·  AI-generated narration',I(ch[1][0])); print('title',flush=True)
for n in range(2,13): anim.chapter_card(f'{B}/anim/ch{n:02d}.mp4',n,titles[n],I(ch[n][0])); print('card',n,flush=True)
Q=json.load(open(B+'/quotes.json'))
for name,lines,attr,img in Q: anim.quote_card(f'{B}/anim/{name}.mp4',lines,attr,I(img)); print(name,flush=True)
print('all done',flush=True)
