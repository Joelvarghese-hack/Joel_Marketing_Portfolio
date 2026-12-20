"""Convert rendered thumbnails (PNG, 1600x1000) to the webp files the site loads."""
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent
MEDIA = HERE.parents[1] / 'media' / 'cases'
NAMES = {'aura': 'aura', 'bitlane': 'bitlane', 'city-of-kingston': 'kingston', 'kingston-transit': 'transit',
         'alchemist': 'alchemist', 'sandy-pines': 'sandy-pines', 'kasador': 'kasador', 'impact': 'impact'}
for png, folder in NAMES.items():
    p = HERE / f'{png}.png'
    if p.exists():
        out = MEDIA / folder / 'thumb.webp'
        Image.open(p).convert('RGB').save(out, quality=80, method=6)
        print('wrote', out.relative_to(HERE.parents[1]), round(out.stat().st_size / 1024), 'KB')
