#!/bin/bash
# backup9.sh: 90 MB parts + SHA256 on orphan branch backup-lamplight-acts (pushed in groups of 7)
set -e
V=/home/claude/lamp15/lamplight_v14_acts.mp4; N=lamplight_v14_acts.mp4
B=/home/claude/bk; rm -rf $B; mkdir -p $B; cd $B; git init -q; git checkout -q --orphan backup-lamplight-acts
git remote add origin https://github.com/Saurabh008malik/smalik-x-poster
git config http.postBuffer 524288000; git config core.compression 0; git config pack.window 0
mkdir lamplight_v14; cd lamplight_v14
split -b 90000000 -d -a 3 $V $N.part
(cd /home/claude/lamp15 && sha256sum lamplight_v14_acts.mp4) > SHA256
cp /home/claude/lamp15/thumbnail.jpg /home/claude/lamp15/metadata.txt . 2>/dev/null || true
cd $B
P=($(ls lamplight_v14/*.part*)); n=${#P[@]}; i=0; first=1
git add lamplight_v14/SHA256 lamplight_v14/thumbnail.jpg lamplight_v14/metadata.txt
while [ $i -lt $n ]; do
  git add "${P[@]:$i:7}"
  git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "backup lamplight v14 acts parts $i+

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
  for t in 1 2 3; do git push -q -f origin HEAD:backup-lamplight-acts && break || sleep 10; done
  i=$((i+7)); echo pushed $i/$n
done
cat lamplight_v14/SHA256
