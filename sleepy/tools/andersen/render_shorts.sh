cd /home/claude/smalik-x-poster
for s in s1 s2 s3 s4; do python3 tools/anim_short.py /home/claude/hca/shorts/$s.json /home/claude/hca/shorts/out/sleepy_andersen_$s.mp4 && echo done $s; done
for s in lamplight-37 lamplight-38 lamplight-39; do python3 tools/anim_short.py /home/claude/hca/remake/$s.json /home/claude/hca/remake/out/$s.mp4 && echo done $s; done
