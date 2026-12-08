import json, sys, shutil, os, glob, datetime as dt, re
R='/home/claude/smalik-x-poster'; B='/home/claude/lamp10'
sha=sys.argv[1]
D=R+'/lamplight/v9'; os.makedirs(D,exist_ok=True)
for sub in ('script','draft','tools','shorts'):
    os.makedirs(f'{D}/{sub}',exist_ok=True)
    for f in glob.glob(f'{B}/{sub}/*'):
        if f.endswith(('.txt','.py','.json','.sh')): shutil.copy(f,f'{D}/{sub}/')
for f in ('metadata.txt','thumbnail.jpg','thumbnail_b.jpg','meta.json','timeline.json','ch_imgs.json','image_sources.json','anim_events.json'):
    shutil.copy(f'{B}/{f}',D)
src=json.load(open(B+'/raw/psalms_shorts/sources.json'))
json.dump(src,open(D+'/shorts/sources.json','w'),indent=1)
txt=open(B+'/metadata.txt').read()
def sec(a,b): return re.search(rf'^{a}\n(.*?)\n\n{b}',txt,re.S|re.M).group(1).strip()
title=sec('TITLE','DESCRIPTION'); desc=re.search(r'^DESCRIPTION\n(.*?)\n\nTAGS \(comma',txt,re.S|re.M).group(1).strip()
tags=[t.strip() for t in re.search(r'^TAGS \(comma separated\)\n(.*?)\n\n',txt,re.S|re.M).group(1).split(',')]
comment=re.search(r'^FIRST COMMENT[^\n]*\n(.*?)\n\n',txt,re.S|re.M).group(1).strip()
assert len(title)<=100 and len(desc)<5000
now=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
q=json.load(open(R+'/lamplight/queue.json')); q=[i for i in q if i['id']!='psalms']
q.append(dict(id='psalms',kind='long',publish_after=now,schedule_at='2026-12-16T00:00:00Z',parts_branch='backup-lamplight-psalms',parts_dir='lamplight_v9',
  sha256=sha,video='lamplight_v9_psalms.mp4',thumbnail='thumbnail.jpg',thumbnail_main='lamplight/v9/thumbnail.jpg',title=title,description=desc,tags=tags,
  playlist='Bible Stories for Sleep',category='27',done=False))
json.dump(q,open(R+'/lamplight/queue.json','w'),indent=2,ensure_ascii=False)
# comments
c=json.load(open(R+'/ytq/comments.json'))
if not any(i.get('title_contains')=='The Psalms for Sleep' for i in c):
    c.append(dict(channel='lamplight',title_contains='The Psalms for Sleep',go_live='2026-12-16T00:00:00Z',text=comment,done=False))
json.dump(c,open(R+'/ytq/comments.json','w'),indent=2,ensure_ascii=False)
# shorts
s=json.load(open(R+'/ytq/shorts.json')); ids={i['id'] for i in s}
base=next(i for i in s if i['id']=='lamplight-45')
mins=['01:34','01:33','01:35','01:32']
for n in range(1,5):
    sid=f'lamplight-{48+n}'
    if sid in ids: continue
    sp=json.load(open(f'{B}/shorts/s{n}.json'))
    it=dict(id=sid,channel='lamplight',branch='feed-shorts-lamplight-11',file=f'shorts/lamplight_{48+n}_psalms_s{n}.mp4',publish_after=f'2027-01-0{n}T{mins[n-1]}:00Z',
        link_title_contains='The Psalms for Sleep',title=sp['title'],
        description=base['description'].replace('#Elijah','#Psalms'),
        tags=base['tags'][:7]+sp['tags'],hook=sp['hook'],source=sp['source'],format='anim-v3',done=False)
    s.append(it)
for i in s:
    if i['id'] in ('lamplight-28','lamplight-29'): i['format']='anim-v3'; i['remade']='2026-12-03'
json.dump(s,open(R+'/ytq/shorts.json','w'),indent=2,ensure_ascii=False)
print('ok',title)
