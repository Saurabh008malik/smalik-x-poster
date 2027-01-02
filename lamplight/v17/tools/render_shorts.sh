#!/bin/bash
cd /home/claude/smalik-x-poster
for s in $@; do
  [ -f /home/claude/lamp17/sout/$s.mp4 ] && continue
  nice -n 10 python3 tools/anim_short.py /home/claude/lamp17/shorts/$s.json /home/claude/lamp17/sout/$s.mp4 && echo done $s
done
