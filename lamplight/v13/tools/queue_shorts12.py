import json
R='/home/claude/smalik-x-poster'; B='/home/claude/lamp13'
q=json.load(open(R+'/ytq/shorts.json'))
base=[i for i in q if i['id']=='lamplight-59'][0]
times=['2027-01-12T01:34:00Z','2027-01-13T01:33:00Z','2027-01-14T01:35:00Z','2027-01-15T01:32:00Z']
extra={1:'#KingSolomon',2:'#SolomonsTemple',3:'#QueenOfSheba',4:'#Psalms'}
for i in range(1,5):
    sid=f'lamplight-{59+i}'
    if any(x['id']==sid for x in q): continue
    sp=json.load(open(f'{B}/shorts/s{i}.json'))
    tags=base['tags'][:7]+sp['tags']
    desc=base['description'].replace('#BibleStories #Isaiah #Shorts',f'#BibleStories {extra[i]} #Shorts')
    q.append(dict(id=sid,channel='lamplight',branch='feed-shorts-lamplight-14',file=f'shorts/lamplight_{59+i}_solomon_s{i}.mp4',
      publish_after=times[i-1],link_title_contains='Solomon for Sleep',title=sp['title'],description=desc,tags=tags,hook=sp['hook'],
      source=sp['source'],format='anim-v3',done=False))
for x in q:
    if x['id']=='lamplight-40': x['format']='anim-v3'
json.dump(q,open(R+'/ytq/shorts.json','w'),indent=2,ensure_ascii=False)
print([ (x['id'],x['publish_after'],x['title']) for x in q[-4:]])
