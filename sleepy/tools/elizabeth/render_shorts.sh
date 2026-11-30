cd /home/claude/smalik-x-poster
for k in s1 s2 s3 s4; do [ -f /home/claude/eliz/shorts_out/$k.mp4 ] || nice -n 5 python3 tools/anim_short.py sleepy/video09/shorts/$k.json /home/claude/eliz/shorts_out/$k.mp4; echo done $k; done
for k in sleepy-21 sleepy-22 sleepy-23 sleepy-24; do [ -f /home/claude/remake/out/$k.mp4 ] || nice -n 5 python3 tools/anim_short.py /home/claude/remake/specs/$k.json /home/claude/remake/out/$k.mp4; echo done $k; done
