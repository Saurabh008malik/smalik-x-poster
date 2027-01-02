import json, re, sys
sys.path.insert(0,'/home/claude/lamp17/tools')
from quotes16 import QUOTES
B='/home/claude/lamp17'
tl=json.load(open(B+'/timeline.json')); durs={int(k):v for k,v in tl['durs'].items()}; LEAD=tl['lead']
starts={}; c=LEAD
for n in range(1,13): starts[n]=c; c+=durs[n]
def at(n,needle):
    txt=open(f'{B}/script/ch{n:02d}.txt').read()
    paras=[p for p in txt.split('\n\n') if p.strip()]
    wts=[len(p)+30*len(re.findall(r'[.!?:]',p))+40 for p in paras]
    idx=next(i for i,p in enumerate(paras) if needle in p)
    return starts[n]+durs[n]*sum(wts[:idx])/sum(wts)
A=B+'/anim/'
ev=[dict(t=0.0,secs=24.0,path=A+'title.mp4')]
for n in range(2,13): ev.append(dict(t=starts[n],secs=7.0,path=A+f'ch{n:02d}.mp4'))
ev+=[dict(t=at(7,'The ark stayed in the land of the Philistines for seven months.'),secs=20.0,path=A+'map1.mp4'),
     dict(t=at(8,'Let us walk it with him, slowly, once.'),secs=22.0,path=A+'map2.mp4')]
for k,(cn,lines,ref,img,needle) in QUOTES.items(): ev.append(dict(t=at(cn,needle),secs=12.0,path=A+f'{k}.mp4'))
ev.sort(key=lambda e:e['t'])
for a,b in zip(ev,ev[1:]): assert a['t']+a['secs']<b['t'],(a,b)
json.dump(ev,open(B+'/anim_events.json','w'),indent=1)
print(len(ev),'animations',round(sum(e['secs'] for e in ev)),'s')
