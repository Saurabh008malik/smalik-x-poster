"""Warm Mug Radio - animated Short video (30 Nov 2026), replaces the old frozen picture + slow zoom.

Over the cozy scene from art.render_short():
  - slow, eased push-in (never a jolt)
  - theme particles: rain streaks, snowflakes, falling leaves, twinkling stars, morning dust in the light
  - soft music-reactive equaliser (from the excerpt itself, so it moves with the beat)
  - gentle pulse of the warm window glow with the bass
  - end card in the last 4 s: "Full mix on the channel" + arrow up to YouTube's related-video link above the title
Deterministic (seeded), Pillow + numpy piped to ffmpeg. Runs in GitHub Actions (needs numpy, pillow, ffmpeg).
usage: render(frame_png, audio_file, theme, out_mp4, seconds, seed)
"""
import math
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SR = 1080, 1920, 30, 22050
FX = {"rain": "rain", "autumn": "leaves", "winter": "snow", "night": "stars", "morning": "sun", "ocean": "rain"}
ACCENT = {"rain": (159, 195, 230), "autumn": (232, 137, 74), "winter": (223, 233, 255), "night": (245, 230, 184),
          "morning": (255, 236, 200), "ocean": (191, 231, 239)}


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def ease_out(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def _font(size, bold=True):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              str(Path(__file__).resolve().parent.parent / "design" / "fonts" / ("Outfit-Bold.ttf" if bold else "Outfit-Regular.ttf"))):
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def _bands(audio, seconds, nb=24):
    """Per-frame band energies (0..1) from the audio, smoothed, deterministic."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(audio), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32)
    nf = int(seconds * FPS)
    hop = SR / FPS
    win = 2048
    edges = np.geomspace(40, 9000, nb + 1)
    freqs = np.fft.rfftfreq(win, 1 / SR)
    out = np.zeros((nf, nb), np.float32)
    bass = np.zeros(nf, np.float32)
    han = np.hanning(win)
    for f in range(nf):
        s = int(f * hop)
        seg = x[s:s + win]
        if len(seg) < win:
            seg = np.pad(seg, (0, win - len(seg)))
        mag = np.abs(np.fft.rfft(seg * han))
        for b in range(nb):
            m = (freqs >= edges[b]) & (freqs < edges[b + 1])
            out[f, b] = mag[m].mean() if m.any() else 0
        bass[f] = mag[(freqs > 40) & (freqs < 160)].mean()
    out = np.log1p(out)
    out /= np.percentile(out, 98, axis=0, keepdims=True) + 1e-6
    bass = np.log1p(bass)
    bass /= np.percentile(bass, 98) + 1e-6
    for f in range(1, nf):  # attack fast, release slow
        out[f] = np.maximum(out[f], out[f - 1] * 0.86)
        bass[f] = max(bass[f], bass[f - 1] * 0.9)
    return np.clip(out, 0, 1), np.clip(bass, 0, 1)


def render(frame_png, audio, theme, out_mp4, seconds, seed=1):
    base = Image.open(frame_png).convert("RGB").resize((W, H))
    big = base.resize((int(W * 1.08), int(H * 1.08)), Image.LANCZOS)
    fx = FX.get(theme, "rain")
    acc = ACCENT.get(theme, (255, 220, 180))
    bands, bass = _bands(audio, seconds)
    rng = np.random.default_rng(seed)
    n = {"rain": 140, "snow": 90, "leaves": 26, "stars": 60, "sun": 70}[fx]
    P = [dict(x=rng.uniform(0, W), y=rng.uniform(0, H), s=rng.uniform(0.6, 1.4), ph=rng.uniform(0, 6.3)) for _ in range(n)]
    f_end = _font(64)
    f_small = _font(36, bold=False)
    nf = int(seconds * FPS)
    end_t = seconds - 4.0
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:v", "libx264",
                           "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "copy", "-t", str(seconds),
                           "-movflags", "+faststart", str(out_mp4)], stdin=subprocess.PIPE)
    for f in range(nf):
        t = f / FPS
        z = 1.0 + 0.05 * ease(t / seconds)
        cw, ch = big.width / (1.08 * z) * 1.0, big.height / (1.08 * z)
        cx, cy = (big.width - cw) / 2, (big.height - ch) / 2
        img = big.crop((int(cx), int(cy), int(cx + cw), int(cy + ch))).resize((W, H), Image.BILINEAR)
        # warm glow breathing with the bass (subtle)
        g = 1.0 + 0.06 * bass[f]
        arr = np.asarray(img, np.float32)
        arr[..., 0] *= g
        arr[..., 1] *= 1.0 + 0.03 * bass[f]
        if t >= end_t:
            arr *= 1 - 0.5 * ease((t - end_t) / 0.6)
        img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
        dr = ImageDraw.Draw(img, "RGBA")
        # particles
        for p in P:
            if fx == "rain":
                y = (p["y"] + 900 * p["s"] * t) % H
                x = (p["x"] - 120 * p["s"] * t) % W
                dr.line((x, y, x - 7 * p["s"], y + 34 * p["s"]), fill=acc + (int(70 * p["s"]),), width=2)
            elif fx == "snow":
                y = (p["y"] + 70 * p["s"] * t) % H
                x = (p["x"] + 22 * math.sin(t * 0.8 + p["ph"])) % W
                r = 2.5 * p["s"] + 1
                dr.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(150 * p["s"] / 1.4)))
            elif fx == "leaves":
                y = (p["y"] + 95 * p["s"] * t) % H
                x = (p["x"] + 60 * math.sin(t * 0.7 + p["ph"]) + 25 * t) % W
                a = t * 1.3 + p["ph"]
                rx, ry = 13 * p["s"], 6 * p["s"] * abs(math.cos(a)) + 2
                dr.ellipse((x - rx, y - ry, x + rx, y + ry), fill=acc + (190,))
            elif fx == "stars":
                tw = 0.5 + 0.5 * math.sin(t * 1.6 + p["ph"])
                y = p["y"] * 0.55 + 100
                r = 1.6 * p["s"] + 0.6
                dr.ellipse((p["x"] - r, y - r, p["x"] + r, y + r), fill=(255, 246, 220, int(210 * tw)))
            else:  # sun: dust motes in the light
                y = (p["y"] - 20 * p["s"] * t) % H
                x = (p["x"] + 14 * math.sin(t * 0.5 + p["ph"])) % W
                r = 2.2 * p["s"]
                dr.ellipse((x - r, y - r, x + r, y + r), fill=(255, 240, 210, int(110 * (0.6 + 0.4 * math.sin(t + p["ph"])))))
        # music-reactive equaliser (decoration, between the window ledge and the "full mixes" line)
        if t < end_t:
            nb = bands.shape[1]
            bw, gap = 22, 12
            x0 = (W - (nb * bw + (nb - 1) * gap)) // 2
            for b in range(nb):
                h = 8 + 110 * bands[f, b]
                x = x0 + b * (bw + gap)
                dr.rounded_rectangle((x, 1640 - h, x + bw, 1640), radius=10, fill=acc + (190,))
        else:
            e = t - end_t
            a1 = ease_out(e / 0.5)
            ay = 640 - 50 * ease_out(e / 0.7)
            cx0 = W // 2
            dr.polygon([(cx0, ay - 64), (cx0 - 54, ay), (cx0 - 18, ay), (cx0 - 18, ay + 84), (cx0 + 18, ay + 84), (cx0 + 18, ay), (cx0 + 54, ay)],
                       fill=acc + (int(255 * a1),))
            a2 = ease_out((e - 0.25) / 0.5)
            dr.text((W // 2, 860), "Full mix on the channel", font=f_end, fill=(255, 248, 235, int(255 * a2)), anchor="mm")
            a3 = ease_out((e - 0.5) / 0.5)
            dr.text((W // 2, 950), "Tap the video link above the title", font=f_small, fill=(240, 232, 218, int(255 * a3)), anchor="mm")
        ff.stdin.write(img.tobytes())
    ff.stdin.close()
    if ff.wait() != 0:
        raise RuntimeError("ffmpeg failed")
    return out_mp4
