"""Animated Short (1080x1920, 24 fps) for The Sleepy Biographer and Lamplight Scripture - standard from 30 Nov 2026.

Why: Saurabh asked (30 Nov 2026) for Shorts that promote the long videos with FRESH, relevant HD images (not the
same pictures as the long video), real animation and a clear way to reach the long video.

What it draws (all free, Pillow + numpy piped to ffmpeg, deterministic):
  - full-screen HD public-domain pictures with eased Ken Burns zoom/pan and soft crossfades
  - hook title that builds word by word, channel chip, thin progress bar
  - kinetic captions: the spoken word lights up gold as it is said
  - drifting dust motes + light film grain (calm, never flashy: sleep audience)
  - animated end card: "FULL STORY" + arrow up to YouTube's related-video link above the title + the long video's name
Kokoro narration (same voices as the long videos); spoken end line points to the link above the title.

usage: python3 tools/anim_short.py spec.json out.mp4
spec: {"channel": "sleepy"|"lamplight", "hook": "...", "text": "sentences...", "images": [paths, 3-6 HD pictures],
       "long_title": "Abraham Lincoln: From Log Cabin to the White House", "voice": "bm_george", "speed": 0.74,
       "lang": "en-gb", "end_line": optional}
Rules: images must be public domain / CC0, at least 1500 px on the short side where possible (upscale with EDSR
otherwise), and must NOT be files already used in the long video (check its image_sources.json).
"""
import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

W, H, FPS, SR = 1080, 1920, 24, 24000
ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "design" / "fonts"
TTS = Path(os.environ.get("KOKORO_DIR", "/home/claude/tts"))

CH = {
    "sleepy": {"name": "THE SLEEPY BIOGRAPHER", "kind": "calm biographies", "accent": (232, 190, 110), "tint": (1.0, 0.95, 0.86),
               "voice": "bm_george", "lang": "en-gb"},
    "lamplight": {"name": "LAMPLIGHT SCRIPTURE", "kind": "calm Bible stories", "accent": (240, 196, 120), "tint": (1.0, 0.93, 0.82),
                  "voice": "am_michael", "lang": "en-us"},
}


