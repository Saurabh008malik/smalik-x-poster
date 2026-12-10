#!/bin/bash
# backup9.sh: 90 MB parts + SHA256 on orphan branch backup-lamplight-parables (pushed in groups of 7)
set -e
V=/home/claude/lamp11/lamplight_v10_parables.mp4; N=lamplight_v10_parables.mp4
B=/home/claude/bk; rm -rf $B; mkdir -p $B; cd $B; git init -q; git checkout -q --orphan backup-lamplight-parables
git remote add origin https://github.com/Saurabh008malik/smalik-x-poster
git config http.postBuffer 524288000
mkdir lamplight_v10; cd lamplight_v10
split -b 90000000 -d -a 3 $V $N.part
(cd /home/claude/lamp11 && sha256sum lamplight_v10_parables.mp4) > SHA256
cp /home/claude/lamp11/thumbnail.jpg /home/claude/lamp11/metadata.txt . 2>/dev/null || true
cd $B
P=($(ls lamplight_v10/*.part*)); n=${#P[@]}; i=0; first=1
git add lamplight_v10/SHA256 lamplight_v10/thumbnail.jpg lamplight_v10/metadata.txt
while [ $i -lt $n ]; do
  git add "${P[@]:$i:7}"
  git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "backup lamplight v10 parables parts $i+

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
  for t in 1 2 3; do git push -q origin HEAD:backup-lamplight-parables && break || sleep 10; done
  i=$((i+7)); echo pushed $i/$n
done
cat lamplight_v10/SHA256
