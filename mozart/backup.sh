#!/bin/bash
set -e
V=/home/claude/mz/sleepy_v15_mozart.mp4; N=sleepy_v15_mozart.mp4
B=/home/claude/bk; rm -rf $B; mkdir -p $B; cd $B; git init -q; git checkout -q --orphan backup-sleepy-mozart
git remote add origin https://github.com/Saurabh008malik/smalik-x-poster
git config http.postBuffer 524288000
mkdir sleepy_v15; cd sleepy_v15
split -b 90000000 -d -a 3 $V $N.part
(cd /home/claude/mz && sha256sum $N) > SHA256
cp /home/claude/mz/thumbnail.jpg /home/claude/mz/metadata.txt .
cd $B
P=($(ls sleepy_v15/*.part*)); n=${#P[@]}; i=0
git add sleepy_v15/SHA256 sleepy_v15/thumbnail.jpg sleepy_v15/metadata.txt
while [ $i -lt $n ]; do
  git add "${P[@]:$i:7}"
  git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "backup sleepy v15 mozart parts $i+

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
  for t in 1 2 3; do git push -q origin HEAD:backup-sleepy-mozart && break || sleep 10; done
  i=$((i+7)); echo pushed $i/$n
done
cat sleepy_v15/SHA256
