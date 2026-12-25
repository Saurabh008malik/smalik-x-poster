"""Facebook/Instagram version of a YouTube Short: the YouTube end part ("tap the link above the title", SUBSCRIBE)
is cut off at `cut` seconds (the pause after the last sentence of the story) and a page end card is added instead.

  make(src, cut, out, handle, story_title, outro)
"""
import pathlib
import subprocess

from PIL import Image, ImageDraw, ImageFont

FONTS = pathlib.Path(__file__).resolve().parent.parent / "design" / "fonts"
W, H, CARD = 1080, 1920, 3.4


def _font(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


def _lines(d, text, font, width):
    out, cur = [], ""
    for w in text.split():
        t = f"{cur} {w}".strip()
        if cur and d.textlength(t, font=font) > width:
            out.append(cur)
            cur = w
        else:
            cur = t
    return out + [cur]


def card(path, handle, story_title, outro):
    img = Image.new("RGBA", (W, H), (14, 11, 9, 255))
    d = ImageDraw.Draw(img)
    gold, cream = (232, 190, 110, 255), (247, 241, 230, 255)
    rows = [("The full story", _font("InstrumentSerif-Regular.ttf", 128), cream, 20)]
    small = _font("InstrumentSerif-Italic.ttf", 62)
    rows += [(t, small, cream, 6) for t in _lines(d, story_title, small, 860)]
    rows += [("is on YouTube", _font("Outfit-Regular.ttf", 46), cream, 44), (handle, _font("Outfit-Bold.ttf", 58), gold, 90)]
    rows += [(outro, _font("Outfit-Regular.ttf", 42), cream, 0)]
    hs = [f.getbbox("Ag")[3] + gap for _, f, _, gap in rows]
    y = (H - sum(hs)) // 2 - 60
    for (t, f, c, _), h in zip(rows, hs):
        d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=c)
        y += h
    img.save(path)


def make(src, cut, out, handle, story_title, outro):
    png = pathlib.Path(out).with_suffix(".png")
    card(png, handle, story_title, outro)
    total = cut + CARD
    vf = (f"[0:v]trim=0:{cut},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={CARD},fps=24[v];"
          f"[1:v]format=rgba,fade=t=in:st={cut}:d=0.5:alpha=1[c];[v][c]overlay=0:0:format=auto,format=yuv420p[o];"
          f"[0:a]atrim=0:{cut},asetpts=PTS-STARTPTS,afade=t=out:st={cut - 0.25}:d=0.25,apad=whole_dur={total},"
          "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-loop", "1", "-framerate", "24", "-t", str(total), "-i", str(png),
                    "-filter_complex", vf, "-map", "[o]", "-map", "[a]", "-t", str(total), "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "22", "-maxrate", "7M", "-bufsize", "14M", "-g", "48", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", str(out)], check=True, timeout=900)
    png.unlink(missing_ok=True)
    return pathlib.Path(out)
