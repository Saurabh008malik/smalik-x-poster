#!/bin/bash
# push working files to branch work-lamplight-jacob from a tiny separate repo
set -e
W=/home/claude/wk; B=/home/claude/lamp13
if [ ! -d $W/.git ]; then mkdir -p $W; cd $W; git init -q; git checkout -q --orphan work-lamplight-jacob; git remote add origin https://github.com/Saurabh008malik/smalik-x-poster; fi
cd $W; mkdir -p lamplight/v13
for d in draft script tools cfg shorts; do mkdir -p lamplight/v13/$d; cp $B/$d/*.txt $B/$d/*.py $B/$d/*.json $B/$d/*.sh lamplight/v13/$d/ 2>/dev/null || true; done
for f in ch_imgs.json meta.json timeline.json anim_events.json image_sources.json thumbnail.jpg thumbnail_b.jpg metadata.txt; do [ -f $B/$f ] && cp $B/$f lamplight/v13/; done
git add -A; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "work: lamplight v13 Jacob ($1)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" || true
git push -q -f origin HEAD:work-lamplight-jacob && echo saved
