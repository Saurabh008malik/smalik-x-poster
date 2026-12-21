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
ev+=[dict(t=at(8,'They crossed over to the mainland'),secs=20.0,path=A+'map1.mp4'),
dict(t=at(11,'It was late in the summer now'),secs=20.0,path=A+'map2.mp4'),
dict(t=at(1,'It isn\'t for you to know times or seasons. Perhaps'),secs=12.0,path=A+'q1.mp4'),
dict(t=at(2,'Your young men will see visions, your old men will dream dreams. It is'),secs=12.0,path=A+'q2.mp4'),
dict(t=at(3,'Leave them alone. If it is only'),secs=12.0,path=A+'q3.mp4'),
dict(t=at(4,'Here is water. What is keeping me from being baptized? Perhaps'),secs=12.0,path=A+'q4.mp4'),
dict(t=at(6,'While he was still speaking, the Holy Spirit'),secs=12.0,path=A+'q6.mp4'),
dict(t=at(8,'And then Paul tried to tell them about God'),secs=12.0,path=A+'q8.mp4'),
dict(t=at(9,'They were praying and singing hymns. And the prisoners'),secs=12.0,path=A+'q9.mp4'),
dict(t=at(10,'He is not far from each one of us. In him'),secs=12.0,path=A+'q10.mp4'),
dict(t=at(10,'Don\'t be afraid. I am with you. I have many'),secs=12.0,path=A+'q10b.mp4'),
dict(t=at(11,'Cheer up. It is a wonderfully'),secs=12.0,path=A+'q11.mp4'),
dict(t=at(12,'First he must be a murderer'),secs=12.0,path=A+'q12.mp4'),
dict(t=at(12,'Thank you for traveling'),secs=12.0,path=A+'q12b.mp4')]
ev.sort(key=lambda e:e['t'])
for a,b in zip(ev,ev[1:]): assert a['t']+a['secs']<b['t'],(a,b)
json.dump(ev,open(B+'/anim_events.json','w'),indent=1)
print(len(ev),'animations',round(sum(e['secs'] for e in ev)),'s')
