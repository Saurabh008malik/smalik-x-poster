import json, re
B='/home/claude/lamp11'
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
ev+=[dict(t=at(1,'In the north of the land of Israel there is a lake.'),secs=20.0,path=A+'map1.mp4'),
dict(t=at(2,'Some thirty, some sixty, some a hundredfold.'),secs=12.0,path=A+'q2.mp4'),
dict(t=at(3,'The earth bears fruit by itself.'),secs=12.0,path=A+'q3.mp4'),
dict(t=at(4,'And through this wilderness, a road runs down'),secs=20.0,path=A+'map2.mp4'),
dict(t=at(4,'Oil and wine. In those days'),secs=12.0,path=A+'q4.mp4'),
dict(t=at(5,'On his shoulders, rejoicing.'),secs=12.0,path=A+'q5.mp4'),
dict(t=at(6,'While he was still far off, his father saw him.'),secs=12.0,path=A+'q6.mp4'),
dict(t=at(7,'Consider the lilies of the field. Nobody'),secs=12.0,path=A+'q7.mp4'),
dict(t=at(11,'They all slumbered and slept.'),secs=12.0,path=A+'q11.mp4'),
dict(t=at(12,'You will find rest for your souls.'),secs=12.0,path=A+'q12.mp4')]
ev.sort(key=lambda e:e['t'])
for a,b in zip(ev,ev[1:]): assert a['t']+a['secs']<b['t'],(a,b)
json.dump(ev,open(B+'/anim_events.json','w'),indent=1)
print(len(ev),'animations',round(sum(e['secs'] for e in ev)),'s')
