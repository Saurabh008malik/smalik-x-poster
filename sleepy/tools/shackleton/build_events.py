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
ev+=[dict(t=at(1,'In his own book about the expedition'),secs=12.0,path=A+'q_task.mp4'),
dict(t=at(5,'And so, in the summer of nineteen fourteen'),secs=12.0,path=A+'q_motto.mp4'),
dict(t=at(7,'And all the while, the ship drifted.'),secs=20.0,path=A+'map1.mp4'),
dict(t=at(9,'Before they set out, Shackleton made a hard decision.'),secs=12.0,path=A+'q_job.mp4'),
dict(t=at(9,'All the while, the floe drifted north.'),secs=20.0,path=A+'map2.mp4'),
dict(t=at(10,'And then, on the fifteenth of April'),secs=20.0,path=A+'map3.mp4'),
dict(t=at(11,'It struck.'),secs=12.0,path=A+'q_wave.mp4'),
dict(t=at(11,'But they were on the wrong side of it.'),secs=20.0,path=A+'map4.mp4'),
dict(t=at(11,'There was one more obstacle'),secs=12.0,path=A+'q_music.mp4'),
dict(t=at(11,'Afterward, Shackleton wrote one more thing'),secs=12.0,path=A+'q_four.mp4'),
dict(t=at(12,'Within an hour, all twenty-two were aboard'),secs=12.0,path=A+'q_boss.mp4')]
ev.sort(key=lambda e:e['t'])
for a,b in zip(ev,ev[1:]): assert a['t']+a['secs']<b['t'],(a,b)
json.dump(ev,open(B+'/anim_events.json','w'),indent=1)
print(len(ev),'animations',round(sum(e['secs'] for e in ev)),'s')
