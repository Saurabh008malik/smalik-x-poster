import sys,json,soundfile as sf
sys.argv=['x','/home/claude/hca','video']; sys.path.insert(0,'/home/claude/hca')
B='/home/claude/hca'
import os
durs={}
for n in range(1,13):
    p=f'{B}/audio/ch{n:02d}.wav'
    durs[n]=sf.info(p).frames/24000 if os.path.exists(p) else 720.0
known=max(n for n in range(1,13) if os.path.exists(f'{B}/audio/ch{n:02d}.wav') and all(os.path.exists(f'{B}/audio/ch{m:02d}.wav') for m in range(1,n+1)))
json.dump({'durs':durs,'total':6+sum(durs.values())+10,'lead':6.0},open(B+'/timeline.json','w'))
exec(open(B+'/build_events.py').read())
import assemble_ma as A
jobs=A.plan()
lim=int(round((6+sum(durs[n] for n in range(1,known+1)))*24))
fr=0; todo=[]
for j in jobs:
    if fr+j[4] <= lim: todo.append(j)
    fr+=j[4]
print('known chapters',known,'jobs',len(jobs),'render',len(todo),flush=True)
from concurrent.futures import ProcessPoolExecutor
with ProcessPoolExecutor(1) as ex:
    for k in ex.map(A.render_clip,todo):
        if k%10==0: print('clip',k,flush=True)
print('partial done',flush=True)
