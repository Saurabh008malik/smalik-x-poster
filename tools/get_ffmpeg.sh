#!/usr/bin/env bash
# 23 Dec 2026: get ffmpeg within about 2 minutes: Ubuntu first, else the ready-made copy from pip (Creator Adda has used that one for weeks).
bash "$(dirname "$0")/apt_fast.sh"
command -v ffmpeg >/dev/null && exit 0
sudo timeout -k 10 60 apt-get update -qq >/dev/null 2>&1
sudo timeout -k 10 90 apt-get install -y -qq ffmpeg >/dev/null 2>&1
command -v ffmpeg >/dev/null && exit 0
echo "Ubuntu servers are slow - using the pip copy of ffmpeg"
timeout 90 pip install -q imageio-ffmpeg && sudo ln -sf "$(python3 -c 'import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())')" /usr/local/bin/ffmpeg
command -v ffmpeg >/dev/null || echo "::warning::ffmpeg not available"
exit 0
