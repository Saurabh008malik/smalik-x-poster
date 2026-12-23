#!/bin/bash
set -e
W=/home/claude/wk; G=/home/claude/gal
if [ ! -d $W/.git ]; then mkdir -p $W; cd $W; git init -q; git checkout -q --orphan work-sleepy-galileo; git remote add origin https://github.com/Saurabh008malik/smalik-x-poster; fi
cd $W; mkdir -p v16/tools v16/shorts
cp -r $G/script v16/; cp $G/tools/*.py $G/tools/*.sh v16/tools/; cp $G/shorts/*.json v16/shorts/ 2>/dev/null || true
for f in ch_imgs.json image_sources.json quotes.json title_img.json meta.json anim_events.json timeline.json metadata.txt thumbnail.jpg thumbnail_b.jpg; do [ -f $G/$f ] && cp $G/$f v16/; done
git add -A; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "work: sleepy v16 galileo ($1)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" || true
git push -q origin HEAD:work-sleepy-galileo 2>&1 | tail -1
