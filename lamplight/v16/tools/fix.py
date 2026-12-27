import sys,json
# usage: fix.py fixes.json  ; json list of [file, old, new]
for f,o,n in json.load(open(sys.argv[1])):
    t=open(f).read()
    if t.count(o)!=1: print('NOT FOUND/ambig',f,o[:60]); continue
    open(f,'w').write(t.replace(o,n)); print('ok',f,o[:40])
