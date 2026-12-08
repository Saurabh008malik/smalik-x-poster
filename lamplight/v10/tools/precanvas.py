import sys,json
sys.argv=['x','/home/claude/lamp10','video']
sys.path.insert(0,'/home/claude/lamp10/tools')
import assemble_ma as A
fs=sorted({f for v in json.load(open('/home/claude/lamp10/ch_imgs.json')).values() for f in v})
for i,f in enumerate(fs):
    A.canvas(f)
    if i%20==0: print(i,flush=True)
print('canvases done',flush=True)
