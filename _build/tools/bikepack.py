"""Packs the renders of blender/bike.py and blender/road.py for the three stops.   python bikepack.py <frames dir>
media/rounds/bike.webp  20 pedal frames, 5 across and 4 down   ·   c1..c3.webp  what goes in the box   ·   road.webp, signs.webp  tiles that repeat sideways"""
import sys, os
import numpy as np
from PIL import Image
src, out = sys.argv[1], os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'media', 'rounds')
os.makedirs(out, exist_ok=True)
W, H, PX, P = 560, 413, 118, 19.8


def small(f, w=W, h=H):
    """Shrink with the colours weighted by how solid they are, so no dark rim appears."""
    a = np.asarray(Image.open(f).convert('RGBA'), np.float32) / 255
    a[..., :3] *= a[..., 3:]
    b = np.stack([np.asarray(Image.fromarray(a[..., i]).resize((w, h), Image.LANCZOS)) for i in range(4)], -1).clip(0, 1)
    b[..., :3] = np.where(b[..., 3:] > .002, b[..., :3] / np.maximum(b[..., 3:], .002), 0)
    return Image.fromarray((b.clip(0, 1) * 255 + .5).astype(np.uint8), 'RGBA')


S = Image.new('RGBA', (W * 5, H * 4))
for f in range(20):
    S.paste(small(f'{src}/bike_{f:02d}.png'), (f % 5 * W, f // 5 * H))
S.save(f'{out}/bike.webp', quality=82, method=6, alpha_quality=90)
for k in (1, 2, 3):
    small(f'{src}/c{k}_00.png').save(f'{out}/c{k}.webp', quality=84, method=6)
for name in ('road', 'signs'):
    a = np.asarray(Image.open(f'{src}/{name}.png').convert('RGBA'), np.float32) / 255
    a = a.copy()
    a[..., :3] *= a[..., 3:]
    n = round(P * PX)
    x = a.shape[1] - n
    t = np.linspace(0, 1, x)[None, :, None]
    b = a[:, :n].copy()
    b[:, :x] = a[:, n:] * (1 - t) + b[:, :x] * t             # the end runs into the start
    b[..., :3] = np.where(b[..., 3:] > .002, b[..., :3] / np.maximum(b[..., 3:], .002), 0)
    Image.fromarray((b.clip(0, 1) * 255 + .5).astype(np.uint8), 'RGBA').save(f'{out}/{name}.webp', quality=84, method=6)
for f in sorted(os.listdir(out)):
    print(f, Image.open(f'{out}/{f}').size, os.path.getsize(f'{out}/{f}') // 1024, 'KB')
