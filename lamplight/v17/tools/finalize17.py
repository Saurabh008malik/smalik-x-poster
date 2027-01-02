import json, sys, shutil, os, glob, datetime as dt, re
R='/home/claude/smalik-x-poster'; B='/home/claude/lamp17'
sha=sys.argv[1]
D=R+'/lamplight/v17'; os.makedirs(D,exist_ok=True)
for sub in ('script','draft','tools','shorts','cfg'):
    os.makedirs(f'{D}/{sub}',exist_ok=True)
    for f in glob.glob(f'{B}/{sub}/*'):
        if f.endswith(('.txt','.py','.json','.sh')): shutil.copy(f,f'{D}/{sub}/')
for f in ('plan.md','metadata.txt','thumbnail.jpg','thumbnail_b.jpg','meta.json','timeline.json','ch_imgs.json','image_sources.json','anim_events.json'):
    shutil.copy(f'{B}/{f}',D)
txt=open(B+'/metadata.txt').read()
title=re.search(r'^TITLE\n(.*?)\n\nDESCRIPTION',txt,re.S|re.M).group(1).strip()
desc=re.search(r'^DESCRIPTION\n(.*?)\n\nTAGS \(comma',txt,re.S|re.M).group(1).strip()
tags=[t.strip() for t in re.search(r'^TAGS \(comma separated\)\n(.*?)\n\n',txt,re.S|re.M).group(1).split(',')]
comment=re.search(r'^FIRST COMMENT[^\n]*\n(.*?)\n\n',txt,re.S|re.M).group(1).strip()
assert len(title)<=100 and len(desc)<5000
now=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
q=json.load(open(R+'/lamplight/queue.json')); q=[i for i in q if i['id']!='samuel']
q.append(dict(id='samuel',kind='long',publish_after=now,schedule_at='2027-01-09T00:00:00Z',parts_branch='backup-lamplight-samuel',parts_dir='lamplight_v16',
  sha256=sha,video='lamplight_v16_samuel.mp4',thumbnail='thumbnail.jpg',thumbnail_main='lamplight/v17/thumbnail.jpg',title=title,description=desc,tags=tags,
  playlist='Bible Stories for Sleep',category='27',done=False))
json.dump(q,open(R+'/lamplight/queue.json','w'),indent=2,ensure_ascii=False)
c=json.load(open(R+'/ytq/comments.json'))
if not any(i.get('title_contains')=='Fall Asleep to the Story of Samuel' for i in c):
    c.append(dict(channel='lamplight',title_contains='Fall Asleep to the Story of Samuel',go_live='2027-01-09T00:00:00Z',text=comment,done=False))
json.dump(c,open(R+'/ytq/comments.json','w'),indent=2,ensure_ascii=False)
print('ok',title)
