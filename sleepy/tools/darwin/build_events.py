import json, re
B='/home/claude/dar'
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
ev+=[dict(t=at(2,'Ludwig did not forget it'),secs=12.0,path=A+'q_neefe.mp4'),
dict(t=at(4,'The journey took about a week'),secs=20.0,path=A+'map1.mp4'),
dict(t=at(5,'The girl was probably'),secs=12.0,path=A+'q_fate.mp4'),
dict(t=at(6,'So he decided to go on'),secs=12.0,path=A+'q_art.mp4'),
dict(t=at(9,'Teplitz was an elegant resort'),secs=20.0,path=A+'map2.mp4'),
dict(t=at(9,'Who was she?'),secs=12.0,path=A+'q_beloved.mp4'),
dict(t=at(10,'He lived in a state of great untidiness'),secs=12.0,path=A+'q_heart.mp4'),
dict(t=at(11,'Musicians in his own time were often puzzled'),secs=12.0,path=A+'q_strength.mp4'),
dict(t=at(12,'And that, perhaps, is where we can leave him'),secs=12.0,path=A+'q_grill.mp4')]
ev.sort(key=lambda e:e['t'])
for a,b in zip(ev,ev[1:]): assert a['t']+a['secs']<b['t'],(a,b)
json.dump(ev,open(B+'/anim_events.json','w'),indent=1)
print(len(ev),'animations',round(sum(e['secs'] for e in ev)),'s')
