while pgrep -f render_shorts.sh >/dev/null; do sleep 20; done
cd /home/claude/smalik-x-poster && rm -f /home/claude/hca/shorts/out/sleepy_andersen_s2.mp4 && python3 tools/anim_short.py /home/claude/hca/shorts/s2.json /home/claude/hca/shorts/out/sleepy_andersen_s2.mp4 && echo done s2b
