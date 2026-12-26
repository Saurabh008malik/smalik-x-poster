import json,os,sys
from PIL import Image, PngImagePlugin
PngImagePlugin.MAX_TEXT_CHUNK=100*1024*1024; Image.MAX_IMAGE_PIXELS=None
B='/home/claude/shk'
keep=json.load(open(sys.argv[1]))
src=json.load(open(B+'/all_sources.json')) if os.path.exists(B+'/all_sources.json') else []
have={s['file'] for s in src}
S={}
for st,f in keep:
    if st not in S: S[st]={x['file']:x for x in json.load(open(f'{B}/raw/{st}/sources.json'))}
    if f in have: continue
    s=S[st][f]
    try:
        im=Image.open(f'{B}/raw/{st}/img/{f}').convert('RGB'); im.save(f'{B}/img/{f}',quality=92)
    except Exception as e: print('bad',f,e); continue
    s['asset_set']=st; s['w2']=im.width; s['h2']=im.height; src.append(s); have.add(f)
json.dump(src,open(B+'/all_sources.json','w'),indent=1); print(len(src))
