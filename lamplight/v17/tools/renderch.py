import sys,json; chs=[int(a) for a in sys.argv[1:]]; sys.argv=['x','/home/claude/lamp17','video']; sys.path.insert(0,"/home/claude/lamp17/tools")
import assemble_ma as A
from concurrent.futures import ProcessPoolExecutor
jobs=A.plan(); todo=[j for j in jobs if j[1]=='img' and A.JOBCH[j[0]] in chs]
print('render',len(todo),flush=True)
with ProcessPoolExecutor(2) as ex:
    for i,k in enumerate(ex.map(A.render_clip,todo)):
        if i%10==0: print('clip',i,flush=True)
print('done',chs,flush=True)
