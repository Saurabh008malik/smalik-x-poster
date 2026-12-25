"""A vertical piece of a long video for Instagram or Facebook, ending at a real pause, never inside a sentence.

  python story/cut.py IN.mp4 OUT.mp4 --start 725 --max 85 --heading "The Night Galileo Wept" --handle @TheSleepyBiographerHQ
Sentences in the narrated long videos end with a pause of a second or more; shorter pauses are not trusted. For Laltain,
where music covers the pauses, add --starts EPISODE/vo.json.
--start = where a chapter or scene begins (from timeline.json or the YouTube chapters); it moves to the nearest pause.
The end is the longest pause in the last 40% before --max seconds. Needs ffmpeg and pillow.
"""
import argparse
import json
import pathlib
import re
import subprocess

from PIL import Image, ImageDraw

import endcard


def pauses(src, a, b):
    """Quiet music under the voice hides the pauses, so the limit goes up step by step until some are found."""
    for db in (-36, -32, -28, -25, -22):
        r = _pauses(src, a, b, db)
        if len(r) >= (b - a) / 15:
            break
    return r


def _pauses(src, a, b, db):
    err = subprocess.run(["ffmpeg", "-ss", str(a), "-t", str(b - a), "-i", str(src), "-vn", "-af", f"silencedetect=n={db}dB:d=0.4", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    s = [float(x) + a for x in re.findall(r"silence_start: (-?[\d.]+)", err)]
    e = [float(x) + a for x in re.findall(r"silence_end: ([\d.]+)", err)]
    return [(max(a, x), y) for x, y in zip(s, e)]


def points(src, start, longest, starts=None):
    if starts:   # Laltain: vo.json knows where every scene's narration begins, so the cut is exact
        t = json.loads(pathlib.Path(starts).read_text())
        t = t["starts"] + [t.get("total") or t.get("duration")]
        a = min(t, key=lambda x: abs(x - start))
        return a, max(x for x in t if a < x <= a + longest) - 0.1
    near = pauses(src, max(0, start - 4), start + 4)
    a = min((y - 0.15 for _, y in near), key=lambda t: abs(t - start), default=start)
    ends = [p for p in pauses(src, a + longest * 0.6, a + longest) if p[1] - p[0] >= 0.9]
    if not ends:
        raise SystemExit("No clear pause there: choose another --start or --max")
    p = max(ends, key=lambda p: p[1] - p[0])
    return round(a, 2), round(min(p[0] + 0.35, p[1]), 2)


def heading_png(path, heading, handle):
    img = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f, h = endcard._font("InstrumentSerif-Regular.ttf", 92), endcard._font("Outfit-Bold.ttf", 44)
    y = 250
    for ln in endcard._lines(d, heading, f, 940):
        d.text(((1080 - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=(247, 241, 230, 255), stroke_width=2, stroke_fill=(0, 0, 0, 200))
        y += 104
    d.text(((1080 - d.textlength(handle, font=h)) / 2, 1430), handle, font=h, fill=(232, 190, 110, 255), stroke_width=2, stroke_fill=(0, 0, 0, 200))
    img.save(path)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("src"), p.add_argument("out"), p.add_argument("--start", type=float, required=True)
    p.add_argument("--max", type=float, default=85), p.add_argument("--heading", required=True), p.add_argument("--handle", required=True)
    p.add_argument("--starts", help="vo.json of a Laltain episode")
    o = p.parse_args()
    a, b = points(o.src, o.start, o.max, o.starts)
    png = pathlib.Path(o.out).with_suffix(".png")
    heading_png(png, o.heading, o.handle)
    n = b - a
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(a), "-t", str(n), "-i", o.src, "-i", str(png), "-filter_complex",
                    "[0:v]scale=-2:480,crop=270:480,boxblur=8:2,scale=1080:1920,eq=brightness=-0.2[b];[0:v]crop=ih*4/3:ih,scale=1080:810[f];"
                    f"[b][f]overlay=0:555[x];[x][1:v]overlay=0:0,fade=t=in:d=0.4,fade=t=out:st={n - 0.6:.2f}:d=0.6,format=yuv420p[v];"
                    f"[0:a]afade=t=in:d=0.2,afade=t=out:st={n - 0.4:.2f}:d=0.4,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]",
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", o.out], check=True)
    png.unlink()
    print(f"{o.out}: {a:.2f} to {b:.2f} s ({n:.1f} s)")


if __name__ == "__main__":
    main()
