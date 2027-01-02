"""v16 Samuel thumbnails. A = layout 1 (portrait close up, name across the bottom); B = layout 4 (two people facing)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
FD = '/home/claude/fonts/'; A = '/home/claude/assets/'; B = '/home/claude/lamp17/'
W, H = 1280, 720
F = lambda n, s: ImageFont.truetype(FD + n, s)
GOLD = (236, 194, 112); CREAM = (246, 238, 222)

def grade(im, warm_center, radius):
    """indigo night grade with a warm lamplight pool around warm_center (x, y in output px)"""
    a = np.asarray(im.convert('L')).astype(np.float32) / 255.0
    a = np.clip((a - 0.08) / 0.85, 0, 1) ** 1.05
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((xx - warm_center[0]) ** 2 + (yy - warm_center[1]) ** 2) / radius
    k = np.clip(1.15 - d, 0, 1)[..., None]
    night = np.array([70, 92, 168], np.float32); lamp = np.array([255, 214, 150], np.float32)
    col = a[..., None] * (night * (1 - k) + lamp * k) * (0.55 + 0.6 * k)
    return Image.fromarray(np.clip(col, 0, 255).astype(np.uint8))

def shadow_text(im, xy, s, f, fill, blur=8, off=3, anchor='la'):
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((xy[0], xy[1] + off), s, font=f, fill=(0, 0, 0, 230), anchor=anchor)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur))); ImageDraw.Draw(im).text(xy, s, font=f, fill=fill, anchor=anchor)

def chip(im):
    d = ImageDraw.Draw(im); f = F('CrimsonPro.ttf', 26)
    d.text((40, 30), 'L A M P L I G H T   S C R I P T U R E', font=f, fill=GOLD)

def thumb_a(out):
    src = Image.open(A + 'sam2/img/is_000.jpg').convert('RGB')   # Reynolds, The Infant Samuel (print)
    w, h = src.size
    box = (0, int(h * 0.15), w, int(h * 0.15) + int(w * 9 / 16))
    im = src.crop(box).resize((W, H), Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(1.25); im = grade(im, (560, 330), 640).convert('RGBA')
    v = Image.new('L', (W, H), 0); ImageDraw.Draw(v).rectangle((0, 430, W, H), fill=255)
    dark = Image.new('RGBA', (W, H), (8, 10, 26, 0)); dark.putalpha(v.filter(ImageFilter.GaussianBlur(90)).point(lambda p: int(p * 0.85)))
    im.alpha_composite(dark)
    chip(im)
    shadow_text(im, (W // 2, 520), 'the voice in the night', F('CrimsonPro-Italic.ttf', 58), (240, 214, 168), anchor='mm')
    shadow_text(im, (W // 2, 628), 'SAMUEL', F('Gloock-Regular.ttf', 176), CREAM, blur=10, anchor='mm')
    im.convert('RGB').save(out, quality=92)

def thumb_b(out):
    src = Image.open(A + 'sam1/img/hn_000.jpg').convert('RGB')   # Gerbrand van den Eeckhout, Hannah brings Samuel to Eli
    w, h = src.size
    x0, x1 = int(w * 0.20), int(w * 0.96); hh = int((x1 - x0) * 9 / 16); y0 = int(h * 0.40)
    im = src.crop((x0, y0, x1, y0 + hh)).resize((W, H), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(0.55)
    a = np.asarray(im).astype(np.float32)
    a = a * np.array([0.78, 0.84, 1.10]) * 0.92
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    k = np.clip(1.1 - np.sqrt((xx - 420) ** 2 + (yy - 470) ** 2) / 560, 0, 1)[..., None]
    a = a * (1 - 0.5 * k) + a * np.array([1.35, 1.15, 0.85]) * 0.5 * k
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    v = Image.new('L', (W, H), 0); ImageDraw.Draw(v).rectangle((0, 0, W, 150), fill=255)
    dark = Image.new('RGBA', (W, H), (8, 10, 26, 0)); dark.putalpha(v.filter(ImageFilter.GaussianBlur(70)).point(lambda p: int(p * 0.8)))
    im.alpha_composite(dark)
    chip(im)
    shadow_text(im, (W // 2, 110), 'THE CHILD SHE ASKED FOR', F('Gloock-Regular.ttf', 78), CREAM, blur=10, anchor='mm')
    im.convert('RGB').save(out, quality=92)

if __name__ == '__main__':
    thumb_a(B + 'thumbnail.jpg'); thumb_b(B + 'thumbnail_b.jpg'); print('ok')
