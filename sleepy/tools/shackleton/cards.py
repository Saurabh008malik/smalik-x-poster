import json,glob,os,sys
sys.path.insert(0,'/home/claude/shk/tools')
from PIL import Image, PngImagePlugin
PngImagePlugin.MAX_TEXT_CHUNK=100*1024*1024; Image.MAX_IMAGE_PIXELS=None
import anim
B='/home/claude/shk'
src={}
for sj in glob.glob(B+'/raw/*/sources.json'):
    st=sj.split('/')[-2]
    for x in json.load(open(sj)): x['asset_set']=st; src[x['file']]=x
def ensure(f):
    p=B+'/imgt/'+f
    if not os.path.exists(p):
        x=src[f]; im=Image.open(f"{B}/raw/{x['asset_set']}/img/{f}").convert('RGB'); im.thumbnail((3000,3000),Image.LANCZOS); im.save(p,quality=92)
    return p
FIRST={2:'k5d_010',3:'k2s_010',4:'k2n_044',5:'k2s_003',6:'k1e_014',7:'k1e_004',8:'k1e_002',9:'k1e_017',10:'k3e_000',11:'k3e_001',12:'k6q_000'}
titles={n:open(f'{B}/script/ch{n:02d}.txt').readline().split(':',1)[1].strip() for n in range(1,13)}
anim.title_card(B+'/anim/title.mp4','THE SLEEPY BIOGRAPHER','Shackleton','Ice, Patience and the Long Way Home','A calm true story for sleep  ·  AI-generated narration',ensure(json.load(open(B+'/title_img.json')))); print('title',flush=True)
for n in range(2,13): anim.chapter_card(f'{B}/anim/ch{n:02d}.mp4',n,titles[n],ensure(FIRST[n]+'.jpg')); print('card',n,flush=True)
for name,lines,attr,img in json.load(open(B+'/quotes.json')): anim.quote_card(f'{B}/anim/{name}.mp4',lines,attr,ensure(img)); print(name,flush=True)
print('all done',flush=True)
