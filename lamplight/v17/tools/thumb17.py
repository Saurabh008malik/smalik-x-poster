"""v17 Jonah thumbnails. A = layout 2 (a scene with a small figure: the ship in the storm, JONAH across the bottom); B = layout 3 (one object very large: the great fish)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
FD = '/home/claude/fonts/'; A = '/home/claude/assets/'; B = '/home/claude/lamp17/'
W, H = 1280, 720
F = lambda n, s: ImageFont.truetype(FD + n, s)
SAND = (238, 208, 146); CREAM = (246, 242, 230)
def shadow_text(im, xy, s, f, fill, blur=8, off=3, anchor='la'):
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((xy[0], xy[1] + off), s, font=f, fill=(0, 0, 0, 235), anchor=anchor)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur))); ImageDraw.Draw(im).text(xy, s, font=f, fill=fill, anchor=anchor)
def chip(im):
    ImageDraw.Draw(im).text((40, 30), 'L A M P L I G H T   S C R I P T U R E', font=F('CrimsonPro.ttf', 26), fill=SAND)
def cover(src, fx=0.5, fy=0.5):
    w, h = src.size; r = max(W / w, H / h); im = src.resize((int(w * r) + 1, int(h * r) + 1), Image.LANCZOS)
    l = int((im.width - W) * fx); t = int((im.height - H) * fy); return im.crop((l, t, l + W, t + H))
def sea(im, k=1.0):
    a = np.asarray(im).astype(np.float32) * np.array([0.86, 1.02, 1.0]) 
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def bottom_dark(im, y0, strength=0.88, col=(6, 20, 22)):
    v = Image.new('L', (W, H), 0); ImageDraw.Draw(v).rectangle((0, y0, W, H), fill=255)
    d = Image.new('RGBA', (W, H), col + (0,)); d.putalpha(v.filter(ImageFilter.GaussianBlur(80)).point(lambda p: int(p * strength))); im.alpha_composite(d)
def thumb_a(out, src_path, fx=0.5, fy=0.4):
    im = cover(Image.open(src_path).convert('RGB'), fx, fy)
    im = ImageEnhance.Contrast(im).enhance(1.18); im = ImageEnhance.Brightness(im).enhance(1.08); im = sea(im).convert('RGBA')
    bottom_dark(im, 470); chip(im)
    shadow_text(im, (W // 2, 515), 'asleep in the storm', F('CrimsonPro-Italic.ttf', 56), SAND, anchor='mm')
    shadow_text(im, (W // 2, 625), 'JONAH', F('Gloock-Regular.ttf', 184), CREAM, blur=10, anchor='mm')
    im.convert('RGB').save(out, quality=92)
def thumb_b(out, src_path, fx=0.5, fy=0.5, gray=True):
    im = cover(Image.open(src_path).convert('RGB'), fx, fy)
    if gray:
        g = np.asarray(im.convert('L')).astype(np.float32) / 255.0; g = np.clip((g - 0.1) / 0.8, 0, 1)
        lo = np.array([10, 34, 40], np.float32); hi = np.array([214, 232, 220], np.float32)
        im = Image.fromarray((lo + (hi - lo) * g[..., None]).astype(np.uint8))
    im = im.convert('RGBA')
    v = Image.new('L', (W, H), 0); ImageDraw.Draw(v).rectangle((0, 0, W, 170), fill=255)
    d = Image.new('RGBA', (W, H), (6, 20, 22, 0)); d.putalpha(v.filter(ImageFilter.GaussianBlur(70)).point(lambda p: int(p * 0.85))); im.alpha_composite(d)
    chip(im)
    shadow_text(im, (W // 2, 118), 'THE LONG ROAD TO NINEVEH', F('Gloock-Regular.ttf', 74), CREAM, blur=10, anchor='mm')
    im.convert('RGB').save(out, quality=92)
if __name__ == '__main__':
    thumb_a(B + 'thumbnail.jpg', A + 'jon1/img/t0_000.jpg', 0.45, 0.35)
    thumb_b(B + 'thumbnail_b.jpg', A + 'jon1/img/t3_011.jpg', 0.5, 0.45); print('ok')
