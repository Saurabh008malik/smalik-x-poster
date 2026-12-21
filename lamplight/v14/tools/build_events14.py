import json, re
B='/home/claude/lamp14'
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
ev+=[dict(t=at(5,'The road climbed into the hill country'),secs=20.0,path=A+'map1.mp4'),
dict(t=at(11,'Jacob traveled slowly, to a place in the Jordan valley'),secs=20.0,path=A+'map2.mp4'),
dict(t=at(3,'I have always loved that word. Room.'),secs=12.0,path=A+'q3.mp4'),
dict(t=at(5,'Wherever you go. Jacob had thought'),secs=12.0,path=A+'q5.mp4'),
dict(t=at(5,'I did not know it. Perhaps that'),secs=12.0,path=A+'q5b.mp4'),
dict(t=at(6,'Let us linger there. Seven years'),secs=12.0,path=A+'q6.mp4'),
dict(t=at(7,'It is as if she had stopped waiting'),secs=12.0,path=A+'q7.mp4'),
dict(t=at(9,'It is the voice of every shepherd'),secs=12.0,path=A+'q9.mp4'),
dict(t=at(9,'Those words have had a strange'),secs=12.0,path=A+'q9b.mp4'),
dict(t=at(10,'There is something very moving in that'),secs=12.0,path=A+'q10.mp4'),
dict(t=at(11,'Perhaps there is a little caution'),secs=12.0,path=A+'q11.mp4'),
dict(t=at(12,'The God who has fed me all my life long to this day. The Hebrew'),secs=12.0,path=A+'q12.mp4')]
ev.sort(key=lambda e:e['t'])
for a,b in zip(ev,ev[1:]): assert a['t']+a['secs']<b['t'],(a,b)
json.dump(ev,open(B+'/anim_events.json','w'),indent=1)
print(len(ev),'animations',round(sum(e['secs'] for e in ev)),'s')
