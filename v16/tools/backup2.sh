#!/bin/bash
set -e
V=/home/claude/gal/sleepy_v16_galileo.mp4; N=sleepy_v16_galileo.mp4; BR=backup-sleepy-galileo; DIR=sleepy_v16
B=/home/claude/bk; rm -rf $B; mkdir -p $B/$DIR; cd $B; git init -q; git checkout -q --orphan $BR
git remote add origin https://github.com/Saurabh008malik/smalik-x-poster
git config http.postBuffer 524288000
(cd /home/claude/gal && sha256sum $N) > $DIR/SHA256
cp /home/claude/gal/thumbnail.jpg /home/claude/gal/metadata.txt $DIR/
git add $DIR
SZ=$(stat -c %s $V); PS=90000000; NP=$(( (SZ+PS-1)/PS )); i=0
while [ $i -lt $NP ]; do
  for k in $(seq $i $((i+6))); do
    [ $k -ge $NP ] && break
    f=$(printf "$DIR/$N.part%03d" $k); dd if=$V of=$f bs=$PS skip=$k count=1 status=none; git add $f
  done
  git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "backup sleepy v16 galileo parts $i+

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
  for t in 1 2 3; do git push -q origin HEAD:$BR && break || sleep 10; done
  rm -f $DIR/$N.part*
  # drop pushed objects locally to save disk
  i=$((i+7)); echo pushed $i/$NP; df -h /home/claude | tail -1
done
cat $DIR/SHA256
