#!/bin/bash
D=/home/claude/wt-psalms/lamplight/v9; mkdir -p $D
cd /home/claude/lamp9
find . \( -path ./raw -o -path ./img -o -path ./clips -o -path ./anim -o -path ./audio -o -path ./shorts_out -o -path ./sheets \) -prune -o -type f \( -name '*.txt' -o -name '*.json' -o -name '*.py' -o -name '*.sh' -o -name 'thumbnail*.jpg' \) -print | while read f; do mkdir -p "$D/$(dirname "$f")"; cp "$f" "$D/$f"; done
cd /home/claude/wt-psalms && git add -A lamplight/v9 && git commit -qm "work: lamplight psalms ${1:-progress}

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"; git push -q origin HEAD:work-lamplight-psalms 2>&1 | tail -1
echo saved
