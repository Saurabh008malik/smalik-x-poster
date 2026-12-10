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
ev+=[dict(t=at(5,'It burns up the offering'),secs=12.0,path=A+'q5.mp4'),
dict(t=at(6,"Behold, a small cloud, like a man's hand, is rising out of the sea."),secs=12.0,path=A+'q6.mp4'),
dict(t=at(7,'So Elijah runs. South'),secs=22.0,path=A+'map1.mp4'),
dict(t=at(7,'The journey is too great for you. Not, you should be stronger'),secs=12.0,path=A+'q7.mp4'),
dict(t=at(8,'After all the noise and power'),secs=12.0,path=A+'q8.mp4'),
dict(t=at(10,'And the road goes down.'),secs=20.0,path=A+'map2.mp4'),
dict(t=at(10,'My father, my father. That is what Elisha calls him'),secs=12.0,path=A+'q10.mp4'),
dict(t=at(11,'A bed, a table, a chair, and a lamp. I find'),secs=12.0,path=A+'q11.mp4')]
ev.sort(key=lambda e:e['t'])
for a,b in zip(ev,ev[1:]): assert a['t']+a['secs']<b['t'],(a,b)
json.dump(ev,open(B+'/anim_events.json','w'),indent=1)
print(len(ev),'animations',round(sum(e['secs'] for e in ev)),'s')
