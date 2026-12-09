import json, re
B='/home/claude/hca'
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
ev+=[dict(t=at(2,'His mother wept, and then she let him go.'),secs=12.0,path=A+'q_fortune.mp4'),
dict(t=at(5,'Andersen wrote a little travel book about the journey'),secs=12.0,path=A+'q_travel.mp4'),
dict(t=at(6,'In September he crossed the Alps into Italy'),secs=20.0,path=A+'map1.mp4'),
dict(t=at(7,'The Little Mermaid is a very different story.'),secs=12.0,path=A+'q_child.mp4'),
dict(t=at(8,'From Italy he sailed to Malta'),secs=20.0,path=A+'map2.mp4'),
dict(t=at(8,'Many people have read The Ugly Duckling'),secs=12.0,path=A+'q_swan.mp4'),
dict(t=at(9,'But the next morning it is carried up to the attic'),secs=12.0,path=A+'q_fir.mp4'),
dict(t=at(9,'So that was the Christmas booklet'),secs=12.0,path=A+'q_summer.mp4'),
dict(t=at(10,'It is not a completely truthful book.'),secs=12.0,path=A+'q_life.mp4')]
ev.sort(key=lambda e:e['t'])
for a,b in zip(ev,ev[1:]): assert a['t']+a['secs']<b['t'],(a,b)
json.dump(ev,open(B+'/anim_events.json','w'),indent=1)
print(len(ev),'animations',round(sum(e['secs'] for e in ev)),'s')
