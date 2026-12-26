import json, re
B='/home/claude/shk'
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
ev+=[dict(t=at(4,'The university belonged, in a sense'),secs=20.0,path=A+'map1.mp4'),
dict(t=at(6,'What did he see?'),secs=12.0,path=A+'q_moon.mp4'),
dict(t=at(7,'The next night, the eighth of January'),secs=12.0,path=A+'q_stars.mp4'),
dict(t=at(8,'Galileo was careful about announcing'),secs=12.0,path=A+'q_saturn.mp4'),
dict(t=at(8,'The new discoveries made him'),secs=12.0,path=A+'q_venus.mp4'),
dict(t=at(9,'These letters circulated in copies'),secs=12.0,path=A+'q_heaven.mp4'),
dict(t=at(10,'It is a passage worth resting on'),secs=12.0,path=A+'q_book.mp4'),
dict(t=at(11,'It was a slow and weary journey'),secs=20.0,path=A+'map2.mp4'),
dict(t=at(12,'Even in his blindness'),secs=12.0,path=A+'q_milton.mp4')]
ev.sort(key=lambda e:e['t'])
for a,b in zip(ev,ev[1:]): assert a['t']+a['secs']<b['t'],(a,b)
json.dump(ev,open(B+'/anim_events.json','w'),indent=1)
print(len(ev),'animations',round(sum(e['secs'] for e in ev)),'s')
