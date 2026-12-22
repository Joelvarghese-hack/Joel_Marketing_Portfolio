"""Pack the rendered ferry ride for the page: python3 tools/ridepack.py <render dir> d|p [quality]
Frames 0 to 228 are the trip, 229 onwards the idle loops (12 per stop, the first one is the stop itself).
media/ride/<v>.a.js holds every fourth frame and loads first, then .i (idle), .b (every second frame) and .c (the rest). Missing frames are skipped."""
import base64, io, json, os, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
src, v = sys.argv[1], sys.argv[2]
q = int(sys.argv[3]) if len(sys.argv) > 3 else 54
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
STOPS, LAST = [0, 48, 96, 144, 228], 228
base = f'media/ride/{v}'
want = {'a': [f for f in range(0, LAST + 1, 4)], 'i': [LAST + 1 + k * 11 + j for k in range(5) for j in range(11)],
        'b': [f for f in range(2, LAST + 1, 4)], 'c': [f for f in range(1, LAST + 1, 2)]}


def path(n):
    return f'{src}/{v}_{n:04d}.png' if n <= LAST else f'{src}/{v}_i{(n - LAST - 1) // 11}_{(n - LAST - 1) % 11 + 1:02d}.png'


def enc(n):
    b = io.BytesIO()
    Image.open(path(n)).convert('RGB').save(b, 'webp', quality=q, method=6)
    return base64.b64encode(b.getvalue()).decode()


os.makedirs(os.path.join(ROOT, 'media/ride'), exist_ok=True)
parts = {}
for k, idx in want.items():
    have = [n for n in idx if os.path.exists(path(n))]
    if not have:
        continue
    with ThreadPoolExecutor(4) as ex:
        data = list(ex.map(enc, have))
    f = os.path.join(ROOT, f'{base}.{k}.js')
    open(f, 'w').write(f'JVF({json.dumps(base)},{json.dumps(have)},{json.dumps(data)});')
    parts[k] = len(have)
    print(k, len(have), 'of', len(idx), os.path.getsize(f) // 1024, 'KB')
w, h = Image.open(path(0)).size
json.dump({'w': w, 'h': h, 'parts': ''.join(parts)}, open(os.path.join(ROOT, f'{base}.json'), 'w'))
Image.open(path(0)).convert('RGB').save(os.path.join(ROOT, f'{base}-poster.webp'), quality=74, method=6)
