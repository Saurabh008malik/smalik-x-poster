import json, re
B='/home/claude/mz'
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
ev+=[dict(t=at(3,'Leopold described it in a letter home'),secs=12.0,path=A+'q_lap.mp4'),
dict(t=at(4,'The journey went on, down the Rhine'),secs=20.0,path=A+'map1.mp4'),
dict(t=at(5,'Barrington also noticed'),secs=12.0,path=A+'q_cat.mp4'),
dict(t=at(6,'Father and son crossed the Alps'),secs=20.0,path=A+'map2.mp4'),
dict(t=at(6,'Father and son reached Rome'),secs=12.0,path=A+'q_miserere.mp4'),
dict(t=at(8,'Paris was very different'),secs=12.0,path=A+'q_chairs.mp4'),
dict(t=at(9,'Leopold was dismayed'),secs=12.0,path=A+'q_clavier.mp4'),
dict(t=at(10,'It is hard to think of anything'),secs=12.0,path=A+'q_haydn.mp4'),
dict(t=at(11,'He conducted Figaro at the theatre'),secs=12.0,path=A+'q_figaro.mp4'),
dict(t=at(11,'Leopold Mozart died in Salzburg'),secs=12.0,path=A+'q_death.mp4'),
dict(t=at(12,'In October he also finished'),secs=12.0,path=A+'q_silent.mp4')]
ev.sort(key=lambda e:e['t'])
for a,b in zip(ev,ev[1:]): assert a['t']+a['secs']<b['t'],(a,b)
json.dump(ev,open(B+'/anim_events.json','w'),indent=1)
print(len(ev),'animations',round(sum(e['secs'] for e in ev)),'s')
