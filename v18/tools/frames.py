import sys,subprocess,json
from PIL import Image
out=sys.argv[1]; vids=sys.argv[2:]
rows=[]
for v in vids:
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v]))
    ims=[]
    for t in (2.5,d*0.35,d*0.7,d-2):
        subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(t),'-i',v,'-frames:v','1','-vf','scale=270:-1','/tmp/fr.jpg']); ims.append(Image.open('/tmp/fr.jpg').copy())
    rows.append((ims,d))
c=Image.new('RGB',(270*4,480*len(rows)))
for r,(ims,d) in enumerate(rows):
    for i,im in enumerate(ims): c.paste(im,(270*i,480*r))
    print(vids[r],round(d,1))
c.save(out)
