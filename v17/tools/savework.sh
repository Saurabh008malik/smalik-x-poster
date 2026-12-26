#!/bin/bash
set -e
W=/home/claude/wk; G=/home/claude/shk
if [ ! -d $W/.git ]; then mkdir -p $W; cd $W; git init -q; git checkout -q --orphan work-sleepy-shackleton; git remote add origin https://github.com/Saurabh008malik/smalik-x-poster; fi
cd $W; mkdir -p v17/tools v17/shorts
cp -r $G/script v17/; cp $G/tools/*.py $G/tools/*.sh v17/tools/; cp $G/shorts/*.json v17/shorts/ 2>/dev/null || true
for f in plan.md ch_imgs.json image_sources.json quotes.json title_img.json meta.json anim_events.json timeline.json metadata.txt thumbnail.jpg thumbnail_b.jpg; do [ -f $G/$f ] && cp $G/$f v17/; done
git add -A; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "work: sleepy v17 shackleton ($1)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" || true
git push -q origin HEAD:work-sleepy-shackleton 2>&1 | tail -1
