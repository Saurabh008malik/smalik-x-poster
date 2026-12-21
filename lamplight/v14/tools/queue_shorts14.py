import json
R='/home/claude/smalik-x-poster'; B='/home/claude/lamp14'
q=json.load(open(R+'/ytq/shorts.json'))
base=[i for i in q if i['id']=='lamplight-67'][0]
times=['2027-01-20T01:33:00Z','2027-01-21T01:35:00Z','2027-01-22T01:32:00Z','2027-01-23T01:34:00Z']
extra={1:'#PeterInPrison',2:'#BookOfActs',3:'#PaulAndSilas',4:'#ApostlePaul'}
for i in range(1,5):
    sid=f'lamplight-{67+i}'
    if any(x['id']==sid for x in q): continue
    sp=json.load(open(f'{B}/shorts/s{i}.json'))
    tags=base['tags'][:7]+sp['tags']
    desc=base['description'].replace('#BibleStories #Forgiveness #Shorts',f'#BibleStories {extra[i]} #Shorts')
    assert extra[i] in desc
    q.append(dict(id=sid,channel='lamplight',branch='feed-shorts-lamplight-16',file=f'shorts/lamplight_{67+i}_acts_s{i}.mp4',
      publish_after=times[i-1],link_title_contains='The Book of Acts for Sleep',title=sp['title'],description=desc,tags=tags,hook=sp['hook'],
      source=sp['source'],format='anim-v3',done=False))
json.dump(q,open(R+'/ytq/shorts.json','w'),indent=2,ensure_ascii=False)
print([ (x['id'],x['publish_after'],x['title']) for x in q[-4:]])
