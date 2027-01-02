#!/bin/bash
f=$1; o=$2; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f); i=0
for p in 0.05 0.35 0.65 0.97; do t=$(python3 -c "print($d*$p)"); ffmpeg -loglevel error -y -ss $t -i $f -frames:v 1 -vf scale=360:-1 /home/claude/lamp17/sfr$i.jpg; i=$((i+1)); done
python3 -c "
from PIL import Image
ims=[Image.open(f'/home/claude/lamp17/sfr{i}.jpg') for i in range(4)]
c=Image.new('RGB',(1440,640));[c.paste(im,(i*360,0)) for i,im in enumerate(ims)];c.save('$o')"
