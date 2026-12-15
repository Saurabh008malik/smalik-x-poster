#!/bin/bash
# backup9.sh: 90 MB parts + SHA256 on orphan branch backup-lamplight-solomon (pushed in groups of 7)
set -e
V=/home/claude/lamp12/lamplight_v12_solomon.mp4; N=lamplight_v12_solomon.mp4
B=/home/claude/bk; rm -rf $B; mkdir -p $B; cd $B; git init -q; git checkout -q --orphan backup-lamplight-solomon
git remote add origin https://github.com/Saurabh008malik/smalik-x-poster
git config http.postBuffer 524288000
mkdir lamplight_v12; cd lamplight_v12
split -b 90000000 -d -a 3 $V $N.part
(cd /home/claude/lamp12 && sha256sum lamplight_v12_solomon.mp4) > SHA256
cp /home/claude/lamp12/thumbnail.jpg /home/claude/lamp12/metadata.txt . 2>/dev/null || true
cd $B
P=($(ls lamplight_v12/*.part*)); n=${#P[@]}; i=0; first=1
git add lamplight_v12/SHA256 lamplight_v12/thumbnail.jpg lamplight_v12/metadata.txt
while [ $i -lt $n ]; do
  git add "${P[@]:$i:7}"
  git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "backup lamplight v12 solomon parts $i+

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
  for t in 1 2 3; do git push -q origin HEAD:backup-lamplight-solomon && break || sleep 10; done
  i=$((i+7)); echo pushed $i/$n
done
cat lamplight_v12/SHA256
