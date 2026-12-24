import json, re
B='/home/claude/lamp15'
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
ev+=[dict(t=at(2,'The next day they set out north toward Galilee'),secs=20.0,path=A+'map1.mp4'),
dict(t=at(4,'Then Jesus decided to go back north to Galilee'),secs=20.0,path=A+'map2.mp4'),
dict(t=at(1,"The light shines in the darkness, and the darkness hasn't overcome it. That is a good"),secs=12.0,path=A+'q1.mp4'),
dict(t=at(2,'What are you looking for? Those are the first words'),secs=12.0,path=A+'q2.mp4'),
dict(t=at(3,'Let us stay with those jars'),secs=12.0,path=A+'q3.mp4'),
dict(t=at(4,'Perhaps, as they sat talking, a breeze'),secs=12.0,path=A+'q4.mp4'),
dict(t=at(5,'He asked her for a drink. That was how it started.'),secs=12.0,path=A+'q5.mp4'),
dict(t=at(7,'I am the bread of life. That is the first'),secs=12.0,path=A+'q7.mp4'),
dict(t=at(8,'I am the light of the world. Not a lamp'),secs=12.0,path=A+'q8.mp4'),
dict(t=at(8,'One thing I do know. That though I was blind'),secs=12.0,path=A+'q8b.mp4'),
dict(t=at(9,"I know my own, and I'm known by my own."),secs=12.0,path=A+'q9.mp4'),
dict(t=at(9,'Jesus wept. In most English Bibles'),secs=12.0,path=A+'q9b.mp4'),
dict(t=at(10,'Love one another, as I have loved you. Not with'),secs=12.0,path=A+'q10.mp4'),
dict(t=at(11,"In my Father's house are many homes. The older"),secs=12.0,path=A+'q11.mp4'),
dict(t=at(11,'Peace I leave with you. In that country'),secs=12.0,path=A+'q11b.mp4'),
dict(t=at(12,'Blessed are those who have not seen, and have believed. That is a word'),secs=12.0,path=A+'q12.mp4')]
ev.sort(key=lambda e:e['t'])
for a,b in zip(ev,ev[1:]): assert a['t']+a['secs']<b['t'],(a,b)
json.dump(ev,open(B+'/anim_events.json','w'),indent=1)
print(len(ev),'animations',round(sum(e['secs'] for e in ev)),'s')
