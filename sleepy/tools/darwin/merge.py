import json,os,sys
from PIL import Image, PngImagePlugin
PngImagePlugin.MAX_TEXT_CHUNK=100*1024*1024
Image.MAX_IMAGE_PIXELS=None
B='/home/claude/dar'
src=json.load(open(B+'/all_sources.json')) if os.path.exists(B+'/all_sources.json') else []
have={s['file'] for s in src}
for st in sys.argv[1:]:
    for s in json.load(open(f'{B}/raw/{st}/sources.json')):
        if s['file'] in have: continue
        try:
            im=Image.open(f'{B}/raw/{st}/img/{s["file"]}').convert('RGB'); im.save(f'{B}/img/{s["file"]}',quality=92)
        except Exception as e: print('bad',s['file'],e); continue
        s['asset_set']=st; s['w2']=im.width; s['h2']=im.height; src.append(s); have.add(s['file'])
json.dump(src,open(B+'/all_sources.json','w'),indent=1); print(len(src))
