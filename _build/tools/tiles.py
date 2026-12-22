"""Group shots for the "What I can do" tiles, made only from Joel's real pieces. Run from the repo root."""
from PIL import Image, ImageDraw, ImageFilter
import os
C = 'media/cases/'; O = 'media/cases/tiles/'; os.makedirs(O, exist_ok=True); K = 2


def card(src, w, h=None, r=16, ay=.5):
    """one piece, whole unless a height is given, with round corners and a soft shadow around it"""
    im = Image.open(C + src).convert('RGB'); w *= K; h = h * K if h else round(w * im.height / im.width)
    s = max(w / im.width, h / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - w) // 2, round((im.height - h) * ay); im = im.crop((x, y, x + w, y + h))
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r * K, fill=255); p = 40 * K
    sh = Image.new('RGBA', (w + 2 * p, h + 2 * p), (6, 20, 32, 0)); a = Image.new('L', sh.size, 0); a.paste(m.point(lambda v: v * 95 // 255), (p, p + 12 * K)); sh.putalpha(a.filter(ImageFilter.GaussianBlur(15 * K)))
    top = Image.new('RGBA', sh.size, (0, 0, 0, 0)); top.paste(im, (p, p), m); return Image.alpha_composite(sh, top)


def board(name, W, H, c1, c2, cards):
    """cards: (picture, centre x, centre y, turn in degrees), painted back to front"""
    bg = Image.new('RGB', (W * K, H * K)); d = ImageDraw.Draw(bg)
    for y in range(H * K):
        t = y / (H * K); d.line([(0, y), (W * K, y)], fill=tuple(round(a + (b - a) * t) for a, b in zip(c1, c2)))
    bg = bg.convert('RGBA')
    for im, cx, cy, turn in cards:
        im = im.rotate(turn, Image.BICUBIC, expand=True); l = Image.new('RGBA', bg.size, (0, 0, 0, 0)); l.paste(im, (round(cx * K - im.width / 2), round(cy * K - im.height / 2))); bg = Image.alpha_composite(bg, l)
    bg.convert('RGB').resize((round(W * 1.5), round(H * 1.5)), Image.LANCZOS).save(O + name + '.webp', quality=84, method=6); print(name, os.path.getsize(O + name + '.webp') // 1024, 'KB')


board('sandy-posts', 720, 400, (24, 92, 74), (13, 60, 50), [(card('sandy-pines/post-%d.webp' % n, 186), x, y, t) for n, x, y, t in ((1, 114, 206, 6), (2, 278, 194, -4), (3, 442, 206, 4), (4, 606, 194, -6))])
board('impact-set', 720, 400, (122, 22, 30), (58, 10, 20), [(card('impact/impact-poster.webp', 236), 142, 204, 5), (card('impact/thank-you.webp', 236), 578, 204, -5), (card('impact/recap-3.webp', 262), 360, 200, 0)])
board('reels', 600, 400, (27, 106, 165), (16, 57, 90), [(card('aura/reel-brand.webp', 196, 348), 184, 204, 4), (card('aura/reel-couples.webp', 196, 348), 416, 200, -4)])
board('owl', 600, 400, (156, 214, 206), (110, 184, 176), [(card('sandy-pines/post-7.webp', 288), 300, 200, 0)])
# Bitlane: the mark, the truck alone, the two colours and the type, each cut whole from the brand pages
b = Image.new('RGB', (1080, 900), (35, 31, 32)); three = Image.open(C + 'design/bitlane-3.webp').convert('RGB'); w, h = three.size
q = lambda x, y: three.crop((x * w // 2, y * h // 2, (x + 1) * w // 2, (y + 1) * h // 2))
red = q(0, 1); b.paste(red.crop((0, 40, red.width, 420)).resize((1080, 456), Image.LANCZOS), (0, 0))
tr = q(1, 1); s = tr.crop((180, 130, 716, 372)); b.paste(tr.getpixel((12, 12)), (0, 456, 540, 900)); s = s.resize((470, round(470 * s.height / s.width)), Image.LANCZOS); b.paste(s, (35, 456 + (444 - s.height) // 2))
ty = Image.open(C + 'design/bitlane-5.webp').convert('RGB').crop((86, 660, 860, 850)); b.paste(ty.getpixel((4, 4)), (540, 456, 1080, 900)); ty = ty.resize((500, round(500 * ty.height / ty.width)), Image.LANCZOS); b.paste(ty, (560, 456 + (444 - ty.height) // 2))
b.save(O + 'bitlane-kit.webp', quality=86, method=6)
