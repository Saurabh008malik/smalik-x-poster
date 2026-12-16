import json, re
B='/home/claude/hn'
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
ev+=[dict(t=at(2,'Many people wrote with joy'),secs=12.0,path=A+'q_mountjoy.mp4'),
dict(t=at(3,'From these years comes a song'),secs=12.0,path=A+'q_pastime.mp4'),
dict(t=at(4,'She was a large warship'),secs=12.0,path=A+'q_noblest.mp4'),
dict(t=at(5,'The meeting took place in June'),secs=20.0,path=A+'map1.mp4'),
dict(t=at(6,'Henry began to wonder whether God'),secs=12.0,path=A+'q_levit.mp4'),
dict(t=at(7,'George Cavendish, who was with him to the end'),secs=12.0,path=A+'q_wolsey.mp4'),
dict(t=at(8,'It is a hard moment in Henry'),secs=12.0,path=A+'q_more.mp4'),
dict(t=at(9,'She and Henry were married'),secs=12.0,path=A+'q_jane.mp4'),
dict(t=at(10,'Anne crossed from Calais to England'),secs=20.0,path=A+'map2.mp4'),
dict(t=at(12,'On Christmas Eve, fifteen hundred and forty-five'),secs=12.0,path=A+'q_jewel.mp4')]
ev.sort(key=lambda e:e['t'])
for a,b in zip(ev,ev[1:]): assert a['t']+a['secs']<b['t'],(a,b)
json.dump(ev,open(B+'/anim_events.json','w'),indent=1)
print(len(ev),'animations',round(sum(e['secs'] for e in ev)),'s')
