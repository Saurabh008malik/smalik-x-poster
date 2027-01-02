"""picks pictures per chapter. key = alias:file ; suffix ! = autocrop print margins, % = trim 5%, %% = trim 11% (framed), / = left stereo half"""
import json, os, sys, cv2, numpy as np
sys.path.insert(0, '/home/claude/lamp17/tools')
from PIL import Image, PngImagePlugin
from autocrop import crop as acrop
PngImagePlugin.MAX_TEXT_CHUNK = 100*1024*1024
Image.MAX_IMAGE_PIXELS = None
A = '/home/claude/assets'; B = '/home/claude/lamp17'
AL = {f'j{i}': f'jon{i}' for i in range(1, 10)}
src = {}
for al, d in AL.items():
    p = f'{A}/{d}/sources.json'
    if os.path.exists(p):
        for s in json.load(open(p)): src[f'{al}:{s["file"][:-4]}'] = (d, s)
SHORT = set()
exec(open(B+'/chmap.py').read())   # defines C
os.makedirs(B+'/img', exist_ok=True); used = {}; ch = {}; small = []; titles = {}
DROP = set(json.load(open(B+'/drop.json'))) if os.path.exists(B+'/drop.json') else set()
for n, s in C.items():
    lst = []
    for tok in s.split():
        k = tok.rstrip('!%/'); op = tok[len(k):]
        if k in DROP: continue
        if k not in src: print('missing', k); continue
        d, meta = src[k]; key = f'{d}_{meta["file"][:-4]}'
        tt = meta['title'].rsplit('.', 1)[0]
        if tt in titles and titles[tt] != key: print('dup title', k, titles[tt]); continue
        titles[tt] = key; fn = key+'.jpg'; p = f'{A}/{d}/img/{meta["file"]}'; o = B+'/img/'+fn
        if not os.path.exists(o):
            im = Image.open(p).convert('RGB'); ow, oh = im.size
            if op == '!':
                acrop(p, o); im2 = Image.open(o).convert('RGB'); os.remove(o)
                im = im2 if im2.width*im2.height >= .30*ow*oh else im.crop((int(.05*ow), int(.05*oh), int(.95*ow), int(.95*oh)))
            elif op.startswith('%'):
                t = .05 if op == '%' else .11
                im = im.crop((int(t*ow), int(t*oh), int((1-t)*ow), int((1-t)*oh)))
            elif op == '/': im = im.crop((int(.06*ow), int(.05*oh), int(.49*ow), int(.95*oh)))
            if min(im.size) < 1500:
                sr = cv2.dnn_superres.DnnSuperResImpl_create(); sr.readModel('/home/claude/tts/FSRCNN_x2.pb'); sr.setModel('fsrcnn', 2)
                im = Image.fromarray(cv2.cvtColor(sr.upsample(cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR)), cv2.COLOR_BGR2RGB))
            if max(im.size) > 4200: im.thumbnail((4200, 4200), Image.LANCZOS)
            im.save(o, quality=92)
        sz = Image.open(o).size
        if min(sz) < 1100 and k not in [s[0] for s in small]: small.append((k, sz))
        if fn in lst: print('dup in chapter', n, k); continue
        lst.append(fn); used[key] = (d, meta)
    ch[str(n)] = lst; print(n, len(lst), flush=True)
json.dump(ch, open(B+'/ch_imgs.json', 'w'), indent=1)
S = [dict(m, file=k+'.jpg', asset_set=d) for k, (d, m) in sorted(used.items())]
json.dump(S, open(B+'/img/sources.json', 'w'), indent=1); json.dump(S, open(B+'/image_sources.json', 'w'), indent=1)
print(len(used), 'images; small:', small)
