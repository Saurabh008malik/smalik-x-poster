import sys
sys.argv=['x','/home/claude/lamp15','video']; sys.path.insert(0,'/home/claude/lamp15/tools')
import assemble_ma as A
for k,f in((214,'acts3_lp_028.jpg'),(216,'acts11_pj_016.jpg')):
    p,kind=A.canvas(f); print(p,kind); A.render_clip((k,'img',p,kind,922,k))
