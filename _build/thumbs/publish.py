"""Convert rendered thumbnails (PNG, 1600x1000) to the webp files the site loads."""
from pathlib import Path
from PIL import Image
H = Path(__file__).resolve().parent
OUT = H.parents[1] / 'media' / 'thumbs'
OUT.mkdir(exist_ok=True)
for p in sorted(H.glob('*.png')):
    Image.open(p).convert('RGB').resize((1200, 750), Image.LANCZOS).save(OUT / (p.stem + '.webp'), quality=80, method=6)
