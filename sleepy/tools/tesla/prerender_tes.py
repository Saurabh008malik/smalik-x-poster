import json, sys, os
sys.path.insert(0,'/home/claude/tes')
import anim
B='/home/claude/tes'
R=lambda f: next(p for p in [f'{B}/imgt/{f}']+[f'{B}/raw/{s}/img/{f}' for s in os.listdir(B+'/raw')] if os.path.exists(p))
what=sys.argv[1:]
if 'title' in what:
    anim.title_card(B+'/anim/title.mp4','THE SLEEPY BIOGRAPHER','Nikola Tesla','Twelve Places, One Quiet Workshop','A calm history for sleep  ·  AI-generated narration',R('t1c_005.jpg')); print('title',flush=True)
if 'quotes' in what:
    IM={'IMG_IDEA':'t1a_000.jpg','IMG_PARK':'2h_034.jpg','IMG_MOTHER':'2d_014.jpg','IMG_PROMISE':'2e_020.jpg','IMG_TOWER':'2c_005.jpg'}
    for name,lines,attr,img in json.load(open(B+'/quotes.json')):
        anim.quote_card(f'{B}/anim/{name}.mp4',lines,attr,R(IM[img])); print(name,flush=True)
if 'cards' in what:
    ch={int(k):v for k,v in json.load(open(B+'/ch_imgs.json')).items()}
    titles={n:open(f'{B}/script/ch{n:02d}.txt').readline().split(':',1)[1].strip() for n in range(1,13)}
    for n in range(2,13): anim.chapter_card(f'{B}/anim/ch{n:02d}.mp4',n,titles[n],R(ch[n][0])); print('card',n,flush=True)
