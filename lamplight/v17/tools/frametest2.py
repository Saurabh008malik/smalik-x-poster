import sys, numpy as np
sys.path.insert(0,'/home/claude/lamp17/tools')
import anim
from PIL import Image
T=float(sys.argv[1])
class W1:
    def __init__(s,out,secs): s.n=int(secs*anim.FPS); s.i=0; s.out=out; s.want=int(T*anim.FPS)
    def put(s,a):
        if s.i==s.want: Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(s.out+'.png')
        s.i+=1
        if s.i>s.want: raise StopIteration
    def close(s): pass
anim.Writer=W1
I='/home/claude/lamp17/img/'; O='/home/claude/lamp17/test/'
for f in [lambda: anim.title_card(O+'t_title','LAMPLIGHT SCRIPTURE','Jonah','The Long Road to Nineveh','Bible stories for sleep  ·  AI-generated narration',I+'jon1_t0_000.jpg'),
          lambda: anim.storm_scene(O+'t_storm',I+'jon4_t4_026.jpg'),
          lambda: anim.chapter_card(O+'t_ch',4,'The Ships of Tarshish',I+'jon4_t2_016.jpg'),
          lambda: anim.quote_card(O+'t_q',['“What do you mean, sleeper?','Arise, call on your God!”'],'Jonah 1:6 (World English Bible)',I+'jon4_t4_027.jpg')]:
    try: f()
    except StopIteration: pass
