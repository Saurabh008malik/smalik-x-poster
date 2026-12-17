import json
R='/home/claude/smalik-x-poster'; B='/home/claude/lamp13'
q=json.load(open(R+'/ytq/shorts.json'))
base=[i for i in q if i['id']=='lamplight-63'][0]
times=['2027-01-16T01:33:00Z','2027-01-17T01:35:00Z','2027-01-18T01:32:00Z','2027-01-19T01:34:00Z']
extra={1:'#JacobsLadder',2:'#JacobAndRachel',3:'#Genesis',4:'#Forgiveness'}
for i in range(1,5):
    sid=f'lamplight-{63+i}'
    if any(x['id']==sid for x in q): continue
    sp=json.load(open(f'{B}/shorts/s{i}.json'))
    tags=base['tags'][:7]+sp['tags']
    desc=base['description'].replace('#BibleStories #Psalms #Shorts',f'#BibleStories {extra[i]} #Shorts')
    assert extra[i] in desc
    q.append(dict(id=sid,channel='lamplight',branch='feed-shorts-lamplight-15',file=f'shorts/lamplight_{63+i}_jacob_s{i}.mp4',
      publish_after=times[i-1],link_title_contains='Jacob for Sleep',title=sp['title'],description=desc,tags=tags,hook=sp['hook'],
      source=sp['source'],format='anim-v3',done=False))
json.dump(q,open(R+'/ytq/shorts.json','w'),indent=2,ensure_ascii=False)
print([ (x['id'],x['publish_after'],x['title']) for x in q[-4:]])
