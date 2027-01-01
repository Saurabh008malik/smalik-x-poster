import sys,glob,os,json
from PIL import Image,ImageDraw,PngImagePlugin
PngImagePlugin.MAX_TEXT_CHUNK=100*1024*1024; Image.MAX_IMAGE_PIXELS=None
st=sys.argv[1]; fs=sorted(glob.glob(f'/home/claude/tes/raw/{st}/img/*'))
src={x['file']:x for x in json.load(open(f'/home/claude/tes/raw/{st}/sources.json'))}
cols=8; tw=240; th=170; rows=(len(fs)+cols-1)//cols
for part in range(0,rows,6):
    sub=fs[part*cols:(part+6)*cols]
    im=Image.new('RGB',(cols*tw,((len(sub)+cols-1)//cols)*th),(20,20,20)); d=ImageDraw.Draw(im)
    for i,f in enumerate(sub):
        try: t=Image.open(f).convert('RGB'); w,h=t.size; t.thumbnail((tw-6,th-24))
        except Exception as e: continue
        x,y=(i%cols)*tw,(i//cols)*th; im.paste(t,(x+3,y+3))
        d.text((x+4,y+th-20),f"{os.path.basename(f)[:-4]} {w}x{h}",fill=(255,255,0))
    im.save(f'/home/claude/tes/chk/sheet_{st}_{part//6}.jpg',quality=80)
print(len(fs))
