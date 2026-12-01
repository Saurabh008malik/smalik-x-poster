# frames.sh in.mp4 out.jpg t1 t2 t3 t4
in=$1; out=$2; shift 2; i=0; L=""
for t in "$@"; do ffmpeg -loglevel error -y -ss $t -i $in -frames:v 1 -vf scale=300:-1 /home/claude/lamp8/sheets/_f$i.jpg; L="$L /home/claude/lamp8/sheets/_f$i.jpg"; i=$((i+1)); done
python3 -c "
import sys
from PIL import Image
ims=[Image.open(f) for f in sys.argv[2:]]; S=Image.new('RGB',(sum(i.width for i in ims),ims[0].height)); x=0
for im in ims: S.paste(im,(x,0)); x+=im.width
S.save(sys.argv[1])" $out $L
