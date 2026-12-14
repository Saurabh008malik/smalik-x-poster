cd /home/claude/smalik-x-poster
for s in s1 s2 s3; do python3 tools/anim_short.py /home/claude/gw/shorts/$s.json /home/claude/gw/shorts/out/sleepy_washington_$s.mp4 && echo done $s; done
python3 tools/anim_short.py /home/claude/gw/remake/sleepy-40.json /home/claude/gw/remake/out/sleepy-40.mp4 && echo done sleepy-40
cd /home/claude/smalik-x-poster; python3 tools/anim_short.py /home/claude/gw/shorts/s1.json /home/claude/gw/shorts/out/sleepy_washington_s1.mp4 && echo done s1b
