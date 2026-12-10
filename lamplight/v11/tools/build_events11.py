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
ev+=[dict(t=at(6,'For a while Hezekiah paid.'),secs=20.0,path=A+'map1.mp4'),
dict(t=at(9,'So the people who had wept by the rivers of Babylon'),secs=20.0,path=A+'map2.mp4'),
dict(t=at(2,'Holy, holy, holy. In Hebrew poetry'),secs=12.0,path=A+'q2.mp4'),
dict(t=at(4,'That is very much how the book of Isaiah works'),secs=12.0,path=A+'q4.mp4'),
dict(t=at(5,'It is a picture of a world healed'),secs=12.0,path=A+'q5.mp4'),
dict(t=at(8,'Comfort, comfort my people. Speak comfortably'),secs=12.0,path=A+'q8.mp4'),
dict(t=at(9,'The great birds of prey of that land'),secs=12.0,path=A+'q9.mp4'),
dict(t=at(10,'How beautiful on the mountains are the feet of him who brings good news. Feet'),secs=12.0,path=A+'q10.mp4'),
dict(t=at(11,'Arise, shine. It is said to a city'),secs=12.0,path=A+'q11.mp4'),
dict(t=at(12,'From chapter twenty-six.'),secs=12.0,path=A+'q12.mp4')]
ev.sort(key=lambda e:e['t'])
for a,b in zip(ev,ev[1:]): assert a['t']+a['secs']<b['t'],(a,b)
json.dump(ev,open(B+'/anim_events.json','w'),indent=1)
print(len(ev),'animations',round(sum(e['secs'] for e in ev)),'s')
