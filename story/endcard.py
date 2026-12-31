"""Facebook/Instagram version of a YouTube Short: the YouTube end part ("tap the link above the title", SUBSCRIBE)
is cut off at `cut` seconds (the pause after the last sentence of the story) and a page end card is added instead.

  make(src, cut, out, handle, story_title, outro, line="is on YouTube", hq=False)
hq (creative Shorts, 28 Dec 2026): keeps the source's frame rate and sharpness; the card lies on the blurred last picture.
"""
import pathlib
import subprocess

from PIL import Image, ImageDraw, ImageFilter, ImageFont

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


def card(path, handle, story_title, outro, line="is on YouTube", back=255, head="The full story"):
    img = Image.new("RGBA", (W, H), (14, 11, 9, back))
    d = ImageDraw.Draw(img)
    gold, cream = (232, 190, 110, 255), (247, 241, 230, 255)
    rows = [(head, _font("InstrumentSerif-Regular.ttf", 128), cream, 20)]
    small = _font("InstrumentSerif-Italic.ttf", 62)
    title = _lines(d, story_title, small, 860)
    for width in range(420, 860, 20):   # even lines, no single word left over
        even = _lines(d, story_title, small, width)
        if len(even) == len(title) and all(d.textlength(t, font=small) <= 860 for t in even):
            title = even
            break
    rows += [(t, small, cream, 6) for t in title[:-1]] + [(title[-1], small, cream, 26)]
    rows += [(line, _font("Outfit-Regular.ttf", 46), cream, 44), (handle, _font("Outfit-Bold.ttf", 58), gold, 90)]
    rows += [(outro, _font("Outfit-Regular.ttf", 42), cream, 0)]
    hs = [f.getbbox("Ag")[3] + gap for _, f, _, gap in rows]
    y = (H - sum(hs)) // 2 - 60
    for (t, f, c, _), h in zip(rows, hs):
        d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=c)
        y += h
    img.save(path)


def make(src, cut, out, handle, story_title, outro, line="is on YouTube", hq=False, head="The full story"):
    png = pathlib.Path(out).with_suffix(".png")
    card(png, handle, story_title, outro, line, 165 if hq else 255, head)
    total = cut + CARD
    vf = (f"[0:v]trim=0:{cut},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={CARD},fps=24[v];"
          f"[1:v]format=rgba,fade=t=in:st={cut}:d=0.5:alpha=1[c];[v][c]overlay=0:0:format=auto,format=yuv420p[o];"
          f"[0:a]atrim=0:{cut},asetpts=PTS-STARTPTS,afade=t=out:st={cut - 0.25}:d=0.25,apad=whole_dur={total},"
          "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]")
    fps, enc = "24", ["-preset", "veryfast", "-crf", "22", "-maxrate", "7M", "-bufsize", "14M", "-g", "48"]
    if hq:   # one opaque picture (blurred last frame + text); a second video branch in the filter would need 4 GB of memory
        last = png.with_name(png.stem + "_last.png")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(cut - 0.1), "-i", str(src), "-frames:v", "1", str(last)], check=True, timeout=120)
        back = Image.open(last).convert("RGBA").resize((W, H)).filter(ImageFilter.GaussianBlur(70))
        Image.alpha_composite(back, Image.open(png).convert("RGBA")).save(png)
        last.unlink()
        fps, enc = "30", ["-preset", "veryfast", "-crf", "17", "-maxrate", "14M", "-bufsize", "28M", "-g", "60"]
        vf = vf.replace("fps=24", "fps=30").replace(f"st={cut - 0.25}:d=0.25", f"st={cut - 0.4}:d=0.4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-loop", "1", "-framerate", fps, "-t", str(total), "-i", str(png),
                    "-filter_complex", vf, "-map", "[o]", "-map", "[a]", "-t", str(total), "-c:v", "libx264", *enc,
                    "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", str(out)], check=True, timeout=900)
    png.unlink(missing_ok=True)
    return pathlib.Path(out)
