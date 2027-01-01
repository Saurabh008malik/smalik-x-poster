import sys,json; sys.argv=['x','/home/claude/tes','video']; sys.path.insert(0,'/home/claude/tes')
import assemble_ma as A
jobs=A.plan(); from collections import Counter
c=Counter(); rep=Counter()
for j in jobs:
    if j[1]=='img':
        n=A.JOBCH[j[0]]; c[n]+=1; rep[(n,j[2])]+=1
print('slots per ch',dict(sorted(c.items())))
print('repeats in chapter',Counter(k[0] for k,v in rep.items() if v>1))