def ease(x):  # smooth both ways
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def ease_out(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def font(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


def narrate(spec, ch):
    from kokoro_onnx import Kokoro
    k = Kokoro(str(TTS / "kokoro-v1.0.onnx"), str(TTS / "voices-v1.0.bin"))
    end = spec.get("end_line") or f"The full story is just above the title. Tap it, and subscribe for more {ch['kind']}."
    sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", spec["text"]) if s.strip()]
    t, segs, words = 0.9, [np.zeros(int(SR * 0.9), np.float32)], []
    for i, s in enumerate(sents + [end]):
        a, _ = k.create(s, voice=spec.get("voice", ch["voice"]), speed=spec.get("speed", 0.74), lang=spec.get("lang", ch["lang"]))
        d = len(a) / SR
        toks = s.split()
        weights = np.array([len(w) + 2 for w in toks], float)
        starts = t + np.concatenate([[0], np.cumsum(weights)[:-1]]) / weights.sum() * d
        for j, w in enumerate(toks):
            words.append({"w": w, "t": float(starts[j]), "sent": i, "end": i == len(sents)})
        segs += [a, np.zeros(int(SR * 0.5), np.float32)]
        t += d + 0.5
    total = t + 1.6
    segs.append(np.zeros(int(SR * 1.6), np.float32))
    return np.concatenate(segs), words, total, len(sents)


def prep_image(p, tint):
    im = Image.open(p).convert("RGB")
    a = np.asarray(ImageEnhance.Color(im).enhance(0.92)).astype(np.float32) * np.array(tint)
    im = Image.fromarray(np.clip(a * 0.86, 0, 255).astype(np.uint8))
    s = max(W * 1.18 / im.width, H * 1.18 / im.height)  # room to move
    return im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)


def kb_frame(big, u, k):
    """Ken Burns: alternate zoom-in / pan directions per picture, eased over the shot."""
    bw, bh = big.size
    z0, z1 = (1.0, 1.10) if k % 2 == 0 else (1.10, 1.02)
    z = z0 + (z1 - z0) * ease(u)
    cw, chh = W * (bw / (W * 1.18)) / z, H * (bh / (H * 1.18)) / z
    cw, chh = min(cw, bw), min(chh, bh)
    dx = [(0.15, 0.85), (0.85, 0.2), (0.5, 0.5), (0.25, 0.7)][k % 4]
    fx = dx[0] + (dx[1] - dx[0]) * ease(u)
    fy = 0.35 + 0.1 * math.sin(k)
    x = (bw - cw) * fx
    y = (bh - chh) * fy
    return big.crop((int(x), int(y), int(x + cw), int(y + chh))).resize((W, H), Image.BILINEAR)


def wrap(dr, words, fnt, maxw):
    lines, cur = [], []
    for w in words:
        test = " ".join(x["w"] for x in cur + [w])
        if cur and dr.textlength(test, font=fnt) > maxw:
            lines.append(cur)
            cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(cur)
    return lines


def main():
    spec = json.load(open(sys.argv[1]))
    out = sys.argv[2]
    ch = CH[spec.get("channel", "sleepy")]
    acc = ch["accent"]
    audio, words, total, nsent = narrate(spec, ch)
    wav = out + ".wav"
    sf.write(wav, audio, SR)
    end_t = next(w["t"] for w in words if w["end"]) - 0.2

    imgs = [prep_image(p, ch["tint"]) for p in spec["images"]]
    n = len(imgs)
    body = end_t
    shot = body / n

    F_CHIP = font("DMMono-Regular.ttf", 30)
    F_HOOK = font("InstrumentSerif-Regular.ttf", 92)
    F_CAP = font("Outfit-Bold.ttf", 58)
    F_END = font("InstrumentSerif-Regular.ttf", 132)
    F_ENDS = font("Outfit-Regular.ttf", 40)
    F_ENDB = font("Outfit-Bold.ttf", 40)

    # gradients for legibility
    g = np.zeros((H, 1), np.float32)
    ys = np.arange(H)
    g[:, 0] = np.clip(1 - ys / 820, 0, 1) ** 1.2 * 0.86 + np.clip((ys - 820) / 1100, 0, 1) ** 1.1 * 0.84
    shade = (1 - g)[:, :, None]

    rng = np.random.default_rng(7)
    dust = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.2, 3.2), rng.uniform(-6, 6), rng.uniform(-14, -4), rng.uniform(0.15, 0.5)) for _ in range(70)]
    grains = [np.clip(rng.normal(0, 7, (H // 2, W // 2)), -20, 20).astype(np.float32) for _ in range(6)]

    # caption chunks: up to ~7 words, split on sentence boundaries
    chunks, cur = [], []
    for w in words:
        if w["end"]:
            continue
        if cur and (len(cur) >= 7 or w["sent"] != cur[-1]["sent"]):
            chunks.append(cur)
            cur = []
        cur.append(w)
    if cur:
        chunks.append(cur)

    hook_words = spec["hook"].split()
    nf = int(total * FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-b:v", "5M", "-maxrate", "7M", "-bufsize", "10M", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(nf):
        t = f / FPS
        # --- pictures
        k = min(int(t / shot), n - 1) if t < body else n - 1
        u = (t - k * shot) / shot if t < body else 1.0
        frame = np.asarray(kb_frame(imgs[k], min(u, 1.0), k), np.float32)
        xf = 0.6
        if t < body and k + 1 < n and (k + 1) * shot - t < xf:
            a = 1 - ((k + 1) * shot - t) / xf
            nxt = np.asarray(kb_frame(imgs[k + 1], 0.0, k + 1), np.float32)
            frame = frame * (1 - ease(a)) + nxt * ease(a)
        frame = frame * shade
        if t >= end_t:  # end card: dim further
            frame *= 1 - 0.55 * ease((t - end_t) / 0.6)
        gi = grains[f % len(grains)]
        frame += np.repeat(np.repeat(gi, 2, 0), 2, 1)[:, :, None]
        img = Image.fromarray(np.clip(frame, 0, 255).astype(np.uint8))
        dr = ImageDraw.Draw(img, "RGBA")
        # --- dust motes
        for (x0, y0, r, vx, vy, al) in dust:
            x = (x0 + vx * t) % W
            y = (y0 + vy * t) % H
            tw = 0.6 + 0.4 * math.sin(t * 0.9 + x0)
            dr.ellipse((x - r, y - r, x + r, y + r), fill=(255, 236, 200, int(255 * al * tw)))
        # --- progress bar (top edge, decoration)
        dr.rectangle((0, 0, int(W * t / total), 7), fill=acc + (230,))
        if t < end_t:
            # --- channel chip + hook (words build in over the first 1.6 s, then hold still)
            dr.text((W // 2, 300), ch["name"], font=F_CHIP, fill=acc + (235,), anchor="mm")
            hw = [{"w": w} for w in hook_words]
            lines = wrap(dr, hw, F_HOOK, 900)
            y = 350
            idx = 0
            for ln in lines:
                txt = " ".join(x["w"] for x in ln)
                lw = dr.textlength(txt, font=F_HOOK)
                x = W / 2 - lw / 2
                for wd in ln:
                    ap = ease_out((t - 0.15 - idx * 0.12) / 0.35)
                    if ap > 0:
                        dr.text((x + 2, y + 3 + (1 - ap) * 14), wd["w"], font=F_HOOK, fill=(0, 0, 0, int(140 * ap)))
                        dr.text((x, y + (1 - ap) * 14), wd["w"], font=F_HOOK, fill=(255, 248, 235, int(255 * ap)))
                    x += dr.textlength(wd["w"] + " ", font=F_HOOK)
                    idx += 1
                y += 98
            # --- kinetic captions (inside the Shorts safe zone, above the bottom UI)
            cc = None
            for c in chunks:
                if c[0]["t"] - 0.05 <= t:
                    cc = c
            if cc is not None:
                lines = wrap(dr, cc, F_CAP, 880)
                y = 1040 if len(lines) == 1 else 1000
                for ln in lines:
                    txt = " ".join(x["w"] for x in ln)
                    lw = dr.textlength(txt, font=F_CAP)
                    x = W / 2 - lw / 2
                    for wd in ln:
                        said = t >= wd["t"]
                        pop = ease_out((t - wd["t"]) / 0.18) if said else 0
                        current = said and wd is max((x for x in cc if x["t"] <= t), key=lambda x: x["t"])
                        col = acc + (255,) if current else ((255, 255, 255, 255) if said else (255, 255, 255, 150))
                        dy = -6 * (1 - pop) if said and t - wd["t"] < 0.18 else 0
                        dr.text((x + 3, y + 4 + dy), wd["w"], font=F_CAP, fill=(0, 0, 0, 170))
                        dr.text((x, y + dy), wd["w"], font=F_CAP, fill=col)
                        x += dr.textlength(wd["w"] + " ", font=F_CAP)
                    y += 74
        else:
            # --- animated end card
            e = t - end_t
            a1 = ease_out(e / 0.5)
            ay = 470 - 60 * ease_out(e / 0.7)
            # arrow up (towards YouTube's related-video link above the title)
            cx = W // 2
            dr.polygon([(cx, ay - 70), (cx - 58, ay), (cx - 20, ay), (cx - 20, ay + 90), (cx + 20, ay + 90), (cx + 20, ay), (cx + 58, ay)],
                       fill=acc + (int(255 * a1),))
            a2 = ease_out((e - 0.25) / 0.5)
            dr.text((W // 2, 720 + 16 * (1 - a2)), "Full story", font=F_END, fill=(255, 248, 235, int(255 * a2)), anchor="mm")
            a3 = ease_out((e - 0.55) / 0.5)
            dr.text((W // 2, 845), "Tap the video link above the title", font=F_ENDS, fill=(235, 228, 214, int(255 * a3)), anchor="mm")
            lt = spec.get("long_title", "")
            if lt:
                lw = wrap(dr, [{"w": w} for w in f"“{lt}”".split()], F_ENDB, 860)
                y = 930
                for ln in lw:
                    dr.text((W // 2, y), " ".join(x["w"] for x in ln), font=F_ENDB, fill=acc + (int(255 * a3),), anchor="mm")
                    y += 54
            a4 = ease_out((e - 0.9) / 0.5)
            if a4 > 0:
                bx0, by0 = W // 2 - 250, 1130
                dr.rounded_rectangle((bx0, by0, bx0 + 500, by0 + 84), radius=42, fill=(200, 30, 30, int(235 * a4)))
                dr.text((W // 2, by0 + 42), "SUBSCRIBE", font=F_ENDB, fill=(255, 255, 255, int(255 * a4)), anchor="mm")
        ff.stdin.write(img.tobytes())
    ff.stdin.close()
    ff.wait()
    os.remove(wav)
    print("saved", out, f"{total:.1f}s", f"{n} pictures")


if __name__ == "__main__":
    main()
