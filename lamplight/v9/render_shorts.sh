cd /home/claude/smalik-x-poster
for k in s1 s2 s3 s4; do [ -f /home/claude/lamp9/shorts_out/$k.mp4 ] || python3 tools/anim_short.py /home/claude/lamp9/shorts/$k.json /home/claude/lamp9/shorts_out/$k.mp4; echo done $k; done
for k in lamplight-28 lamplight-29; do [ -f /home/claude/remake/out/$k.mp4 ] || python3 tools/anim_short.py /home/claude/remake/specs/$k.json /home/claude/remake/out/$k.mp4; echo done $k; done
