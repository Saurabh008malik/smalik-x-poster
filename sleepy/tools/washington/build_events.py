import json, re
B='/home/claude/gw'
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
ev+=[dict(t=at(3,'They rode north and west, over the mountains'),secs=20.0,path=A+'map1.mp4'),
dict(t=at(3,'He would not write that way when he was older.'),secs=12.0,path=A+'q_bullets.mp4'),
dict(t=at(4,'That night, sick as he was'),secs=12.0,path=A+'q_coat.mp4'),
dict(t=at(6,'He rode north to Massachusetts'),secs=12.0,path=A+'q_martha.mp4'),
dict(t=at(7,'And quietly, in his headquarters near the river'),secs=12.0,path=A+'q_paine.mp4'),
dict(t=at(8,'The army marched south through the storm in two columns'),secs=12.0,path=A+'q_victory.mp4'),
dict(t=at(9,'But Valley Forge was also the place'),secs=12.0,path=A+'q_starve.mp4'),
dict(t=at(10,'So in late August, the French and American armies quietly turned south.'),secs=20.0,path=A+'map2.mp4'),
dict(t=at(10,'At last, in September, a peace treaty'),secs=12.0,path=A+'q_spect.mp4'),
dict(t=at(10,'He travelled south, through Philadelphia, to Annapolis'),secs=12.0,path=A+'q_farewell.mp4'),
dict(t=at(12,'He was buried on the eighteenth of December'),secs=12.0,path=A+'q_well.mp4')]
ev.sort(key=lambda e:e['t'])
for a,b in zip(ev,ev[1:]): assert a['t']+a['secs']<b['t'],(a,b)
json.dump(ev,open(B+'/anim_events.json','w'),indent=1)
print(len(ev),'animations',round(sum(e['secs'] for e in ev)),'s')
