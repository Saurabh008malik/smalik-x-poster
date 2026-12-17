import json, re
B='/home/claude/lamp13'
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
ev+=[dict(t=at(4,'Picture the work. High in the mountains'),secs=20.0,path=A+'map1.mp4'),
dict(t=at(8,'Imagine that journey. Weeks and weeks'),secs=20.0,path=A+'map2.mp4'),
dict(t=at(2,"I am just a little child. I don't know how to go out or come in. There is"),secs=12.0,path=A+'q2.mp4'),
dict(t=at(3,'Every man under his vine and under his fig tree. It is one'),secs=12.0,path=A+'q3.mp4'),
dict(t=at(5,'No hammer, nor axe, nor any tool of iron'),secs=12.0,path=A+'q5.mp4'),
dict(t=at(7,'For he is good, for his loving kindness'),secs=12.0,path=A+'q7.mp4'),
dict(t=at(8,'Not even half was told me. There'),secs=12.0,path=A+'q8.mp4'),
dict(t=at(9,'Let that one settle over you'),secs=12.0,path=A+'q9.mp4'),
dict(t=at(10,'The winter is past. The rain is over and gone. The flowers'),secs=12.0,path=A+'q10.mp4'),
dict(t=at(12,'For everything there is a season, and a time for every purpose under heaven. A time to plant'),secs=12.0,path=A+'q12.mp4'),
dict(t=at(12,'Unless the Lord builds the house, they labor in vain who build it. It is vain'),secs=12.0,path=A+'q12b.mp4')]
ev.sort(key=lambda e:e['t'])
for a,b in zip(ev,ev[1:]): assert a['t']+a['secs']<b['t'],(a,b)
json.dump(ev,open(B+'/anim_events.json','w'),indent=1)
print(len(ev),'animations',round(sum(e['secs'] for e in ev)),'s')
