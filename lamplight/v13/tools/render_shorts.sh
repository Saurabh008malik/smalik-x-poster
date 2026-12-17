#!/bin/bash
cd /home/claude/smalik-x-poster
for s in s1 s2 s3 s4; do
  [ -f /home/claude/lamp13/sout/$s.mp4 ] && continue
  nice -n 10 python3 tools/anim_short.py /home/claude/lamp13/shorts/$s.json /home/claude/lamp13/sout/$s.mp4 && echo done $s
done
[ -f /home/claude/lamp13/sout/lamplight-40.mp4 ] || nice -n 10 python3 tools/anim_short.py /home/claude/lamp13/remake_specs/lamplight-40.json /home/claude/lamp13/sout/lamplight-40.mp4 && echo done l40
