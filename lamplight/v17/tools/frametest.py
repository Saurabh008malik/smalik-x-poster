import sys, numpy as np
sys.path.insert(0,'/home/claude/lamp17/tools')
import anim
from PIL import Image
class W1:
    def __init__(s,out,secs): s.n=int(secs*anim.FPS); s.i=0; s.out=out; s.want=int(float(sys.argv[2])*anim.FPS)
    def put(s,a):
        if s.i==s.want: Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(s.out+'.png')
        s.i+=1
        if s.i>s.want: raise SystemExit
    def close(s): pass
anim.Writer=W1
import maps17
getattr(maps17,sys.argv[1])('/home/claude/lamp17/test/'+sys.argv[1])
