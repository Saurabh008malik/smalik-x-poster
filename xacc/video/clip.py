#!/usr/bin/env python3
"""His own wheelchair cricket reels, re-dressed for X (@Smalik_wc, 9 PM slot). 26 Dec 2026, his yes.
Takes the footage out of the vertical reel, puts it on a 1080x1350 dark frame with a headline and his own name,
drops the reel's sound (Instagram songs are not ours) and lays our own royalty-free music under it. The credit stays.
Usage: clip.py REEL.mp4 TOP BOTTOM OUT.mp4 "TAG" "LINE 1" "LINE 2" [seconds] [start]     TOP/BOTTOM: footage rows in a 270x480 copy of the reel
"""
import subprocess, sys, tempfile, pathlib
from PIL import Image, ImageDraw, ImageFont
ROOT = pathlib.Path(__file__).resolve().parents[2]
F = lambda n, s: ImageFont.truetype(str(ROOT / "design/fonts" / n), s)
W, H, FT, FH = 1080, 1350, 250, 1000   # footage box: from y=250, 1000 high

def frame(tag, l1, l2, out):
    im = Image.new("RGBA", (W, H), (5, 11, 8, 255)); d = ImageDraw.Draw(im)
    d.rectangle((0, FT, W, FT + FH), fill=(0, 0, 0, 0))
    f = F("Outfit-Bold.ttf", 28); w = d.textlength(tag, font=f)
    d.rounded_rectangle((50, 28, 50 + w + 44, 78), 25, fill="#F59A3C"); d.text((72, 53), tag, font=f, fill="#050B08", anchor="lm")
    size = 118
    while d.textlength(f"{l1} {l2}", font=F("Anton-Regular.ttf", size)) > W - 100: size -= 2
    a = F("Anton-Regular.ttf", size)
    d.text((50, 166), l1, font=a, fill="#F3F7FA", anchor="lm")
    d.text((50 + d.textlength(l1 + " ", font=a), 166), l2, font=a, fill="#F59A3C", anchor="lm")
    y = FT + FH + 50
    n = F("Outfit-Bold.ttf", 34); d.text((50, y), "Saurabh Malik", font=n, fill="#F3F7FA", anchor="lm")
    d.text((50 + d.textlength("Saurabh Malik", font=n) + 14, y), "@Smalik_wc", font=F("Outfit-Regular.ttf", 28), fill="#AEB9CE", anchor="lm")
    d.text((W - 50, y), "Footage: Wheelchair Cricket India", font=F("Outfit-Regular.ttf", 25), fill="#AEB9CE", anchor="rm")
    im.save(out)

def main():
    src, top, bot, out, tag, l1, l2 = sys.argv[1:8]
    dur = float(sys.argv[8]) if len(sys.argv) > 8 else float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
    ss = sys.argv[9] if len(sys.argv) > 9 else "0"
    k = 8; y0, y1 = int(top) * k + 10, int(bot) * k - 22   # 2160-wide reel; trims the soft edge and the thin bar
    png = tempfile.mktemp(suffix=".png"); frame(tag, l1, l2, png)
    vf = (f"[0:v]crop=2160:{y1-y0}:0:{y0},scale={W}:{FH}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{FH}:0:0,"
          f"fps=30,pad={W}:{H}:0:{FT}[v];[v][1:v]overlay=0:0,format=yuv420p[o];"
          f"[2:a]loudnorm=I=-17:TP=-2,afade=t=in:d=0.3,afade=t=out:st={dur-1}:d=1[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", ss, "-t", str(dur), "-i", src, "-i", png, "-ss", "8", "-i", str(ROOT / "money/music/uplift.mp3"),
        "-filter_complex", vf, "-map", "[o]", "-map", "[a]", "-t", str(dur), "-c:v", "libx264", "-preset", "slow", "-crf", "21",
        "-maxrate", "8M", "-bufsize", "16M", "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-movflags", "+faststart", out], check=True)

main()
