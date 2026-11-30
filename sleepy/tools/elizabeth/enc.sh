for f in eliz/shorts_out/s1 eliz/shorts_out/s2 eliz/shorts_out/s3 eliz/shorts_out/s4 remake/out/sleepy-21 remake/out/sleepy-22 remake/out/sleepy-23 remake/out/sleepy-24; do
 o=eliz/sfinal/$(basename $f).mp4; [ -f $o ] && continue
 nice -n 5 ffmpeg -loglevel error -y -i $f.mp4 -c:v libx264 -preset veryfast -b:v 5M -maxrate 7M -bufsize 10M -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart $o.tmp.mp4 && mv $o.tmp.mp4 $o; echo enc $o
done
