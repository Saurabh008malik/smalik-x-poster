import json, re
B='/home/claude/tes'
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
# OPENING ANIMATION RULE (31 Dec 2026): first 56 s all moving animation
ev=[dict(t=0.0,secs=24.0,path=A+'title.mp4'),dict(t=24.0,secs=20.0,path=A+'map0.mp4'),dict(t=44.0,secs=12.0,path=A+'q_idea.mp4')]
for n in range(2,13): ev.append(dict(t=starts[n],secs=7.0,path=A+f'ch{n:02d}.mp4'))
ev+=[dict(t=at(1,'And then, he writes, as he said those words'),secs=12.0,path=A+'q_flash.mp4'),
dict(t=at(2,'His mother was Đuka Tesla'),secs=12.0,path=A+'q_mother.mp4'),
dict(t=at(3,'And then there is a scene that he set down very simply.'),secs=12.0,path=A+'q_promise.mp4'),
dict(t=at(5,'Tesla went there to work for the Continental Edison Company'),secs=20.0,path=A+'map1.mp4'),
dict(t=at(6,'On the current map, the line of light now crosses'),secs=20.0,path=A+'map2.mp4'),
dict(t=at(9,'On the current map, far from Smiljan'),secs=20.0,path=A+'map3.mp4'),
dict(t=at(11,'Tesla described it himself, in My Inventions.'),secs=12.0,path=A+'q_tower.mp4'),
dict(t=at(12,'So here is where the thin line of light ends'),secs=24.0,path=A+'map4.mp4')]
ev.sort(key=lambda e:e['t'])
for a,b in zip(ev,ev[1:]): assert a['t']+a['secs']<=b['t']+1e-6,(a,b)
json.dump(ev,open(B+'/anim_events.json','w'),indent=1)
print(len(ev),'animations',round(sum(e['secs'] for e in ev)),'s')
