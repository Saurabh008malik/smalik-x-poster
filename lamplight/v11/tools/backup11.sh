#!/bin/bash
# backup9.sh: 90 MB parts + SHA256 on orphan branch backup-lamplight-isaiah (pushed in groups of 7)
set -e
V=/home/claude/lamp11/lamplight_v11_isaiah.mp4; N=lamplight_v11_isaiah.mp4
B=/home/claude/bk; rm -rf $B; mkdir -p $B; cd $B; git init -q; git checkout -q --orphan backup-lamplight-isaiah
git remote add origin https://github.com/Saurabh008malik/smalik-x-poster
git config http.postBuffer 524288000
mkdir lamplight_v11; cd lamplight_v11
split -b 90000000 -d -a 3 $V $N.part
(cd /home/claude/lamp11 && sha256sum lamplight_v11_isaiah.mp4) > SHA256
cp /home/claude/lamp11/thumbnail.jpg /home/claude/lamp11/metadata.txt . 2>/dev/null || true
cd $B
P=($(ls lamplight_v11/*.part*)); n=${#P[@]}; i=0; first=1
git add lamplight_v11/SHA256 lamplight_v11/thumbnail.jpg lamplight_v11/metadata.txt
while [ $i -lt $n ]; do
  git add "${P[@]:$i:7}"
  git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "backup lamplight v11 isaiah parts $i+

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
  for t in 1 2 3; do git push -q origin HEAD:backup-lamplight-isaiah && break || sleep 10; done
  i=$((i+7)); echo pushed $i/$n
done
cat lamplight_v11/SHA256
